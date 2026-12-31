# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""Change a screen without programming.

The administrator picks a screen (a form or a list of a model), reads its fields, and for each
one chooses: hide it, give it another name, or add a new field after it. Applying writes one
extension view of GOLDEN ERP on top of the screen (Odoo's own view is never touched); «استعادة
الشكل الأصلي» deletes that extension and the screen is as it was. Odoo checks the extension when
it is written, so a change that would break the screen is refused before it is saved.
"""
import re

from lxml import etree

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

VIEW_TYPES = [("form", "شاشة إدخال (نموذج)"), ("list", "قائمة (جدول)")]
FIELD_TYPES = [
    ("char", "نص قصير"), ("text", "نص طويل"), ("integer", "عدد صحيح"), ("float", "رقم عشري"),
    ("date", "تاريخ"), ("datetime", "تاريخ ووقت"), ("boolean", "خانة اختيار (نعم/لا)"),
    ("selection", "قائمة اختيارات"), ("many2one", "ربط بسجل آخر"),
]


class GsDevScreen(models.Model):
    _name = "gs.dev.screen"
    _description = "تخصيص شاشة"
    _order = "model_id, view_type"

    name = fields.Char("الاسم", compute="_compute_name", store=True)
    model_id = fields.Many2one("ir.model", "البيانات (النموذج)", required=True, ondelete="cascade",
                               domain=[("transient", "=", False)])
    model = fields.Char(related="model_id.model", store=True)
    view_type = fields.Selection(VIEW_TYPES, "نوع الشاشة", required=True, default="form")
    base_view_id = fields.Many2one("ir.ui.view", "الشاشة الأصلية", compute="_compute_base_view", store=True,
                                   readonly=False, domain="[('model', '=', model), ('type', '=', view_type), "
                                                          "('inherit_id', '=', False)]")
    custom_view_id = fields.Many2one("ir.ui.view", "التعديل المطبّق", readonly=True, copy=False)
    line_ids = fields.One2many("gs.dev.screen.line", "screen_id", "الحقول")
    state = fields.Selection([("draft", "لم يُطبّق"), ("applied", "مطبّق")], "الحالة", default="draft", readonly=True)
    note = fields.Text("ملاحظات")

    _one_per_view = models.Constraint("UNIQUE(base_view_id)", "لهذه الشاشة تخصيص من قبل، افتحه وعدّله.")

    @api.depends("model_id", "view_type")
    def _compute_name(self):
        types = dict(VIEW_TYPES)
        for s in self:
            s.name = f"{s.model_id.name or ''} - {types.get(s.view_type, '')}" if s.model_id else ""

    @api.depends("model_id", "view_type")
    def _compute_base_view(self):
        for s in self:
            if not s.model_id:
                s.base_view_id = False
                continue
            view_id = self.env[s.model_id.model].sudo().get_views([(False, s.view_type)])["views"][s.view_type]["id"]
            s.base_view_id = view_id or False

    # ------------------------------------------------------------ reading the screen
    def _arch(self):
        """The screen as users see it now, without GOLDEN ERP's own change."""
        self.ensure_one()
        Model = self.env[self.model].sudo()
        if self.custom_view_id and self.custom_view_id.active:
            self.custom_view_id.sudo().active = False
            try:
                arch = Model.get_view(self.base_view_id.id, self.view_type)["arch"]
            finally:
                self.custom_view_id.sudo().active = True
        else:
            arch = Model.get_view(self.base_view_id.id, self.view_type)["arch"]
        return etree.fromstring(arch)

    def _top_fields(self):
        """The fields of the screen itself, in their order (not those of a table inside it)."""
        root = self._arch()
        names = []
        for node in root.iter("field"):
            if any(a.tag == "field" for a in node.iterancestors()):
                continue
            name = node.get("name")
            if name and name not in names:
                names.append(name)
        return names

    def action_load_fields(self):
        for s in self:
            if not s.base_view_id:
                raise UserError("لا توجد شاشة من هذا النوع لهذه البيانات.")
            Model = self.env[s.model].sudo()
            have = {line.field_name for line in s.line_ids}
            seq = max(s.line_ids.mapped("sequence") or [0])
            vals = []
            for name in s._top_fields():
                if name in have or name not in Model._fields:
                    continue
                seq += 1
                vals.append({"screen_id": s.id, "sequence": seq, "field_name": name,
                             "original_label": Model._fields[name].get_description(self.env)["string"]})
            self.env["gs.dev.screen.line"].create(vals)

    # ------------------------------------------------------------ writing the change
    def _build_arch(self):
        self.ensure_one()
        hide_attr = "column_invisible" if self.view_type == "list" else "invisible"
        root = self._arch()
        has_sheet = self.view_type == "form" and root.find(".//sheet") is not None
        parts = []
        for line in self.line_ids.sorted("sequence"):
            name = line.field_name
            if line.added:
                anchor = line.anchor_field or ""
                node = f'<field name="{name}"/>' if not line.label else f'<field name="{name}" string="{_esc(line.label)}"/>'
                if anchor:
                    parts.append(f'<xpath expr="//field[@name=\'{anchor}\']" position="after">{node}</xpath>')
                else:
                    target = "//list" if self.view_type == "list" else "//sheet" if has_sheet else "//form"
                    parts.append(f'<xpath expr="{target}" position="inside">{node}</xpath>')
                continue
            attrs = []
            if line.hidden:
                attrs.append(f'<attribute name="{hide_attr}">1</attribute>')
            if line.label:
                attrs.append(f'<attribute name="string">{_esc(line.label)}</attribute>')
            if line.required:
                attrs.append('<attribute name="required">1</attribute>')
            if line.readonly:
                attrs.append('<attribute name="readonly">1</attribute>')
            if attrs:
                parts.append(f'<xpath expr="//field[@name=\'{name}\']" position="attributes">{"".join(attrs)}</xpath>')
            # a field shown with its own label element: the label follows the field
            if root.xpath(f"//label[@for='{name}']"):
                label_attrs = []
                if line.hidden:
                    label_attrs.append(f'<attribute name="{hide_attr}">1</attribute>')
                if line.label:
                    label_attrs.append(f'<attribute name="string">{_esc(line.label)}</attribute>')
                if label_attrs:
                    parts.append(f'<xpath expr="//label[@for=\'{name}\']" position="attributes">{"".join(label_attrs)}</xpath>')
        return "<data>" + "".join(parts) + "</data>" if parts else ""

    def action_apply(self):
        for s in self:
            arch = s._build_arch()
            View = self.env["ir.ui.view"].sudo()
            if not arch:
                s.action_reset()
                continue
            vals = {"name": f"gs_dev_{s.model}_{s.view_type}", "model": s.model, "inherit_id": s.base_view_id.id,
                    "mode": "extension", "priority": 990, "arch_db": arch, "active": True}
            try:
                with self.env.cr.savepoint():
                    if s.custom_view_id:
                        s.custom_view_id.sudo().write(vals)
                    else:
                        s.custom_view_id = View.create(vals)
                    self.env[s.model].sudo().get_view(s.base_view_id.id, s.view_type)
            except (ValidationError, ValueError, UserError) as e:
                raise UserError(f"لم يُطبّق التعديل لأن الشاشة لن تعمل به:\n{e}") from e
            s.state = "applied"
        return {"type": "ir.actions.client", "tag": "display_notification",
                "params": {"type": "success", "title": "طُبّق التعديل",
                           "message": "افتح الشاشة من جديد لترى التعديل.", "next": {"type": "ir.actions.client", "tag": "soft_reload"}}}

    def action_reset(self):
        """Back to the original screen."""
        for s in self:
            if s.custom_view_id:
                s.custom_view_id.sudo().unlink()
            s.state = "draft"
        return True

    def unlink(self):
        self.action_reset()
        return super().unlink()

    def action_new_field(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": "gs.dev.field.wizard", "view_mode": "form",
                "target": "new", "name": "إضافة حقل جديد", "context": {"default_screen_id": self.id}}


def _esc(text):
    return (text or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


class GsDevScreenLine(models.Model):
    _name = "gs.dev.screen.line"
    _description = "حقل في شاشة مخصصة"
    _order = "sequence, id"
    _rec_name = "original_label"

    screen_id = fields.Many2one("gs.dev.screen", required=True, ondelete="cascade", index=True)
    sequence = fields.Integer(default=10)
    field_name = fields.Char("الاسم التقني", required=True, readonly=True)
    original_label = fields.Char("الاسم الحالي", readonly=True)
    label = fields.Char("الاسم الجديد")
    hidden = fields.Boolean("إخفاء")
    required = fields.Boolean("إلزامي")
    readonly = fields.Boolean("للقراءة فقط")
    added = fields.Boolean("حقل جديد", readonly=True)
    anchor_field = fields.Char("بعد الحقل", readonly=True)


class GsDevFieldWizard(models.TransientModel):
    _name = "gs.dev.field.wizard"
    _description = "إضافة حقل جديد إلى شاشة"

    screen_id = fields.Many2one("gs.dev.screen", required=True)
    label = fields.Char("اسم الحقل", required=True)
    ttype = fields.Selection(FIELD_TYPES, "نوع الحقل", required=True, default="char")
    options = fields.Text("الاختيارات", help="اختيار في كل سطر")
    relation_id = fields.Many2one("ir.model", "يرتبط بـ", domain=[("transient", "=", False)])
    after_line_id = fields.Many2one("gs.dev.screen.line", "يوضع بعد",
                                    domain="[('screen_id', '=', screen_id), ('added', '=', False)]")
    help_text = fields.Char("شرح يظهر للمستخدم")

    def _tech_name(self, model):
        Fields = self.env["ir.model.fields"].sudo()
        n = Fields.search_count([("model", "=", model), ("name", "like", "x_gs_f")]) + 1
        while Fields.search_count([("model", "=", model), ("name", "=", f"x_gs_f{n}")]):
            n += 1
        return f"x_gs_f{n}"

    def action_add(self):
        self.ensure_one()
        screen = self.screen_id
        if self.ttype == "selection" and not (self.options or "").strip():
            raise UserError("اكتب الاختيارات، اختياراً في كل سطر.")
        if self.ttype == "many2one" and not self.relation_id:
            raise UserError("اختر البيانات التي يرتبط بها الحقل.")
        name = self._tech_name(screen.model)
        vals = {"name": name, "model_id": screen.model_id.id, "field_description": self.label, "ttype": self.ttype,
                "state": "manual", "help": self.help_text or False}
        if self.ttype == "selection":
            opts = [o.strip() for o in self.options.splitlines() if o.strip()]
            vals["selection_ids"] = [(0, 0, {"value": f"o{i + 1}", "name": o, "sequence": i}) for i, o in enumerate(opts)]
        if self.ttype == "many2one":
            vals["relation"] = self.relation_id.model
            vals["on_delete"] = "set null"
        self.env["ir.model.fields"].sudo().create(vals)
        seq = self.after_line_id.sequence if self.after_line_id else max(screen.line_ids.mapped("sequence") or [0]) + 1
        self.env["gs.dev.screen.line"].create({
            "screen_id": screen.id, "sequence": seq, "field_name": name, "original_label": self.label,
            "added": True, "anchor_field": self.after_line_id.field_name if self.after_line_id else False})
        screen.action_apply()
        return {"type": "ir.actions.act_window", "res_model": "gs.dev.screen", "res_id": screen.id, "view_mode": "form",
                "target": "current"}
