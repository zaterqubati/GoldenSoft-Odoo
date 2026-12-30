# Copyright GOLDEN ERP. Proprietary module.
import base64
import io
import socket
import threading

from PIL import Image, ImageDraw

from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase, tagged


class FakePrinter:
    """A TCP server on 127.0.0.1 that records what an ESC/POS printer would receive."""

    def __init__(self):
        self.sock = socket.socket()
        self.sock.bind(("127.0.0.1", 0))
        self.sock.listen(1)
        self.port = self.sock.getsockname()[1]
        self.data = b""
        self.thread = threading.Thread(target=self._serve, daemon=True)
        self.thread.start()

    def _serve(self):
        conn, _ = self.sock.accept()
        with conn:
            while chunk := conn.recv(65536):
                self.data += chunk

    def close(self):
        self.thread.join(5)
        self.sock.close()


@tagged("post_install", "-at_install", "gs")
class TestGsPosPrinter(TransactionCase):

    def _png(self, w=700, h=300):
        img = Image.new("RGB", (w, h), "white")
        ImageDraw.Draw(img).rectangle((10, 10, 200, 100), fill="black")
        buf = io.BytesIO()
        img.save(buf, "PNG")
        return base64.b64encode(buf.getvalue()).decode()

    def test_print_reaches_printer_as_raster(self):
        fake = FakePrinter()
        printer = self.env["pos.printer"].create({
            "name": "المطبخ", "printer_type": "gs_escpos", "printer_ip": "127.0.0.1",
            "gs_port": fake.port, "paper_size": "80"})
        res = printer.gs_print_image(self._png())
        fake.close()
        self.assertTrue(res["result"], res)
        self.assertTrue(fake.data.startswith(b"\x1b@"))
        self.assertIn(b"\x1dv0\x00", fake.data)
        # 700 px wide image scaled to 576 dots = 72 bytes per row
        idx = fake.data.index(b"\x1dv0\x00") + 4
        self.assertEqual(fake.data[idx] + 256 * fake.data[idx + 1], 72)
        self.assertTrue(fake.data.endswith(b"\x1dV\x42\x00"))

    def test_unreachable_printer_reports_error(self):
        sock = socket.socket()
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        sock.close()  # nothing listens there now
        printer = self.env["pos.printer"].create({
            "name": "بار", "printer_type": "gs_escpos", "printer_ip": "127.0.0.1", "gs_port": port})
        res = printer.gs_print_image(self._png(100, 50))
        self.assertFalse(res["result"])
        self.assertIn("127.0.0.1", res["error"])

    def test_ip_required(self):
        with self.assertRaises(ValidationError):
            self.env["pos.printer"].create({"name": "x", "printer_type": "gs_escpos", "printer_ip": False})

    def test_loaded_in_pos(self):
        self.assertIn("gs_port", self.env["pos.printer"]._load_pos_data_fields(self.env["pos.config"]))

    def test_check_status(self):
        fake = FakePrinter()
        up = self.env["pos.printer"].create({
            "name": "المطبخ", "printer_type": "gs_escpos", "printer_ip": "127.0.0.1", "gs_port": fake.port})
        sock = socket.socket()
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        sock.close()
        down = self.env["pos.printer"].create({
            "name": "الشواية", "printer_type": "gs_escpos", "printer_ip": "127.0.0.1", "gs_port": port})
        self.assertEqual(up.gs_state, "unknown")
        res = (up | down).action_gs_check()
        fake.close()
        self.assertEqual((up.gs_state, down.gs_state), ("ok", "error"))
        self.assertTrue(up.gs_checked_at)
        self.assertIn("الشواية", res["params"]["message"])
        self.assertEqual(up.gs_address, f"127.0.0.1:{fake.port}")

    def test_windows_printer(self):
        with self.assertRaises(ValidationError):
            self.env["pos.printer"].create({"name": "x", "printer_type": "gs_windows"})
        p = self.env["pos.printer"].create({"name": "فواتير", "printer_type": "gs_windows",
                                            "gs_windows_name": "XP-80C", "use_type": "receipt"})
        self.assertEqual(p.gs_address, "XP-80C")
        self.assertTrue(p.gs_windows_list)
        if p._gs_win32() is None:
            # this server is not Windows: a clear message, never a crash
            self.assertEqual(p.gs_windows_printers(), [])
            res = p.gs_print_image(self._png(100, 50))
            self.assertFalse(res["result"])
            self.assertIn("ويندوز", res["error"])
            ok, msg = p._gs_probe()
            self.assertFalse(ok)
            with self.assertRaises(ValidationError):
                p.action_gs_use_default()

    def test_kitchen_printer_for_a_register(self):
        config = self.env["pos.config"].create({"name": "صالة الاختبار"})
        self.assertFalse(config.use_order_printer)
        cat = self.env["pos.category"].create({"name": "مشويات"})
        p = self.env["pos.printer"].create({
            "name": "الشواية", "printer_type": "gs_escpos", "printer_ip": "10.0.0.50", "use_type": "preparation",
            "product_categories_ids": [(6, 0, cat.ids)], "gs_config_ids": [(6, 0, config.ids)]})
        self.assertIn(p, config.preparation_printer_ids)
        self.assertTrue(config.use_order_printer, "choosing the register turns on its kitchen printing")

    def test_printers_screen(self):
        action = self.env.ref("gs_pos_printer.action_gs_printers")
        self.assertEqual(action.res_model, "pos.printer")
        self.assertTrue(self.env.ref("gs_pos_printer.menu_gs_printers").active)
        self.assertFalse(self.env.ref("point_of_sale.menu_pos_printers").active, "one printers screen only")

    def test_follow_windows_default(self):
        p = self.env["pos.printer"].create({"name": "الفواتير", "printer_type": "gs_windows",
                                            "gs_windows_default": True, "use_type": "receipt"})
        self.assertFalse(p.gs_windows_name, "no name needed: it follows Windows")
        self.assertIn("الافتراضية في ويندوز", p.gs_address)
        if p._gs_win32() is None:
            res = p.gs_print_image(self._png(100, 50))
            self.assertFalse(res["result"])
            self.assertIn("ويندوز", res["error"])
            self.assertFalse(p._gs_probe()[0])

    def test_receipt_printer_prints_after_payment(self):
        config = self.env["pos.config"].create({"name": "كاشير الفحص"})
        self.assertFalse(config.iface_print_auto)
        p = self.env["pos.printer"].create({"name": "فواتير الكاشير", "printer_type": "gs_escpos",
                                            "printer_ip": "10.0.0.60", "use_type": "receipt",
                                            "pos_config_ids": [(6, 0, config.ids)]})
        self.assertIn(p, config.receipt_printer_ids)
        self.assertTrue(config.iface_print_auto, "a receipt printer for a register prints each receipt")
        self.assertEqual(p.paper_size, "80")

    def test_windows_user_default_off_windows(self):
        self.assertEqual(self.env["pos.printer"]._gs_user_default_printer(["XP-80C"]), "")
