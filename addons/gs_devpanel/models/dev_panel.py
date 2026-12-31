# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""The developer panel: one screen for the system administrator with what a developer would do."""
from odoo import fields, models
from odoo.exceptions import UserError


class GsDevPanel(models.TransientModel):
    _name = "gs.dev.panel"
    _description = "لوحة المطور"

    screen_count = fields.Integer("الشاشات المعدّلة", compute="_compute_counts")
    field_count = fields.Integer("الحقول المضافة", compute="_compute_counts")
    design_count = fields.Integer("تصاميم فواتير الكاشير", compute="_compute_counts")

    def _compute_counts(self):
        screens = self.env["gs.dev.screen"].search_count([("state", "=", "applied")])
        added = self.env["ir.model.fields"].sudo().search_count([("name", "like", "x_gs_f"), ("state", "=", "manual")])
        designs = self.env["gs.receipt.design"].search_count([])
        for p in self:
            p.screen_count, p.field_count, p.design_count = screens, added, designs

    def _act(self, xmlid, **extra):
        action = self.env["ir.actions.act_window"]._for_xml_id(xmlid)
        action.update(extra)
        return action

    def action_screens(self):
        return self._act("gs_devpanel.action_gs_dev_screen")

    def action_new_screen(self):
        return self._act("gs_devpanel.action_gs_dev_screen", views=[(False, "form")], view_mode="form", res_id=False)

    def action_receipts(self):
        return self._act("gs_receipt_design.action_gs_receipt_design")

    def action_document_layout(self):
        return self._act("web.action_base_document_layout_configurator")

    def action_reports(self):
        return self._act("base.ir_action_report")

    def action_views(self):
        return self._act("base.action_ui_view")

    def action_qweb(self):
        return self._act("base.action_ui_view", domain=[("type", "=", "qweb")], name="قوالب الطباعة (QWeb)")

    def action_fields(self):
        return self._act("base.action_model_fields", domain=[("state", "=", "manual")], name="الحقول المضافة")

    def action_debug(self):
        if not self.env.user.has_group("base.group_system"):
            raise UserError("وضع المطور لمدير النظام فقط.")
        return {"type": "ir.actions.act_url", "url": "/odoo?debug=1", "target": "self"}

    def action_debug_off(self):
        return {"type": "ir.actions.act_url", "url": "/odoo?debug=", "target": "self"}
