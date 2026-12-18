# Copyright Golden Soft. Proprietary module.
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
