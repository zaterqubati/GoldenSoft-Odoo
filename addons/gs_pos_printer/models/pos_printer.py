# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""ESC/POS network printers driven by the Odoo server.

The POS renders each ticket to an image (as it does for Epson printers) and hands it to the
server, which turns it into ESC/POS raster commands and sends them to <printer_ip>:<gs_port>.
Printing an image keeps Arabic text correct on printers without Arabic code pages.
"""
import base64
import io
import logging
import socket

from odoo import api, fields, models
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

DOTS = {"58": 384, "80": 576}           # printable width in dots at 203 dpi
BAND = 128                              # rows per raster command (safe for cheap printers)


class PosPrinter(models.Model):
    _inherit = "pos.printer"

    printer_type = fields.Selection(selection_add=[("gs_escpos", "طابعة شبكة ESC/POS")],
                                    ondelete={"gs_escpos": "set default"})
    gs_port = fields.Integer(string="منفذ الطابعة", default=9100)

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["gs_port"]

    @api.onchange("printer_ip")
    def _onchange_printer_ip(self):
        # the Epson-only domain rewriting must not touch a plain IP address
        epson = self.filtered(lambda p: p.printer_type == "epson_epos")
        if epson:
            return super(PosPrinter, epson)._onchange_printer_ip()

    @api.constrains("printer_type", "printer_ip", "gs_port")
    def _gs_check_ip(self):
        for rec in self.filtered(lambda p: p.printer_type == "gs_escpos"):
            if not rec.printer_ip:
                raise ValidationError("أدخل عنوان IP للطابعة.")
            if not 0 < rec.gs_port < 65536:
                raise ValidationError("رقم المنفذ غير صحيح.")

    # ------------------------------------------------------------ ESC/POS
    def _gs_raster(self, image_bytes):
        from PIL import Image
        img = Image.open(io.BytesIO(image_bytes))
        if img.mode in ("RGBA", "LA", "P"):
            img = img.convert("RGBA")
            background = Image.new("RGBA", img.size, "white")
            img = Image.alpha_composite(background, img)
        img = img.convert("L")
        width = DOTS.get(str(self.paper_size), 576)
        if img.width > width:
            img = img.resize((width, max(1, round(img.height * width / img.width))))
        img = img.point(lambda v: 0 if v < 160 else 255, mode="1")
        row_bytes = (img.width + 7) // 8
        out = bytearray(b"\x1b@")                       # initialise
        for top in range(0, img.height, BAND):
            band = img.crop((0, top, img.width, min(top + BAND, img.height)))
            # PIL 1-bit: 0 = black. ESC/POS raster: 1 = black, so invert the packed bytes
            data = bytes(b ^ 0xFF for b in band.tobytes())
            padded = bytearray()
            stride = (band.width + 7) // 8
            for y in range(band.height):
                padded += data[y * stride:(y + 1) * stride].ljust(row_bytes, b"\x00")
            out += b"\x1dv0\x00" + bytes([row_bytes & 0xFF, row_bytes >> 8,
                                          band.height & 0xFF, band.height >> 8]) + padded
        out += b"\n\n\n\x1dV\x42\x00"                  # feed and cut
        return bytes(out)

    def _gs_send(self, payload):
        self.ensure_one()
        timeout = max((self.timeout or 3000) / 1000.0, 2.0)
        with socket.create_connection((self.printer_ip.strip(), self.gs_port or 9100), timeout=timeout) as s:
            s.sendall(payload)

    def gs_print_image(self, image_b64):
        """Called by the POS for every ticket. Returns {"result": bool, "error": str}."""
        self.ensure_one()
        self.env["gs.license"]._check("الطباعة")
        try:
            self._gs_send(self._gs_raster(base64.b64decode(image_b64)))
            return {"result": True}
        except OSError as e:
            _logger.warning("Golden Soft printer %s (%s:%s): %s", self.name, self.printer_ip, self.gs_port, e)
            return {"result": False, "error": f"لا يمكن الوصول إلى الطابعة {self.name} ({self.printer_ip}:{self.gs_port}): {e}"}

    def gs_open_cashbox(self):
        self.ensure_one()
        try:
            self._gs_send(b"\x1bp\x00\x19\xfa")         # drawer pulse on pin 2
            return {"result": True}
        except OSError as e:
            return {"result": False, "error": str(e)}

    def action_gs_test_print(self):
        """'Test print' button: a small ticket from the server."""
        from PIL import Image, ImageDraw
        self.ensure_one()
        img = Image.new("L", (DOTS.get(str(self.paper_size), 576), 160), 255)
        d = ImageDraw.Draw(img)
        d.rectangle((4, 4, img.width - 5, 155), outline=0, width=4)
        d.text((24, 40), f"Golden Soft - {self.printer_ip}:{self.gs_port}", fill=0)
        d.text((24, 90), "Golden Soft - Printer ready", fill=0)
        buf = io.BytesIO()
        img.save(buf, "PNG")
        res = self.gs_print_image(base64.b64encode(buf.getvalue()).decode())
        return {"type": "ir.actions.client", "tag": "display_notification",
                "params": {"type": "success" if res["result"] else "danger",
                           "title": "فحص الطابعة",
                           "message": "تمت الطباعة." if res["result"] else res["error"]}}
