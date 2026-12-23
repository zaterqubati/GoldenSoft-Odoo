from odoo import fields, models

PAY = [("role", "حسب دوره"), ("yes", "مسموح"), ("no", "ممنوع")]


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    gs_pos_role_id = fields.Many2one("gs.role", "دوره في الكاشير",
                                     help="لموظف الكاشير الذي يدخل برقمه السري دون حساب مستخدم. "
                                          "إن كان للموظف حساب مستخدم تُضاف أدوار حسابه.")
    gs_pos_discount_limit = fields.Boolean("سقف خصم خاص بالموظف")
    gs_pos_max_discount = fields.Float("سقف خصمه %", help="يُطبَّق الأقل بين هذا وسقف دوره.")
    gs_pos_floor_ids = fields.Many2many("restaurant.floor", "gs_employee_floor_rel", "employee_id", "floor_id",
                                        string="الصالات المسموحة", help="فارغ = كل الصالات.")
    gs_pos_pay = fields.Selection(PAY, "القبض", default="role", required=True,
                                  help="الدفع وإيداع وسحب النقد في الكاشير.")

    def _gs_pos_roles(self):
        self.ensure_one()
        emp = self.sudo()
        roles = emp.gs_pos_role_id.filtered("active")
        if emp.user_id:
            roles |= emp.user_id._gs_effective_assignments().role_id
        return roles

    def _gs_pos_rights(self):
        """None = not managed by Golden Soft roles (Odoo's own register rules apply)."""
        self.ensure_one()
        roles = self._gs_pos_roles()
        if not roles:
            return None
        discount = max(roles.mapped("pos_max_discount") or [0.0])
        if self.sudo().gs_pos_discount_limit:
            discount = min(discount, self.sudo().gs_pos_max_discount)
        return {
            "discount": discount,
            "price": any(roles.mapped("pos_can_change_price")),
            "cancel": any(roles.mapped("pos_can_cancel_sent")),
            "remove": any(roles.mapped("pos_can_remove_sent")),
            "pay": self._gs_pos_can_pay(roles),
        }

    def _gs_pos_can_pay(self, roles=None):
        """May this employee take payment and move cash at the register?"""
        self.ensure_one()
        choice = self.sudo().gs_pos_pay or "role"
        if choice != "role":
            return choice == "yes"
        roles = self._gs_pos_roles() if roles is None else roles
        if not roles:       # not managed by Golden Soft roles: Odoo's own rules apply
            return True
        return any(roles.mapped("pos_can_pay"))

    def _load_pos_data_read(self, records, config):
        read = super()._load_pos_data_read(records, config)
        emps = {e.id: e for e in self.env["hr.employee"].sudo().browse([r["id"] for r in read]).exists()}
        for rec in read:
            emp = emps.get(rec["id"])
            rec["_gs_can_pay"] = bool(emp and emp._gs_pos_can_pay())
        return read


class HrEmployeePublic(models.Model):
    """The register reads employees as a plain user: their register rights must be on the public profile."""
    _inherit = "hr.employee.public"

    gs_pos_role_id = fields.Many2one("gs.role", "دوره في الكاشير", readonly=True)
    gs_pos_discount_limit = fields.Boolean("سقف خصم خاص بالموظف", readonly=True)
    gs_pos_max_discount = fields.Float("سقف خصمه %", readonly=True)
    gs_pos_pay = fields.Selection(PAY, "القبض", readonly=True)
    gs_pos_floor_ids = fields.Many2many("restaurant.floor", "gs_employee_floor_rel", "employee_id", "floor_id",
                                        string="الصالات المسموحة", readonly=True)
