# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""The system settings screen (one screen, a tab per system, like the desktop systems)."""
from odoo import fields, models

PDF_STATES = {
    "ok": "جاهزة",
    "upgrade": "تعمل (إصدار قديم من محرك الطباعة)",
    "workers": "تحتاج إعداد الخادم",
    "broken": "محرك الطباعة لا يستجيب",
    "install": "محرك الطباعة غير مثبّت",
}


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    gs_month_days = fields.Integer(related="company_id.gs_month_days", readonly=False)
    gs_pdf_state = fields.Char(string="طباعة التقارير (PDF)", compute="_compute_gs_pdf_state")

    def _compute_gs_pdf_state(self):
        report = self.env["ir.actions.report"]
        engine = report._get_pdf_engine()
        state = report.get_pdf_engine_state(engine)
        for rec in self:
            rec.gs_pdf_state = PDF_STATES.get(state, state)

    def action_gs_printers(self):
        return self.env["ir.actions.act_window"]._for_xml_id("gs_pos_printer.action_gs_printers")
