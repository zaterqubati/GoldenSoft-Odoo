from odoo import api, fields, models

OPERATIONS = [
    ("view", "عرض"), ("create", "إنشاء"), ("update", "تعديل"), ("delete", "حذف"),
    ("approve", "اعتماد"), ("cancel", "إلغاء"), ("print", "طباعة"), ("export", "تصدير"),
    ("close", "إغلاق"), ("reopen", "إعادة فتح"),
]
CRUD_LETTER = {"create": "c", "view": "r", "update": "u", "delete": "d"}
SCOPES = [
    ("own", "بياناته فقط"), ("department", "قسمه"), ("branch", "فرعه"),
    ("company", "جميع فروع الشركة"), ("all", "جميع الشركات"),
]


class GsPermission(models.Model):
    """One operation on one screen. Loaded from module data, read-only in the UI."""
    _name = "gs.permission"
    _description = "GOLDEN ERP permission"
    _inherit = ["gs.uuid.mixin"]
    _order = "unit, sequence, id"

    code = fields.Char("الكود", required=True, index=True)
    name = fields.Char("الصلاحية", required=True)
    unit = fields.Char("الوحدة", required=True)
    model_id = fields.Many2one("ir.model", "الشاشة (الجدول)", required=True, ondelete="cascade", index=True)
    model = fields.Char(related="model_id.model", store=True, string="اسم الجدول")
    operation = fields.Selection(OPERATIONS, "العملية", required=True)
    is_sensitive = fields.Boolean("عملية حساسة")
    sequence = fields.Integer(default=10)
    description = fields.Text("الوصف")
    generated = fields.Boolean("من شاشات النظام", readonly=True,
                               help="أُضيفت آلياً لشاشة من قوائم النظام. تُطبَّق على المستخدم حين يذكر أحد أدواره "
                                    "هذه الشاشة، وقبل ذلك تحكم فيها مجموعات Odoo كما كانت.")

    _code_unique = models.Constraint("unique(code)", "كود الصلاحية مكرر.")
    _model_operation_unique = models.Constraint("unique(model_id, operation)", "هذه العملية معرّفة لهذه الشاشة من قبل.")
    _gs_uuid_unique = models.Constraint("unique(gs_uuid)", "المعرّف الثابت مكرر.")


# screens that are Odoo's plumbing, not work screens: no permission rows for them
SKIP_PREFIXES = ("ir.", "base.", "base_", "res.config", "bus.", "web_", "web.", "iap.", "digest.", "sms.",
                 "fetchmail.", "auth_", "mail.", "discuss.", "rtc.", "html_editor", "spreadsheet", "onboarding.",
                 "change.password", "reset.view", "gs.dev.")
GENERATED_OPS = ("view", "create", "update", "delete", "print", "export")


class GsPermissionCatalog(models.Model):
    _inherit = "gs.permission"

    @api.model_create_multi
    def create(self, vals_list):
        """A module that brings its own row for a screen (gs_purchase, say) takes over the row that
        was added from the menus: same permission, the roles that hold it keep it."""
        slots, todo = [], []
        for vals in vals_list:
            same = vals.get("code") and not vals.get("generated") and self.sudo().search(
                [("code", "=", vals["code"]), ("generated", "=", True)], limit=1)
            if same:
                same.sudo().write({**vals, "generated": False})
                slots.append(same.id)
            else:
                slots.append(None)
                todo.append(vals)
        created = iter(super().create(todo).ids if todo else [])
        # the same order as vals_list: the data loader pairs them with the records' xml ids
        return self.browse([rid if rid else next(created) for rid in slots])

    @api.model
    def _gs_generate_catalog(self):
        """A row in the permission matrix for every work screen of the menus: view, create, update,
        delete, print, export. Screens already in the catalog keep their rows. Safe to run again."""
        lang = "ar_001" if self.env["res.lang"].sudo().search_count([("code", "=", "ar_001")]) else None
        env = self.sudo().with_context(active_test=False, **({"lang": lang} if lang else {})).env
        labels = dict(OPERATIONS)
        existing = set(env["gs.permission"].search([("generated", "=", False)]).mapped("model"))
        generated = {p.code: p for p in env["gs.permission"].search([("generated", "=", True)])}
        done = {}
        for menu in env["ir.ui.menu"].search([], order="sequence, id"):
            action = menu.action
            if not action or action._name != "ir.actions.act_window":
                continue
            model = action.sudo().res_model
            if not model or model in existing or model in done or model not in env or model.startswith(SKIP_PREFIXES):
                continue
            M = env[model]
            if M._transient or M._abstract:
                continue
            root = menu
            while root.parent_id:
                root = root.parent_id
            # «الإجازات / حسب الموظف» rather than «حسب الموظف»: report menus repeat the same words
            parent = menu.parent_id
            screen = menu.name if not parent or parent == root else f"{parent.name} / {menu.name}"
            done[model] = (screen, root.name)
        IrModel = env["ir.model"]
        vals = []
        for model, (screen, unit) in done.items():
            model_rec = IrModel._get(model)
            if not model_rec:
                continue
            for seq, op in enumerate(GENERATED_OPS, start=1):
                code = f"{model}.{op}"
                name = f"{screen}: {labels[op]}"
                if code in generated:
                    # already there: the names follow the menus (Arabic once the language is installed)
                    perm = generated[code]
                    if perm.name != name or perm.unit != unit:
                        perm.write({"name": name, "unit": unit})
                    continue
                vals.append({"code": f"{model}.{op}", "name": f"{screen}: {labels[op]}", "unit": unit,
                             "model_id": model_rec.id, "operation": op, "sequence": 100 + seq * 10,
                             "generated": True, "is_sensitive": op in ("delete", "export")})
        if vals:
            env["gs.permission"].create(vals)
        return len(done)
