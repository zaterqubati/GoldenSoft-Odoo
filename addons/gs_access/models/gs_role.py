from collections import defaultdict

from odoo import Command, api, fields, models
from odoo.exceptions import UserError

from .gs_permission import CRUD_LETTER, SCOPES

CRUD_ORDER = "crud"


class GsRole(models.Model):
    """A role = one generated Odoo group carrying the role's access records.

    Templates (the 12 ready roles) are locked: copy one to customise it.
    """
    _name = "gs.role"
    _description = "GOLDEN ERP role"
    _inherit = ["gs.uuid.mixin"]
    _order = "sequence, id"

    name = fields.Char("الدور", required=True)
    code = fields.Char("الكود", required=True, copy=False)
    sequence = fields.Integer(default=100)
    active = fields.Boolean(default=True)
    description = fields.Text("الوصف")
    is_template = fields.Boolean("قالب جاهز", readonly=True, copy=False,
                                 help="الأدوار الجاهزة لا تُعدَّل مباشرة. انسخ الدور ثم عدّل النسخة.")
    copied_from_id = fields.Many2one("gs.role", "منسوخ من", readonly=True, copy=False, ondelete="set null")
    default_scope = fields.Selection(SCOPES, "نطاق البيانات الافتراضي", required=True, default="branch")
    implied_group_ids = fields.Many2many("res.groups", "gs_role_implied_group_rel", "role_id", "group_id",
                                         string="مجموعات Odoo المضمّنة",
                                         help="المجموعات القياسية التي تحتاجها الوحدات لهذا الدور.")
    permission_line_ids = fields.One2many("gs.role.permission", "role_id", "الصلاحيات", copy=True)
    group_id = fields.Many2one("res.groups", "مجموعة الدور", readonly=True, copy=False, ondelete="restrict")
    access_ids = fields.Many2many("ir.access", "gs_role_access_rel", "role_id", "access_id",
                                  string="سجلات الوصول المولّدة", readonly=True, copy=False)
    user_role_ids = fields.One2many("gs.user.role", "role_id", "الإسنادات")
    gs_menu_ids = fields.Many2many("ir.ui.menu", "gs_role_menu_rel", "role_id", "menu_id",
                                   string="القوائم التي يفتحها الدور", readonly=True, copy=False,
                                   help="قوائم مقيدة بمجموعات أضاف إليها الدور مجموعته لأنه يمنح عرض شاشاتها.")
    # restaurant register (enforced by gs_access_pos)
    pos_max_discount = fields.Float("أقصى خصم في الكاشير %", default=0.0)
    pos_can_change_price = fields.Boolean("تعديل السعر في الكاشير")
    pos_can_cancel_sent = fields.Boolean("إلغاء طلب أُرسل للمطبخ")
    pos_can_remove_sent = fields.Boolean("حذف صنف أُرسل للمطبخ")
    pos_can_pay = fields.Boolean("القبض في الكاشير",
                                 help="الدفع وإيداع وسحب النقد. من لا يملكها يأخذ الطلب ويرسله للمطبخ فقط، "
                                      "والكاشير يقبضه.")
    user_count = fields.Integer("المستخدمون", compute="_compute_user_count")

    _code_unique = models.Constraint("unique(code)", "كود الدور مكرر.")
    _gs_uuid_unique = models.Constraint("unique(gs_uuid)", "المعرّف الثابت مكرر.")

    @api.depends("user_role_ids.user_id", "user_role_ids.active")
    def _compute_user_count(self):
        for role in self:
            role.user_count = len(role.user_role_ids.filtered("active").user_id)

    # ------------------------------------------------------------------ protection
    def _check_template_locked(self):
        if self.env.su or self.env.context.get("install_mode"):
            return
        if any(role.is_template for role in self):
            raise UserError("الأدوار الجاهزة محمية ولا تُعدَّل. انسخ الدور ثم عدّل النسخة.")

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su and not self.env.context.get("install_mode"):
            for vals in vals_list:
                vals.pop("is_template", None)
        roles = super(GsRole, self.with_context(gs_skip_sync=True)).create(vals_list).with_env(self.env)
        roles._gs_sync_access()
        return roles

    def write(self, vals):
        self._check_template_locked()
        res = super().write(vals)
        if {"name", "implied_group_ids", "permission_line_ids", "active"} & set(vals):
            self._gs_sync_access()
        if {"active", "default_scope", "permission_line_ids"} & set(vals):
            self.with_context(active_test=False).user_role_ids.user_id._gs_sync_roles()
        return res

    def unlink(self):
        self._check_template_locked()
        if self.with_context(active_test=False).user_role_ids:
            raise UserError("لا يمكن حذف دور أُسند إلى مستخدمين، أرشفه بدلاً من ذلك ليبقى سجله.")
        groups = self.sudo().group_id
        self.sudo().access_ids.unlink()
        res = super().unlink()
        groups.unlink()
        return res

    def copy_data(self, default=None):
        vals_list = super().copy_data(default)
        for role, vals in zip(self, vals_list):
            vals.setdefault("name", f"{role.name} (نسخة)")
            vals.setdefault("code", f"{role.code}_copy_{role.search_count([]) + 1}")
            vals["copied_from_id"] = role.id
        return vals_list

    def action_copy_role(self):
        self.ensure_one()
        new = self.copy()
        return {"type": "ir.actions.act_window", "res_model": "gs.role", "res_id": new.id, "view_mode": "form"}

    # ------------------------------------------------------------------ access generation
    def _gs_sync_access(self):
        """Keep the role's group and its generated ir.access records in step with the matrix."""
        for role in self.sudo():
            group_vals = {
                "name": f"GOLDEN ERP: {role.name}",
                "implied_ids": [Command.set(role.implied_group_ids.ids)],
                "comment": role.description or False,
            }
            if role.group_id:
                role.group_id.write(group_vals)
            else:
                role.with_context(install_mode=True).group_id = self.env["res.groups"].sudo().create(group_vals)
            role.access_ids.unlink()
            letters = defaultdict(set)
            for line in role.permission_line_ids:
                op = line.permission_id.operation
                if op in CRUD_LETTER:
                    letters[line.permission_id.model_id].add(CRUD_LETTER[op])
            accesses = self.env["ir.access"].sudo().create([{
                "name": f"gs_role_{role.code}_{model.model}",
                "model_id": model.id,
                "group_id": role.group_id.id,
                "operation": "".join(c for c in CRUD_ORDER if c in ops),
            } for model, ops in letters.items()])
            role.with_context(install_mode=True).access_ids = [Command.set(accesses.ids)]
            role._gs_sync_menus(role._gs_menu_models())

    def _gs_menu_models(self):
        """The screens added from the menus that the role may view: their menus open for it. The
        screens of the original catalog keep the menus of the Odoo groups the role carries."""
        self.ensure_one()
        return {l.permission_id.model for l in self.permission_line_ids
                if l.permission_id.generated and l.permission_id.operation == "view"}

    def _gs_sync_menus(self, models_read):
        """The menus of the screens the role may view open for the role's group: a menu limited to
        some groups gets the role's group too (and its parents), and loses it when the view is taken
        away. Menus open to everybody are left as they are."""
        self.ensure_one()
        Menu = self.env["ir.ui.menu"].sudo().with_context(active_test=False)
        wanted = Menu
        if models_read:
            for menu in Menu.search([("action", "!=", False)]):
                action = menu.action
                if action and action._name == "ir.actions.act_window" and action.sudo().res_model in models_read:
                    node = menu
                    while node:
                        wanted |= node
                        node = node.parent_id
            wanted = wanted.filtered("group_ids")
        group = self.group_id
        for menu in (self.gs_menu_ids - wanted):
            if group in menu.group_ids:
                menu.group_ids = [Command.unlink(group.id)]
        for menu in wanted:
            if group not in menu.group_ids:
                menu.group_ids = [Command.link(group.id)]
        self.with_context(install_mode=True).gs_menu_ids = [Command.set(wanted.ids)]

    @api.model
    def _gs_resync_all_menus(self):
        """After an update (module data can reset a menu's groups): every role opens its menus again."""
        for role in self.sudo().with_context(active_test=False).search([]):
            if role.group_id:
                role._gs_sync_menus(role._gs_menu_models())
        return True

    # ------------------------------------------------------------------ matrix screen
    @api.model
    def gs_matrix_data(self, role_id=False):
        from .gs_permission import OPERATIONS, SCOPES
        roles = self.with_context(active_test=False).search([])
        role = self.browse(role_id).exists() if role_id else roles[:1]
        role.check_access("read")
        granted = {l.permission_id.id: l for l in role.permission_line_ids}
        units, index = [], {}
        for perm in self.env["gs.permission"].search([]):
            unit = index.get(perm.unit)
            if unit is None:
                unit = index[perm.unit] = {"unit": perm.unit, "rows": [], "_rows": {}}
                units.append(unit)
            row = unit["_rows"].get(perm.model)
            if row is None:
                row = unit["_rows"][perm.model] = {"model": perm.model, "screen": perm.name.split(":")[0].strip(),
                                                   "cells": {}, "scope": ""}
                unit["rows"].append(row)
            line = granted.get(perm.id)
            row["cells"][perm.operation] = {"id": perm.id, "on": bool(line), "sensitive": perm.is_sensitive}
            row["generated"] = perm.generated
            if line and line.scope:
                row["scope"] = line.scope
        for unit in units:
            unit.pop("_rows")
        return {
            "role": {"id": role.id, "name": role.name, "is_template": role.is_template, "active": role.active,
                     "default_scope": role.default_scope, "users": role.user_count, "description": role.description or ""},
            "roles": [{"id": r.id, "name": r.name, "is_template": r.is_template, "active": r.active} for r in roles],
            "ops": OPERATIONS, "scopes": SCOPES, "units": units,
            "editable": not role.is_template and self.env.user.has_group("gs_access.group_access_admin"),
        }

    @api.model
    def gs_matrix_refresh(self, role_id=False):
        """Add the screens of the menus that have no row yet (after installing a module, say)."""
        if not self.env.user.has_group("gs_access.group_access_admin"):
            raise UserError("تحديث قائمة الشاشات لمدير الصلاحيات فقط.")
        self.env["gs.permission"]._gs_generate_catalog()
        return self.gs_matrix_data(role_id)

    @api.model
    def gs_matrix_save(self, role_id, permission_ids, scopes):
        """permission_ids: every permission the role should hold; scopes: {model: scope or ''}."""
        role = self.browse(role_id).exists()
        role.check_access("write")
        role._check_template_locked()
        wanted = set(permission_ids)
        perms = self.env["gs.permission"].browse(list(wanted)).exists()
        lines = {l.permission_id.id: l for l in role.permission_line_ids}
        commands = [Command.delete(line.id) for pid, line in lines.items() if pid not in wanted]
        for perm in perms:
            scope = scopes.get(perm.model) or False
            if perm.id in lines:
                if lines[perm.id].scope != scope:
                    commands.append(Command.update(lines[perm.id].id, {"scope": scope}))
            else:
                commands.append(Command.create({"permission_id": perm.id, "scope": scope}))
        if commands:
            role.write({"permission_line_ids": commands})
        return self.gs_matrix_data(role.id)

    def _gs_has_permission(self, code):
        return bool(self.permission_line_ids.filtered(lambda l: l.permission_id.code == code))


class GsRolePermission(models.Model):
    _name = "gs.role.permission"
    _description = "GOLDEN ERP role permission"
    _order = "role_id, permission_id"

    role_id = fields.Many2one("gs.role", "الدور", required=True, ondelete="cascade", index=True)
    permission_id = fields.Many2one("gs.permission", "الصلاحية", required=True, ondelete="cascade")
    unit = fields.Char(related="permission_id.unit", string="الوحدة")
    operation = fields.Selection(related="permission_id.operation", string="العملية")
    scope = fields.Selection(SCOPES, "النطاق", help="فارغ = النطاق الافتراضي للدور.")

    _role_permission_unique = models.Constraint("unique(role_id, permission_id)", "الصلاحية مكررة في هذا الدور.")

    @api.model_create_multi
    def create(self, vals_list):
        lines = super().create(vals_list)
        if not self.env.context.get("gs_skip_sync"):
            lines.role_id._check_template_locked()
            lines.role_id._gs_sync_access()
        return lines

    def write(self, vals):
        self.role_id._check_template_locked()
        res = super().write(vals)
        self.role_id._gs_sync_access()
        self.role_id.with_context(active_test=False).user_role_ids.user_id._gs_sync_roles()
        return res

    def unlink(self):
        roles = self.role_id
        roles._check_template_locked()
        res = super().unlink()
        roles.exists()._gs_sync_access()
        return res
