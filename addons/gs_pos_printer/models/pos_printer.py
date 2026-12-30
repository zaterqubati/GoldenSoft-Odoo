# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""Kitchen and receipt printers driven by the Odoo server.

Two kinds: an ESC/POS printer on the network (IP and port 9100), and a printer installed in
Windows on the PC that runs GOLDEN ERP (USB or shared), which gets the same ESC/POS bytes as a
raw print job. The printers screen checks each one and prints a test ticket.


The POS renders each ticket to an image (as it does for Epson printers) and hands it to the
server, which turns it into ESC/POS raster commands and sends them to <printer_ip>:<gs_port>.
Printing an image keeps Arabic text correct on printers without Arabic code pages.
"""
import base64
import io
import logging
import socket
import sys

from odoo import api, fields, models
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

DOTS = {"58": 384, "80": 576}           # printable width in dots at 203 dpi
BAND = 128                              # rows per raster command (safe for cheap printers)


class PosPrinter(models.Model):
    _inherit = "pos.printer"

    printer_type = fields.Selection(selection_add=[("gs_escpos", "طابعة شبكة ESC/POS"),
                                                   ("gs_windows", "طابعة مثبّتة في ويندوز")],
                                    ondelete={"gs_escpos": "set default", "gs_windows": "set default"})
    gs_port = fields.Integer(string="منفذ الطابعة", default=9100)
    gs_windows_name = fields.Char(string="اسم الطابعة في ويندوز",
                                  help="الاسم كما يظهر في إعدادات الطابعات في ويندوز على جهاز الخادم.")
    gs_windows_default = fields.Boolean(
        string="الطابعة الافتراضية في ويندوز",
        help="تطبع دائماً على الطابعة التي يحددها المستخدم «افتراضية» في لوحة تحكم الطابعات في ويندوز "
             "على جهاز الخادم؛ إذا غيّرها هناك تتبعها هذه الطابعة دون تعديل هنا.")
    gs_windows_list = fields.Text(string="الطابعات المثبّتة على الخادم", compute="_compute_gs_windows_list")
    gs_config_ids = fields.Many2many("pos.config", "pos_config_printer_rel", "printer_id", "config_id",
                                     string="نقاط البيع (طلبات المطبخ)")
    gs_state = fields.Selection([("unknown", "لم تُفحص"), ("ok", "جاهزة"), ("error", "لا تستجيب")],
                                string="الحالة", default="unknown", readonly=True, copy=False)
    gs_state_message = fields.Char(string="نتيجة الفحص", readonly=True, copy=False)
    gs_checked_at = fields.Datetime(string="آخر فحص", readonly=True, copy=False)
    gs_address = fields.Char(string="العنوان", compute="_compute_gs_address")

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["gs_port"]

    # ------------------------------------------------------------ Windows printers
    @staticmethod
    def _gs_win32():
        if sys.platform != "win32":
            return None
        try:
            import win32print  # shipped with Odoo on Windows (pypiwin32)
        except ImportError:
            return None
        return win32print

    @api.model
    def gs_windows_printers(self):
        """[(name, is_default)] of the printers installed on the server PC; [] elsewhere."""
        w = self._gs_win32()
        if not w:
            return []
        flags = w.PRINTER_ENUM_LOCAL | w.PRINTER_ENUM_CONNECTIONS
        names = sorted({p[2] for p in w.EnumPrinters(flags)})
        default = self._gs_user_default_printer(names)
        if not default:
            try:
                default = w.GetDefaultPrinter()
            except Exception:  # noqa: BLE001 - no default printer set
                default = ""
        return [(n, n == default) for n in names]

    @staticmethod
    def _gs_user_default_printer(names):
        """The default printer of the person signed in to Windows.

        GOLDEN ERP runs as a Windows service (the SYSTEM account), and the default printer is a
        setting of each Windows user: the service's own «default» is not the one the cashier
        chose in the printers control panel. It is read from the signed-in users' settings, and
        kept only if the service can print on it (a printer installed on this PC).
        """
        try:
            import winreg
        except ImportError:
            return ""
        found = []
        try:
            with winreg.OpenKey(winreg.HKEY_USERS, "") as users:
                i = 0
                while True:
                    try:
                        sid = winreg.EnumKey(users, i)
                    except OSError:
                        break
                    i += 1
                    if not sid.startswith("S-1-5-21-") or sid.endswith("_Classes"):
                        continue
                    try:
                        with winreg.OpenKey(users, sid + r"\Software\Microsoft\Windows NT\CurrentVersion\Windows") as k:
                            device, _t = winreg.QueryValueEx(k, "Device")
                    except OSError:
                        continue
                    name = (device or "").split(",")[0].strip()
                    if name:
                        found.append(name)
        except OSError:
            return ""
        for name in found:
            if name in names:
                return name
        return ""

    def _compute_gs_windows_list(self):
        printers = self.gs_windows_printers()
        text = "\n".join(f"{n}{'  (الافتراضية)' if d else ''}" for n, d in printers) or \
            "لا توجد طابعات ويندوز ظاهرة (الخادم ليس على ويندوز، أو لم تُثبّت طابعة)."
        for rec in self:
            rec.gs_windows_list = text

    @api.model
    def gs_windows_default_name(self):
        return next((n for n, d in self.gs_windows_printers() if d), "")

    def _gs_windows_target(self):
        """The Windows printer this record prints on now."""
        self.ensure_one()
        if self.gs_windows_default:
            return self.gs_windows_default_name()
        return (self.gs_windows_name or "").strip()

    @api.depends("printer_type", "printer_ip", "gs_port", "gs_windows_name", "gs_windows_default")
    def _compute_gs_address(self):
        for rec in self:
            if rec.printer_type == "gs_windows" and rec.gs_windows_default:
                now = rec.gs_windows_default_name()
                rec.gs_address = f"الافتراضية في ويندوز ({now})" if now else "الافتراضية في ويندوز"
            elif rec.printer_type == "gs_windows":
                rec.gs_address = rec.gs_windows_name or ""
            elif rec.printer_type == "gs_escpos":
                rec.gs_address = f"{rec.printer_ip or ''}:{rec.gs_port or 9100}"
            else:
                rec.gs_address = rec.printer_ip or ""

    def action_gs_use_default(self):
        default = self.gs_windows_default_name()
        if not default:
            raise ValidationError("لا توجد طابعة افتراضية في ويندوز على جهاز الخادم.")
        self.write({"printer_type": "gs_windows", "gs_windows_name": default})

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        records._gs_enable_order_printer()
        return records

    def write(self, vals):
        res = super().write(vals)
        if "gs_config_ids" in vals or "pos_config_ids" in vals or "use_type" in vals:
            self._gs_enable_order_printer()
        return res

    def _gs_enable_order_printer(self):
        """A kitchen printer chosen for a register turns on the register's kitchen printing; a
        receipt printer chosen for a register prints each receipt after the payment."""
        configs = self.filtered(lambda p: p.use_type == "preparation").gs_config_ids.filtered(lambda c: not c.use_order_printer)
        if configs:
            configs.sudo().write({"use_order_printer": True})
        receipt = self.filtered(lambda p: p.use_type == "receipt").pos_config_ids.filtered(lambda c: not c.iface_print_auto)
        if receipt:
            receipt.sudo().write({"iface_print_auto": True})

    @api.onchange("printer_ip")
    def _onchange_printer_ip(self):
        # the Epson-only domain rewriting must not touch a plain IP address
        epson = self.filtered(lambda p: p.printer_type == "epson_epos")
        if epson:
            return super(PosPrinter, epson)._onchange_printer_ip()

    @api.constrains("printer_type", "printer_ip", "gs_port", "gs_windows_name", "gs_windows_default")
    def _gs_check_ip(self):
        for rec in self.filtered(lambda p: p.printer_type == "gs_escpos"):
            if not rec.printer_ip:
                raise ValidationError("أدخل عنوان IP للطابعة.")
            if not 0 < rec.gs_port < 65536:
                raise ValidationError("رقم المنفذ غير صحيح.")
        for rec in self.filtered(lambda p: p.printer_type == "gs_windows" and not p.gs_windows_default):
            if not (rec.gs_windows_name or "").strip():
                raise ValidationError("اختر اسم الطابعة كما هو في ويندوز.")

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
        if self.printer_type == "gs_windows":
            return self._gs_send_windows(payload)
        timeout = max((self.timeout or 3000) / 1000.0, 2.0)
        with socket.create_connection((self.printer_ip.strip(), self.gs_port or 9100), timeout=timeout) as s:
            s.sendall(payload)

    def _gs_send_windows(self, payload):
        w = self._gs_win32()
        if not w:
            raise OSError("طابعات ويندوز تعمل فقط عندما يكون الخادم على ويندوز.")
        name = self._gs_windows_target()
        if not name:
            raise OSError("لا توجد طابعة افتراضية في ويندوز: حدّدها من لوحة تحكم الطابعات.")
        try:
            handle = w.OpenPrinter(name)
        except Exception as e:  # noqa: BLE001 - pywintypes.error
            raise OSError(f"الطابعة غير موجودة في ويندوز على جهاز الخادم: {name}. إن كانت مشاركة من جهاز آخر "
                          "فثبّتها على جهاز الخادم نفسه، أو أضفها طابعة شبكة بعنوانها.") from e
        try:
            w.StartDocPrinter(handle, 1, ("GOLDEN ERP", None, "RAW"))
            try:
                w.StartPagePrinter(handle)
                w.WritePrinter(handle, payload)
                w.EndPagePrinter(handle)
            finally:
                w.EndDocPrinter(handle)
        except Exception as e:  # noqa: BLE001
            raise OSError(str(e)) from e
        finally:
            w.ClosePrinter(handle)

    # ------------------------------------------------------------ status
    def _gs_probe(self):
        """(ok, message) without printing anything."""
        self.ensure_one()
        if self.printer_type == "gs_windows":
            w = self._gs_win32()
            if not w:
                return False, "الخادم ليس على ويندوز."
            names = [n for n, _d in self.gs_windows_printers()]
            target = self._gs_windows_target()
            if not target:
                return False, "لا توجد طابعة افتراضية في ويندوز: حدّدها من لوحة تحكم الطابعات."
            if target not in names:
                return False, "الطابعة غير موجودة في ويندوز."
            try:
                handle = w.OpenPrinter(target)
                try:
                    info = w.GetPrinter(handle, 2)
                finally:
                    w.ClosePrinter(handle)
            except Exception as e:  # noqa: BLE001
                return False, str(e)
            status = info.get("Status", 0) if isinstance(info, dict) else 0
            offline = 0x80 | 0x400 | 0x2 | 0x8 | 0x10   # offline, not available, error, paper jam, paper out
            if status & offline:
                return False, f"ويندوز يبلغ أن الطابعة متوقفة (رمز {status})."
            return True, f"جاهزة ({target})" if self.gs_windows_default else "جاهزة"
        if not self.printer_ip:
            return False, "لا يوجد عنوان IP."
        port = (self.gs_port or 9100) if self.printer_type == "gs_escpos" else 80
        try:
            with socket.create_connection((self.printer_ip.strip(), port), timeout=3):
                pass
        except OSError as e:
            return False, f"لا يمكن الوصول إلى {self.printer_ip}:{port} ({e})"
        return True, "جاهزة"

    def action_gs_check(self):
        for rec in self:
            ok, msg = rec._gs_probe()
            rec.write({"gs_state": "ok" if ok else "error", "gs_state_message": msg,
                       "gs_checked_at": fields.Datetime.now()})
        if len(self) == 1:
            return {"type": "ir.actions.client", "tag": "display_notification",
                    "params": {"type": "success" if self.gs_state == "ok" else "danger",
                               "title": self.name, "message": self.gs_state_message}}
        bad = self.filtered(lambda p: p.gs_state == "error")
        return {"type": "ir.actions.client", "tag": "display_notification",
                "params": {"type": "warning" if bad else "success", "title": "فحص الطابعات",
                           "message": (f"لا تستجيب: {', '.join(bad.mapped('name'))}" if bad
                                       else f"كل الطابعات جاهزة ({len(self)}).")}}

    def gs_print_image(self, image_b64):
        """Called by the POS for every ticket. Returns {"result": bool, "error": str}."""
        self.ensure_one()
        self.env["gs.license"]._check("الطباعة")
        try:
            self._gs_send(self._gs_raster(base64.b64decode(image_b64)))
            return {"result": True}
        except OSError as e:
            _logger.warning("GOLDEN ERP printer %s (%s:%s): %s", self.name, self.printer_ip, self.gs_port, e)
            return {"result": False, "error": f"لا يمكن الوصول إلى الطابعة {self.name} ({self.gs_address}): {e}"}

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
        d.text((24, 40), f"GOLDEN ERP - {self.gs_address}", fill=0)
        d.text((24, 90), "GOLDEN ERP - Printer ready", fill=0)
        buf = io.BytesIO()
        img.save(buf, "PNG")
        res = self.gs_print_image(base64.b64encode(buf.getvalue()).decode())
        self.write({"gs_state": "ok" if res["result"] else "error",
                    "gs_state_message": "طُبعت ورقة الفحص." if res["result"] else res["error"],
                    "gs_checked_at": fields.Datetime.now()})
        return {"type": "ir.actions.client", "tag": "display_notification",
                "params": {"type": "success" if res["result"] else "danger",
                           "title": "فحص الطابعة",
                           "message": "تمت الطباعة." if res["result"] else res["error"]}}
