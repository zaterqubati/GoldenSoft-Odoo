from odoo import models
from odoo.exceptions import UserError

from odoo.addons.gs_access.models.gs_guard import _person_asked, gs_check_operation
from odoo.addons.gs_access.models.gs_sod import gs_sod_check, gs_waiting_notification


class GsPayslipRun(models.Model):
    _inherit = ["gs.payslip.run", "gs.approval.mixin"]
    _name = "gs.payslip.run"

    def action_confirm(self):
        gs_check_operation(self, "approve", "action_confirm")
        if _person_asked(self, "action_confirm"):
            ready = gs_sod_check(self.filtered(lambda r: r.state == "draft"), "payroll_run",
                                 lambda r: r.create_uid, lambda r: r.total_net, "كشف الرواتب الشهري")
            waiting = self.filtered(lambda r: r.state == "draft") - ready
            if ready:
                super(GsPayslipRun, ready).action_confirm()
            if waiting:
                return gs_waiting_notification("كشف الرواتب الشهري")
            return True
        return super().action_confirm()

    def unlink(self):
        if self.filtered(lambda r: r.state != "draft"):
            raise UserError("لا يُحذف كشف الرواتب بعد اعتماده.")
        return super().unlink()


class GsSalaryAdvance(models.Model):
    _inherit = ["gs.salary.advance", "gs.approval.mixin"]
    _name = "gs.salary.advance"

    def action_pay(self):
        gs_check_operation(self, "approve", "action_pay")
        if _person_asked(self, "action_pay"):
            gs_sod_check(self, "salary_advance", lambda a: a.create_uid, lambda a: a.amount, "السلفة")
            if self.env.user._gs_effective_assignments():
                # the approver holds "advances: approve"; the cash entry is written for them
                return super(GsSalaryAdvance, self.sudo()).action_pay()
        return super().action_pay()

    def unlink(self):
        if self.filtered(lambda a: a.state != "draft"):
            raise UserError("لا تُحذف سلفة بعد صرفها.")
        return super().unlink()
