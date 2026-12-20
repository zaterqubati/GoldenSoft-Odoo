from odoo import fields, models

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
    _description = "Golden Soft permission"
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

    _code_unique = models.Constraint("unique(code)", "كود الصلاحية مكرر.")
    _model_operation_unique = models.Constraint("unique(model_id, operation)", "هذه العملية معرّفة لهذه الشاشة من قبل.")
    _gs_uuid_unique = models.Constraint("unique(gs_uuid)", "المعرّف الثابت مكرر.")
