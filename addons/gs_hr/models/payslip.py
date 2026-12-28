from datetime import datetime, time

from odoo import models


class GsPayslip(models.Model):
    _inherit = "gs.payslip"

    def _gs_fill_from_employee(self):
        super()._gs_fill_from_employee()
        for s in self:
            vals = {}
            # approved penalties of the month, not yet deducted
            if not s.penalty:
                vios = s._gs_violations()
                if vios:
                    vals["penalty"] = sum(vios.mapped("amount"))
            # approved unpaid time off in the month
            if not s.absence_days:
                days = s._gs_unpaid_leave_days()
                if days:
                    vals["absence_days"] = days
            if vals:
                s.write(vals)

    def _gs_violations(self):
        self.ensure_one()
        return self.env["gs.hr.violation"].search([
            ("employee_id", "=", self.employee_id.id), ("state", "=", "approved"),
            ("date", ">=", self.date_from), ("date", "<=", self.date_to), ("amount", ">", 0)])

    def _gs_unpaid_leave_days(self):
        self.ensure_one()
        Leave = self.env["hr.leave"]
        type_field = "work_entry_type_id" if "work_entry_type_id" in Leave._fields else "holiday_status_id"
        start, end = datetime.combine(self.date_from, time.min), datetime.combine(self.date_to, time.max)
        leaves = Leave.sudo().search([("employee_id", "=", self.employee_id.id), ("state", "=", "validate"),
                                      ("date_from", "<=", end), ("date_to", ">=", start)])
        total = 0.0
        for lv in leaves.filtered(lambda l: l[type_field].unpaid):
            span = (lv.date_to - lv.date_from).total_seconds() or 1
            inside = (min(lv.date_to, end) - max(lv.date_from, start)).total_seconds()
            total += lv.number_of_days * max(inside, 0) / span
        return round(total, 2)

    def action_post(self):
        res = super().action_post()
        for s in self:
            vios = s._gs_violations()
            if vios and s.penalty:
                vios.write({"state": "applied", "payslip_id": s.id})
        return res
