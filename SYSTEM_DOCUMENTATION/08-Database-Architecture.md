# بنية قاعدة البيانات — Database Architecture

## الطبقات

- **قاعدة البيانات:** PostgreSQL. كل نموذج Odoo جدول.
- **Odoo 20 (Python):** النماذج والتحققات والعمليات، والواجهة الخلفية (Owl/JavaScript)، والكاشير (تطبيق ويب يعمل في المتصفح ويحفظ الطلبات على الخادم بـ `pos.order.sync_from_ui`).
- **وحداتنا `gs_*`:** ترث نماذج Odoo (`_inherit`) فتضيف حقولاً وتحققات، أو تنشئ نماذج جديدة (`gs.*`). لا تعدّل ملفات Odoo الأساسية.

## العمليات التي تنشئ قيوداً أو حركات مخزنية

| العملية | النموذج والدالة | الأثر |
|---|---|---|
| حفظ طلب مدفوع من الكاشير | `pos.order.sync_from_ui` ← `_process_order` | الطلب ومدفوعاته، ومستند صرف المخزون (حسب إعداد تحديث المخزون) |
| إغلاق الوردية | `pos.session.close_session_from_ui` ← `_validate_session` | قيد المبيعات (`sale_move_ids`)، وقيد المرتجعات (`refund_move_ids`)، وكشف الصندوق |
| تطبيق الجرد | `stock.quant.action_apply_inventory` | حركة تسوية |
| استلام الشراء | `stock.picking.button_validate` | حركات استلام وتحديث التكلفة |
| ترحيل فاتورة أو قيد | `account.move.action_post` | قيد مرحّل |
| صرف سلفة | `gs.salary.advance.action_pay` | قيد السلفة |
| ترحيل الرواتب وصرفها | `gs.payslip.run.action_post`، `action_pay` | قيد الرواتب، وقيد الصرف |
| ترحيل المخالصة وصرفها | `gs.hr.settlement.action_post`، `action_pay` | قيد المستحقات، وقيد الصرف |

## الواجهات البرمجية (API)

| العنوان | الوحدة | الحماية |
|---|---|---|
| `/gs/api/v1/menu`، `/gs/api/v1/orders` وما بعده | `gs_pos_delivery_api` | مفتاح Bearer، تُحفظ بصمته SHA-256 فقط |
| `/gs/waiter/pair`، `/gs/waiter/check`، `/gs/waiter/start` | `gs_waiter` | رمز ربط 30 دقيقة، ثم مفتاح الجهاز |
| `/web/database/manager`، `/web/database/selector` | `gs_access` | «غير موجود» حين يكون مدير القواعد موقوفاً |
| واجهات Odoo المعتادة (`/web/dataset/call_kw`، JSON-RPC) | Odoo | جلسة المستخدم وصلاحياته، ومفتاح الترخيص (`gs_license`) |


## النماذج والجداول

كل نموذج (Model) في Odoo يقابله جدول في PostgreSQL بالاسم نفسه مع استبدال النقطة بشرطة سفلية. المفتاح الأساسي لكل جدول هو `id`، وكل حقل «اختيار سجل واحد» (many2one) مفتاح خارجي إلى جدول النموذج المرتبط. الجداول التابعة (one2many) لا عمود لها في الجدول الأب، بل عمود في الجدول التابع. والاختيار المتعدد (many2many) جدول وسيط.


### نماذج الوحدات المخصصة (45)


#### GOLDEN ERP accounting report — `gs.account.report`

- **الجدول:** `gs_account_report` (مؤقت، يُمسح آلياً) — **الوحدات:** gs_accounting
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| الحسابات | `account_kind` | selection | نعم |  |  |
| الشركة | `company_id` | many2one | نعم | نعم | → `res.company` (cascade) |
| تحويل كل العملات إلى العملة الأساسية | `convert_all` | boolean | نعم |  |  |
| العملة | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `company_id.currency_id` |
| من تاريخ | `date_from` | date | نعم | نعم |  |
| إلى تاريخ | `date_to` | date | نعم | نعم |  |
| Display Currency | `display_currency_id` | many2one | لا |  | → `res.currency` (set null) محسوب `_compute_display_currency` |
| إخفاء الحسابات الصفرية | `hide_zero` | boolean | نعم |  |  |
| الأسطر | `line_ids` | one2many | نعم |  | → `gs.account.report.line` |
| العميل / المورد | `partner_id` | many2one | نعم |  | → `res.partner` (set null) |
| القيود المرحّلة فقط | `posted_only` | boolean | نعم |  |  |
| التقرير | `report_type` | selection | نعم | نعم |  |
| عملة الكشف | `statement_currency_id` | many2one | نعم |  | → `res.currency` (set null) |
| العنوان | `title` | char | لا |  | محسوب `_compute_title` |

**المفاتيح الخارجية:** `company_id` → `res.company`، `partner_id` → `res.partner`، `statement_currency_id` → `res.currency`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### GOLDEN ERP accounting report line — `gs.account.report.line`

- **الجدول:** `gs_account_report_line` (مؤقت، يُمسح آلياً) — **الوحدات:** gs_accounting
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| الحساب | `account_id` | many2one | نعم |  | → `account.account` (set null) |
| المبلغ | `amount` | monetary | نعم |  |  |
| المبلغ بالعملة | `amount_currency` | monetary | نعم |  |  |
| الرصيد الختامي | `closing` | monetary | نعم |  |  |
| الرمز | `code` | char | نعم |  |  |
| دائن | `credit` | monetary | نعم |  |  |
| Display Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `report_id.display_currency_id` |
| التاريخ | `date` | date | نعم |  |  |
| مدين | `debit` | monetary | نعم |  |  |
| العملة | `line_currency_id` | many2one | نعم |  | → `res.currency` (set null) |
| Line Type | `line_type` | selection | نعم |  |  |
| الحركة | `move_line_id` | many2one | نعم |  | → `account.move.line` (set null) |
| البيان | `name` | char | نعم |  |  |
| الرصيد الافتتاحي | `opening` | monetary | نعم |  |  |
| Report | `report_id` | many2one | نعم | نعم | → `gs.account.report` (cascade) |
| Sequence | `sequence` | integer | نعم |  |  |

**المفاتيح الخارجية:** `report_id` → `gs.account.report`، `account_id` → `account.account`، `move_line_id` → `account.move.line`، `line_currency_id` → `res.currency`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### Approval — `gs.approval`

- **الجدول:** `gs_approval` — **الوحدات:** gs_access
- **يرث من:** gs.uuid.mixin, base
- **الترتيب الافتراضي:** `approved_at desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| المبلغ بعملة الشركة | `amount` | float | نعم |  |  |
| وقت الاعتماد | `approved_at` | datetime | نعم |  |  |
| اعتمده | `approved_by_id` | many2one | نعم |  | → `res.users` (set null) |
| الشركة | `company_id` | many2one | نعم |  | → `res.company` (set null) |
| المستند | `document` | selection | نعم |  |  |
| المعرّف الثابت | `gs_uuid` | char | نعم |  |  |
| المستند | `record_name` | char | نعم |  |  |
| أعدّه | `requested_by_id` | many2one | نعم |  | → `res.users` (set null) |
| السجل | `res_id` | integer | نعم | نعم |  |
| الجدول | `res_model` | char | نعم | نعم |  |
| الاعتماد رقم | `step` | integer | نعم |  |  |

**المفاتيح الخارجية:** `company_id` → `res.company`، `requested_by_id` → `res.users`، `approved_by_id` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** gs.approval.user `[('approved_by_id', '=', user.id)]`

#### Shows who approved a document — `gs.approval.mixin`

- **الجدول:** `gs_approval_mixin` — **الوحدات:** gs_access
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| الاعتمادات | `gs_approval_ids` | many2many | لا |  | → `gs.approval` محسوب `_compute_gs_approvals` |
| وقت الاعتماد | `gs_approved_at` | datetime | لا |  | محسوب `_compute_gs_approvals` |
| اعتمده | `gs_approved_by_id` | many2one | لا |  | → `res.users` (set null) محسوب `_compute_gs_approvals` |

#### GOLDEN ERP audit log — `gs.audit.log`

- **الجدول:** `gs_audit_log` — **الوحدات:** gs_access
- **يرث من:** gs.uuid.mixin, base
- **الترتيب الافتراضي:** `id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| العملية | `action` | selection | نعم |  |  |
| الشركة / الفرع | `company_id` | many2one | نعم |  | → `res.company` (restrict) |
| التفاصيل | `detail` | char | نعم |  |  |
| المعرّف الثابت | `gs_uuid` | char | نعم |  |  |
| البصمة | `hash` | char | نعم |  |  |
| عنوان IP | `ip` | char | نعم |  |  |
| حساسة | `is_sensitive` | boolean | نعم |  |  |
| اسم الدخول | `login` | char | نعم |  |  |
| الجدول | `model` | char | نعم |  |  |
| الوحدة | `module` | char | نعم |  |  |
| القيم الجديدة | `new_values` | text | نعم |  |  |
| الوقت | `occurred_at` | datetime | نعم |  |  |
| القيم السابقة | `old_values` | text | نعم |  |  |
| Prev Hash | `prev_hash` | char | نعم |  |  |
| السجل | `record_name` | char | نعم |  |  |
| رقم السجل | `res_id` | integer | نعم |  |  |
| الشاشة | `screen` | char | نعم |  |  |
| بصمة الجلسة | `session_hash` | char | نعم |  |  |
| المصدر | `source` | selection | نعم |  |  |
| الجهاز | `user_agent` | char | نعم |  |  |
| المستخدم | `user_id` | many2one | نعم |  | → `res.users` (restrict) |

**المفاتيح الخارجية:** `user_id` → `res.users`، `company_id` → `res.company`

#### Audit rule — `gs.audit.rule`

- **الجدول:** `gs_audit_rule` — **الوحدات:** gs_access
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Active | `active` | boolean | نعم |  |  |
| الحقول المتتبعة | `field_names` | char | نعم |  |  |
| حساس | `is_sensitive` | boolean | نعم |  |  |
| الإنشاء | `log_create` | boolean | نعم |  |  |
| الحذف | `log_unlink` | boolean | نعم |  |  |
| التعديل | `log_write` | boolean | نعم |  |  |
| Model | `model` | char | نعم |  | محسوب `_compute_related` منقول `model_id.model` |
| الجدول | `model_id` | many2one | نعم | نعم | → `ir.model` (cascade) |

**المفاتيح الخارجية:** `model_id` → `ir.model`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `gs_audit_rule_model_unique` unique(model_id)

#### Delivery app connection — `gs.delivery.settings`

- **الجدول:** `gs_delivery_settings` (مؤقت، يُمسح آلياً) — **الوحدات:** gs_pos_delivery_api
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| عنوان الربط | `base_url` | char | لا |  | محسوب `_compute_has_token` |
| الكاشير الذي يستقبل الطلبات | `config_id` | many2one | نعم |  | → `pos.config` (set null) |
| يوجد مفتاح | `has_token` | boolean | لا |  | محسوب `_compute_has_token` |
| مفتاح الربط الجديد | `token` | char | نعم |  |  |

**المفاتيح الخارجية:** `config_id` → `pos.config`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### إضافة حقل جديد إلى شاشة — `gs.dev.field.wizard`

- **الجدول:** `gs_dev_field_wizard` (مؤقت، يُمسح آلياً) — **الوحدات:** gs_devpanel
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| يوضع بعد | `after_line_id` | many2one | نعم |  | → `gs.dev.screen.line` (set null) |
| شرح يظهر للمستخدم | `help_text` | char | نعم |  |  |
| اسم الحقل | `label` | char | نعم | نعم |  |
| الاختيارات | `options` | text | نعم |  |  |
| يرتبط بـ | `relation_id` | many2one | نعم |  | → `ir.model` (set null) |
| Screen | `screen_id` | many2one | نعم | نعم | → `gs.dev.screen` (cascade) |
| نوع الحقل | `ttype` | selection | نعم | نعم |  |

**المفاتيح الخارجية:** `screen_id` → `gs.dev.screen`، `relation_id` → `ir.model`، `after_line_id` → `gs.dev.screen.line`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### لوحة المطور — `gs.dev.panel`

- **الجدول:** `gs_dev_panel` (مؤقت، يُمسح آلياً) — **الوحدات:** gs_devpanel
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| تصاميم فواتير الكاشير | `design_count` | integer | لا |  | محسوب `_compute_counts` |
| الحقول المضافة | `field_count` | integer | لا |  | محسوب `_compute_counts` |
| الشاشات المعدّلة | `screen_count` | integer | لا |  | محسوب `_compute_counts` |

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### تخصيص شاشة — `gs.dev.screen`

- **الجدول:** `gs_dev_screen` — **الوحدات:** gs_devpanel
- **يرث من:** base
- **الترتيب الافتراضي:** `model_id, view_type`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| الشاشة الأصلية | `base_view_id` | many2one | نعم |  | → `ir.ui.view` (set null) محسوب `_compute_base_view` |
| التعديل المطبّق | `custom_view_id` | many2one | نعم |  | → `ir.ui.view` (set null) |
| الحقول | `line_ids` | one2many | نعم |  | → `gs.dev.screen.line` |
| Model | `model` | char | نعم |  | محسوب `_compute_related` منقول `model_id.model` |
| البيانات (النموذج) | `model_id` | many2one | نعم | نعم | → `ir.model` (cascade) |
| الاسم | `name` | char | نعم |  | محسوب `_compute_name` |
| ملاحظات | `note` | text | نعم |  |  |
| الحالة | `state` | selection | نعم |  |  |
| نوع الشاشة | `view_type` | selection | نعم | نعم |  |

**المفاتيح الخارجية:** `model_id` → `ir.model`، `base_view_id` → `ir.ui.view`، `custom_view_id` → `ir.ui.view`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `gs_dev_screen_one_per_view` UNIQUE(base_view_id)

#### حقل في شاشة مخصصة — `gs.dev.screen.line`

- **الجدول:** `gs_dev_screen_line` — **الوحدات:** gs_devpanel
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| حقل جديد | `added` | boolean | نعم |  |  |
| بعد الحقل | `anchor_field` | char | نعم |  |  |
| الاسم التقني | `field_name` | char | نعم | نعم |  |
| إخفاء | `hidden` | boolean | نعم |  |  |
| الاسم الجديد | `label` | char | نعم |  |  |
| الاسم الحالي | `original_label` | char | نعم |  |  |
| للقراءة فقط | `readonly` | boolean | نعم |  |  |
| إلزامي | `required` | boolean | نعم |  |  |
| Screen | `screen_id` | many2one | نعم | نعم | → `gs.dev.screen` (cascade) |
| Sequence | `sequence` | integer | نعم |  |  |

**المفاتيح الخارجية:** `screen_id` → `gs.dev.screen`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### Effective permission — `gs.effective.permission`

- **الجدول:** `gs_effective_permission` — **الوحدات:** gs_access
- **يرث من:** base
- **الترتيب الافتراضي:** `user_id, unit, permission_id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| العملية | `operation` | selection | نعم |  |  |
| الصلاحية | `permission_id` | many2one | نعم |  | → `gs.permission` (set null) |
| من الدور | `role_id` | many2one | نعم |  | → `gs.role` (set null) |
| النطاق | `scope` | selection | نعم |  |  |
| الوحدة | `unit` | char | نعم |  |  |
| المستخدم | `user_id` | many2one | نعم |  | → `res.users` (set null) |
| حتى | `valid_until` | date | نعم |  |  |

**المفاتيح الخارجية:** `user_id` → `res.users`، `role_id` → `gs.role`، `permission_id` → `gs.permission`

#### تقييم أداء موظف — `gs.hr.appraisal`

- **الجدول:** `gs_hr_appraisal` — **الوحدات:** gs_hr
- **يرث من:** mail.thread, base
- **الترتيب الافتراضي:** `date desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Company | `company_id` | many2one | نعم |  | → `res.company` محسوب `_compute_related` منقول `employee_id.company_id` |
| تاريخ التقييم | `date` | date | نعم | نعم |  |
| القسم | `department_id` | many2one | نعم |  | → `hr.department` محسوب `_compute_related` منقول `employee_id.department_id` |
| الموظف | `employee_id` | many2one | نعم | نعم | → `hr.employee` (restrict) |
| المقيّم | `evaluator_id` | many2one | نعم | نعم | → `res.users` (restrict) |
| التقدير | `grade` | char | نعم |  | محسوب `_compute_total` |
| Has Message | `has_message` | boolean | لا |  | محسوب `_compute_has_message` |
| ما يحتاج إلى تحسين | `improvements` | text | نعم |  |  |
| البنود | `line_ids` | one2many | نعم |  | → `gs.hr.appraisal.line` |
| Attachment Count | `message_attachment_count` | integer | لا |  | محسوب `_compute_message_attachment_count` |
| Followers | `message_follower_ids` | one2many | نعم |  | → `mail.followers` |
| Message Delivery error | `message_has_error` | boolean | لا |  | محسوب `_compute_message_has_error` |
| Number of errors | `message_has_error_counter` | integer | لا |  | محسوب `_compute_message_has_error` |
| SMS Delivery error | `message_has_sms_error` | boolean | لا |  | محسوب `_compute_message_has_sms_error` |
| Messages | `message_ids` | one2many | نعم |  | → `mail.message` |
| Is Follower | `message_is_follower` | boolean | لا |  | محسوب `_compute_message_is_follower` |
| Action Needed | `message_needaction` | boolean | لا |  | محسوب `_compute_message_needaction` |
| Number of Actions | `message_needaction_counter` | integer | لا |  | محسوب `_compute_message_needaction` |
| Followers (Partners) | `message_partner_ids` | many2many | لا |  | → `res.partner` محسوب `_compute_message_partner_ids` |
| الرقم | `name` | char | نعم |  |  |
| الفترة من | `period_from` | date | نعم | نعم |  |
| إلى | `period_to` | date | نعم | نعم |  |
| التوصية | `recommendation` | selection | نعم |  |  |
| الحالة | `state` | selection | نعم | نعم |  |
| نقاط القوة | `strengths` | text | نعم |  |  |
| النتيجة % | `total` | float | نعم |  | محسوب `_compute_total` |

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `company_id` → `res.company`، `department_id` → `hr.department`، `evaluator_id` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_period`

#### بند تقييم الأداء — `gs.hr.appraisal.criterion`

- **الجدول:** `gs_hr_appraisal_criterion` — **الوحدات:** gs_hr
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Active | `active` | boolean | نعم |  |  |
| البند | `name` | char | نعم | نعم |  |
| Sequence | `sequence` | integer | نعم |  |  |
| الوزن % | `weight` | float | نعم |  |  |

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### بند في تقييم — `gs.hr.appraisal.line`

- **الجدول:** `gs_hr_appraisal_line` — **الوحدات:** gs_hr
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Appraisal | `appraisal_id` | many2one | نعم | نعم | → `gs.hr.appraisal` (cascade) |
| البند | `criterion_id` | many2one | نعم | نعم | → `gs.hr.appraisal.criterion` (restrict) |
| ملاحظة | `note` | char | نعم |  |  |
| الدرجة من 100 | `score` | float | نعم |  |  |
| Sequence | `sequence` | integer | نعم |  | محسوب `_compute_related` منقول `criterion_id.sequence` |
| الوزن % | `weight` | float | نعم |  |  |

**المفاتيح الخارجية:** `appraisal_id` → `gs.hr.appraisal`، `criterion_id` → `gs.hr.appraisal.criterion`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_score`

#### عهدة موظف — `gs.hr.custody`

- **الجدول:** `gs_hr_custody` — **الوحدات:** gs_hr
- **يرث من:** mail.thread, base
- **الترتيب الافتراضي:** `date_delivered desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Company | `company_id` | many2one | نعم |  | → `res.company` محسوب `_compute_related` منقول `employee_id.company_id` |
| Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `company_id.currency_id` |
| تاريخ التسليم | `date_delivered` | date | نعم | نعم |  |
| تاريخ الاستلام | `date_returned` | date | نعم |  |  |
| الموظف | `employee_id` | many2one | نعم | نعم | → `hr.employee` (restrict) |
| Has Message | `has_message` | boolean | لا |  | محسوب `_compute_has_message` |
| Attachment Count | `message_attachment_count` | integer | لا |  | محسوب `_compute_message_attachment_count` |
| Followers | `message_follower_ids` | one2many | نعم |  | → `mail.followers` |
| Message Delivery error | `message_has_error` | boolean | لا |  | محسوب `_compute_message_has_error` |
| Number of errors | `message_has_error_counter` | integer | لا |  | محسوب `_compute_message_has_error` |
| SMS Delivery error | `message_has_sms_error` | boolean | لا |  | محسوب `_compute_message_has_sms_error` |
| Messages | `message_ids` | one2many | نعم |  | → `mail.message` |
| Is Follower | `message_is_follower` | boolean | لا |  | محسوب `_compute_message_is_follower` |
| Action Needed | `message_needaction` | boolean | لا |  | محسوب `_compute_message_needaction` |
| Number of Actions | `message_needaction_counter` | integer | لا |  | محسوب `_compute_message_needaction` |
| Followers (Partners) | `message_partner_ids` | many2many | لا |  | → `res.partner` محسوب `_compute_message_partner_ids` |
| العهدة | `name` | char | نعم | نعم |  |
| ملاحظات | `note` | text | نعم |  |  |
| الصنف | `product_id` | many2one | نعم |  | → `product.product` (set null) |
| الكمية | `quantity` | float | نعم |  |  |
| الرقم التسلسلي | `serial` | char | نعم |  |  |
| الحالة | `state` | selection | نعم | نعم |  |
| القيمة | `value` | monetary | نعم |  |  |
| الجزاء | `violation_id` | many2one | نعم |  | → `gs.hr.violation` (set null) |

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `company_id` → `res.company`، `product_id` → `product.product`، `violation_id` → `gs.hr.violation`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### وثيقة موظف — `gs.hr.document`

- **الجدول:** `gs_hr_document` — **الوحدات:** gs_hr
- **يرث من:** base
- **الترتيب الافتراضي:** `date_expiry, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| الحالة | `alert` | selection | لا |  | محسوب `_compute_alert` |
| Company | `company_id` | many2one | نعم |  | → `res.company` محسوب `_compute_related` منقول `employee_id.company_id` |
| تاريخ الانتهاء | `date_expiry` | date | نعم |  |  |
| تاريخ الإصدار | `date_issue` | date | نعم |  |  |
| الأيام المتبقية | `days_left` | integer | لا |  | محسوب `_compute_alert` |
| نوع الوثيقة | `doc_type` | selection | نعم | نعم |  |
| الموظف | `employee_id` | many2one | نعم | نعم | → `hr.employee` (cascade) |
| صورة الوثيقة | `file` | binary | نعم |  |  |
| File Name | `file_name` | char | نعم |  |  |
| جهة الإصدار | `issuer` | char | نعم |  |  |
| الرقم | `number` | char | نعم |  |  |
| Reminded | `reminded` | boolean | نعم |  |  |

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### إذن مغادرة أو تأخير — `gs.hr.permission`

- **الجدول:** `gs_hr_permission` — **الوحدات:** gs_hr
- **يرث من:** mail.thread, base
- **الترتيب الافتراضي:** `date desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| اعتمده | `approved_by` | many2one | نعم |  | → `res.users` (set null) |
| Company | `company_id` | many2one | نعم |  | → `res.company` محسوب `_compute_related` منقول `employee_id.company_id` |
| التاريخ | `date` | date | نعم | نعم |  |
| القسم | `department_id` | many2one | نعم |  | → `hr.department` محسوب `_compute_related` منقول `employee_id.department_id` |
| الموظف | `employee_id` | many2one | نعم | نعم | → `hr.employee` (restrict) |
| Has Message | `has_message` | boolean | لا |  | محسوب `_compute_has_message` |
| من الساعة | `hour_from` | float | نعم | نعم |  |
| إلى الساعة | `hour_to` | float | نعم | نعم |  |
| عدد الساعات | `hours` | float | نعم |  | محسوب `_compute_hours` |
| نوع الإذن | `kind` | selection | نعم | نعم |  |
| Attachment Count | `message_attachment_count` | integer | لا |  | محسوب `_compute_message_attachment_count` |
| Followers | `message_follower_ids` | one2many | نعم |  | → `mail.followers` |
| Message Delivery error | `message_has_error` | boolean | لا |  | محسوب `_compute_message_has_error` |
| Number of errors | `message_has_error_counter` | integer | لا |  | محسوب `_compute_message_has_error` |
| SMS Delivery error | `message_has_sms_error` | boolean | لا |  | محسوب `_compute_message_has_sms_error` |
| Messages | `message_ids` | one2many | نعم |  | → `mail.message` |
| Is Follower | `message_is_follower` | boolean | لا |  | محسوب `_compute_message_is_follower` |
| Action Needed | `message_needaction` | boolean | لا |  | محسوب `_compute_message_needaction` |
| Number of Actions | `message_needaction_counter` | integer | لا |  | محسوب `_compute_message_needaction` |
| Followers (Partners) | `message_partner_ids` | many2many | لا |  | → `res.partner` محسوب `_compute_message_partner_ids` |
| الرقم | `name` | char | نعم |  |  |
| السبب | `reason` | text | نعم |  |  |
| الحالة | `state` | selection | نعم | نعم |  |

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `company_id` → `res.company`، `department_id` → `hr.department`، `approved_by` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_hours`

#### مؤهل أو خبرة — `gs.hr.qualification`

- **الجدول:** `gs_hr_qualification` — **الوحدات:** gs_hr
- **يرث من:** base
- **الترتيب الافتراضي:** `date_from desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| من | `date_from` | date | نعم |  |  |
| إلى | `date_to` | date | نعم |  |  |
| الموظف | `employee_id` | many2one | نعم | نعم | → `hr.employee` (cascade) |
| التقدير | `grade` | char | نعم |  |  |
| الجهة | `institution` | char | نعم |  |  |
| النوع | `kind` | selection | نعم | نعم |  |
| المؤهل / المسمى | `name` | char | نعم | نعم |  |
| التخصص | `specialty` | char | نعم |  |  |

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### نهاية الخدمة والمخالصة — `gs.hr.settlement`

- **الجدول:** `gs_hr_settlement` — **الوحدات:** gs_hr
- **يرث من:** mail.thread, base
- **الترتيب الافتراضي:** `last_day desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| السلف المتبقية | `advance_due` | monetary | نعم |  | محسوب `_compute_deductions` |
| اعتمدها | `approved_by` | many2one | نعم |  | → `res.users` (set null) |
| Company | `company_id` | many2one | نعم |  | → `res.company` محسوب `_compute_related` منقول `employee_id.company_id` |
| تعويض الفصل التعسفي | `compensation` | monetary | نعم |  |  |
| Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `company_id.currency_id` |
| قيمة العهد غير المسلّمة | `custody_due` | monetary | نعم |  | محسوب `_compute_deductions` |
| أجر اليوم | `daily_wage` | monetary | نعم |  | محسوب `_compute_wage` |
| القسم | `department_id` | many2one | نعم |  | → `hr.department` محسوب `_compute_related` منقول `employee_id.department_id` |
| الموظف | `employee_id` | many2one | نعم | نعم | → `hr.employee` (restrict) |
| تمنح المنشأة المكافأة مع التأمينات | `grant_gratuity` | boolean | نعم |  |  |
| مكافأة نهاية الخدمة | `gratuity` | monetary | نعم |  | محسوب `_compute_amounts` |
| أجر أشهر عن كل سنة | `gratuity_rate` | float | نعم |  |  |
| Has Message | `has_message` | boolean | لا |  | محسوب `_compute_has_message` |
| تاريخ التعيين | `hire_date` | date | نعم |  | محسوب `_compute_hire_date` |
| مشترك في التأمينات | `insured` | boolean | نعم |  | محسوب `_compute_insured` |
| الوظيفة | `job_title` | char | لا |  | محسوب `_compute_related` منقول `employee_id.job_title` |
| آخر يوم عمل | `last_day` | date | نعم | نعم |  |
| رصيد الإجازة السنوية (يوم) | `leave_days` | float | نعم |  | محسوب `_compute_leave_days` |
| بدل الإجازة غير المستخدمة | `leave_pay` | monetary | نعم |  | محسوب `_compute_amounts` |
| Attachment Count | `message_attachment_count` | integer | لا |  | محسوب `_compute_message_attachment_count` |
| Followers | `message_follower_ids` | one2many | نعم |  | → `mail.followers` |
| Message Delivery error | `message_has_error` | boolean | لا |  | محسوب `_compute_message_has_error` |
| Number of errors | `message_has_error_counter` | integer | لا |  | محسوب `_compute_message_has_error` |
| SMS Delivery error | `message_has_sms_error` | boolean | لا |  | محسوب `_compute_message_has_sms_error` |
| Messages | `message_ids` | one2many | نعم |  | → `mail.message` |
| Is Follower | `message_is_follower` | boolean | لا |  | محسوب `_compute_message_is_follower` |
| Action Needed | `message_needaction` | boolean | لا |  | محسوب `_compute_message_needaction` |
| Number of Actions | `message_needaction_counter` | integer | لا |  | محسوب `_compute_message_needaction` |
| Followers (Partners) | `message_partner_ids` | many2many | لا |  | → `res.partner` محسوب `_compute_message_partner_ids` |
| الأجر الشهري | `monthly_wage` | monetary | نعم |  | محسوب `_compute_wage` |
| قيد الاستحقاق | `move_id` | many2one | نعم |  | → `account.move` (set null) |
| الرقم | `name` | char | نعم |  |  |
| الصافي المستحق | `net` | monetary | نعم |  | محسوب `_compute_totals` |
| الصافي كتابةً | `net_words` | char | لا |  | محسوب `_compute_totals` |
| ملاحظات | `note` | text | نعم |  |  |
| مدة الإنذار (يوم) | `notice_days` | integer | نعم |  |  |
| خصم مدة الإنذار | `notice_deduction` | monetary | نعم |  | محسوب `_compute_amounts` |
| أُعطي الإنذار في وقته | `notice_given` | boolean | نعم |  |  |
| بدل الإنذار | `notice_pay` | monetary | نعم |  | محسوب `_compute_amounts` |
| خصومات أخرى | `other_deduction` | monetary | نعم |  |  |
| مستحقات أخرى | `other_due` | monetary | نعم |  |  |
| الصرف من | `payment_journal_id` | many2one | نعم |  | → `account.journal` (set null) |
| قيد الصرف | `payment_move_id` | many2one | نعم |  | → `account.move` (set null) |
| جزاءات معتمدة لم تُخصم | `penalty_due` | monetary | نعم |  | محسوب `_compute_deductions` |
| سبب انتهاء الخدمة | `reason` | selection | نعم | نعم |  |
| أيام عمل لم يُصرف أجرها | `salary_days` | float | نعم |  | محسوب `_compute_salary_days` |
| أجر الأيام الأخيرة | `salary_pay` | monetary | نعم |  | محسوب `_compute_amounts` |
| مدة الخدمة (يوم) | `service_days` | integer | نعم |  | محسوب `_compute_service` |
| مدة الخدمة | `service_text` | char | نعم |  | محسوب `_compute_service` |
| مدة الخدمة (سنة) | `service_years` | float | نعم |  | محسوب `_compute_service` |
| الحالة | `state` | selection | نعم | نعم |  |
| إجمالي الخصومات | `total_deduction` | monetary | نعم |  | محسوب `_compute_totals` |
| إجمالي المستحقات | `total_due` | monetary | نعم |  | محسوب `_compute_totals` |
| الأجر المعتمد | `wage_base` | selection | نعم | نعم |  |

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `company_id` → `res.company`، `department_id` → `hr.department`، `approved_by` → `res.users`، `move_id` → `account.move`، `payment_journal_id` → `account.journal`، `payment_move_id` → `account.move`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_compensation`؛ `_check_dates`

#### دورة تدريبية — `gs.hr.training`

- **الجدول:** `gs_hr_training` — **الوحدات:** gs_hr
- **يرث من:** mail.thread, base
- **الترتيب الافتراضي:** `date_from desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Company | `company_id` | many2one | نعم | نعم | → `res.company` (restrict) |
| التكلفة | `cost` | monetary | نعم |  |  |
| Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `company_id.currency_id` |
| من | `date_from` | date | نعم | نعم |  |
| إلى | `date_to` | date | نعم | نعم |  |
| Has Message | `has_message` | boolean | لا |  | محسوب `_compute_has_message` |
| عدد الساعات | `hours` | float | نعم |  |  |
| نوع الدورة | `kind` | selection | نعم | نعم |  |
| المتدربون | `line_ids` | one2many | نعم |  | → `gs.hr.training.line` |
| Attachment Count | `message_attachment_count` | integer | لا |  | محسوب `_compute_message_attachment_count` |
| Followers | `message_follower_ids` | one2many | نعم |  | → `mail.followers` |
| Message Delivery error | `message_has_error` | boolean | لا |  | محسوب `_compute_message_has_error` |
| Number of errors | `message_has_error_counter` | integer | لا |  | محسوب `_compute_message_has_error` |
| SMS Delivery error | `message_has_sms_error` | boolean | لا |  | محسوب `_compute_message_has_sms_error` |
| Messages | `message_ids` | one2many | نعم |  | → `mail.message` |
| Is Follower | `message_is_follower` | boolean | لا |  | محسوب `_compute_message_is_follower` |
| Action Needed | `message_needaction` | boolean | لا |  | محسوب `_compute_message_needaction` |
| Number of Actions | `message_needaction_counter` | integer | لا |  | محسوب `_compute_message_needaction` |
| Followers (Partners) | `message_partner_ids` | many2many | لا |  | → `res.partner` محسوب `_compute_message_partner_ids` |
| اسم الدورة | `name` | char | نعم | نعم |  |
| الناجحون | `passed_count` | integer | نعم |  | محسوب `_compute_counts` |
| المكان | `place` | char | نعم |  |  |
| الحالة | `state` | selection | نعم | نعم |  |
| محاور الدورة | `topics` | text | نعم |  |  |
| عدد المتدربين | `trainee_count` | integer | نعم |  | محسوب `_compute_counts` |
| المدرب أو الجهة | `trainer` | char | نعم |  |  |

**المفاتيح الخارجية:** `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_dates`

#### متدرب في دورة — `gs.hr.training.line`

- **الجدول:** `gs_hr_training_line` — **الوحدات:** gs_hr
- **يرث من:** base
- **الترتيب الافتراضي:** `training_id desc, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| نسبة الحضور % | `attendance` | float | نعم |  |  |
| الشهادة | `certificate` | binary | نعم |  |  |
| Certificate Name | `certificate_name` | char | نعم |  |  |
| من | `date_from` | date | نعم |  | محسوب `_compute_related` منقول `training_id.date_from` |
| الموظف | `employee_id` | many2one | نعم | نعم | → `hr.employee` (restrict) |
| ملاحظة | `note` | char | نعم |  |  |
| النتيجة | `result` | selection | نعم |  |  |
| الدرجة | `score` | float | نعم |  |  |
| الدورة | `training_id` | many2one | نعم | نعم | → `gs.hr.training` (cascade) |

**المفاتيح الخارجية:** `training_id` → `gs.hr.training`، `employee_id` → `hr.employee`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `gs_hr_training_line_employee_once` UNIQUE(training_id, employee_id)

#### مخالفة وجزاء — `gs.hr.violation`

- **الجدول:** `gs_hr_violation` — **الوحدات:** gs_hr
- **يرث من:** mail.thread, base
- **الترتيب الافتراضي:** `date desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| مبلغ الخصم | `amount` | monetary | نعم |  | محسوب `_compute_amount` |
| اعتمده | `approved_by` | many2one | نعم |  | → `res.users` (set null) |
| Company | `company_id` | many2one | نعم |  | → `res.company` محسوب `_compute_related` منقول `employee_id.company_id` |
| Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `company_id.currency_id` |
| التاريخ | `date` | date | نعم | نعم |  |
| الوصف | `description` | text | نعم |  |  |
| الموظف | `employee_id` | many2one | نعم | نعم | → `hr.employee` (restrict) |
| Has Message | `has_message` | boolean | لا |  | محسوب `_compute_has_message` |
| Attachment Count | `message_attachment_count` | integer | لا |  | محسوب `_compute_message_attachment_count` |
| Followers | `message_follower_ids` | one2many | نعم |  | → `mail.followers` |
| Message Delivery error | `message_has_error` | boolean | لا |  | محسوب `_compute_message_has_error` |
| Number of errors | `message_has_error_counter` | integer | لا |  | محسوب `_compute_message_has_error` |
| SMS Delivery error | `message_has_sms_error` | boolean | لا |  | محسوب `_compute_message_has_sms_error` |
| Messages | `message_ids` | one2many | نعم |  | → `mail.message` |
| Is Follower | `message_is_follower` | boolean | لا |  | محسوب `_compute_message_is_follower` |
| Action Needed | `message_needaction` | boolean | لا |  | محسوب `_compute_message_needaction` |
| Number of Actions | `message_needaction_counter` | integer | لا |  | محسوب `_compute_message_needaction` |
| Followers (Partners) | `message_partner_ids` | many2many | لا |  | → `res.partner` محسوب `_compute_message_partner_ids` |
| الرقم | `name` | char | نعم |  |  |
| قسيمة الراتب | `payslip_id` | many2one | نعم |  | → `gs.payslip` (set null) |
| الجزاء | `penalty_kind` | selection | نعم | نعم |  |
| مقدار الجزاء | `penalty_value` | float | نعم |  |  |
| الحالة | `state` | selection | نعم | نعم |  |
| المخالفة | `type_id` | many2one | نعم |  | → `gs.hr.violation.type` (set null) |

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `company_id` → `res.company`، `type_id` → `gs.hr.violation.type`، `payslip_id` → `gs.payslip`، `approved_by` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### نوع مخالفة — `gs.hr.violation.type`

- **الجدول:** `gs_hr_violation_type` — **الوحدات:** gs_hr
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Active | `active` | boolean | نعم |  |  |
| المخالفة | `name` | char | نعم | نعم |  |
| الجزاء | `penalty_kind` | selection | نعم | نعم |  |
| مقدار الجزاء | `penalty_value` | float | نعم |  |  |
| Sequence | `sequence` | integer | نعم |  |  |

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### Kitchen station — `gs.kitchen.station`

- **الجدول:** `gs_kitchen_station` — **الوحدات:** gs_pos_kds
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Active | `active` | boolean | نعم |  |  |
| الكاشيرات | `config_ids` | many2many | نعم |  | → `pos.config` |
| قسم التحضير | `name` | char | نعم | نعم |  |
| أقسام المنيو | `pos_category_ids` | many2many | نعم |  | → `pos.category` |
| Sequence | `sequence` | integer | نعم |  |  |

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### GOLDEN ERP license — `gs.license`

- **الجدول:** `gs_license` — **الوحدات:** gs_license
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|

#### GOLDEN ERP license screen — `gs.license.wizard`

- **الجدول:** `gs_license_wizard` (مؤقت، يُمسح آلياً) — **الوحدات:** gs_license
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| اسم الشركة | `company_name` | char | نعم |  |  |
| العميل | `customer` | char | لا |  | محسوب `_compute_info` |
| رقم قاعدة البيانات | `db_uuid` | char | نعم |  |  |
| صالح حتى | `expires` | date | لا |  | محسوب `_compute_info` |
| مفتاح الترخيص الجديد | `key` | text | نعم |  |  |
| ملاحظة | `message` | char | لا |  | محسوب `_compute_info` |
| رمز الطلب | `request_code` | char | نعم |  |  |
| الحالة | `state` | char | لا |  | محسوب `_compute_info` |
| عدد الكاشيرات | `terminals` | integer | لا |  | محسوب `_compute_info` |

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### Payslip — `gs.payslip`

- **الجدول:** `gs_payslip` — **الوحدات:** gs_hr, gs_payroll
- **يرث من:** base
- **الترتيب الافتراضي:** `date_from desc, employee_id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| أيام الغياب بدون أجر | `absence_days` | float | نعم |  |  |
| خصم الغياب | `absence_deduction` | monetary | نعم |  | محسوب `_compute_amounts` |
| خصم السلف | `advance_deduction` | monetary | نعم |  | محسوب `_compute_amounts` |
| أقساط السلف | `advance_line_ids` | one2many | نعم |  | → `gs.payslip.advance` |
| البدلات | `allowances` | monetary | نعم |  |  |
| الراتب الأساسي | `basic` | monetary | نعم |  |  |
| مكافأة | `bonus` | monetary | نعم |  |  |
| Company | `company_id` | many2one | نعم | نعم | → `res.company` (restrict) |
| Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `company_id.currency_id` |
| من | `date_from` | date | نعم | نعم |  |
| إلى | `date_to` | date | نعم | نعم |  |
| الموظف | `employee_id` | many2one | نعم | نعم | → `hr.employee` (restrict) |
| إجمالي الاستحقاق | `gross` | monetary | نعم |  | محسوب `_compute_amounts` |
| القيد | `move_id` | many2one | نعم |  | → `account.move` (set null) |
| Name | `name` | char | نعم |  | محسوب `_compute_name` |
| صافي الراتب | `net` | monetary | نعم |  | محسوب `_compute_amounts` |
| ملاحظات | `note` | text | نعم |  |  |
| قيمة الإضافي | `overtime_amount` | monetary | نعم |  | محسوب `_compute_amounts` |
| ساعات إضافية | `overtime_hours` | float | نعم |  |  |
| جزاءات | `penalty` | monetary | نعم |  |  |
| كشف الرواتب | `run_id` | many2one | نعم |  | → `gs.payslip.run` (cascade) |
| وعاء التأمينات | `si_base` | monetary | نعم |  | محسوب `_compute_amounts` |
| تأمينات (الموظف) | `si_employee` | monetary | نعم |  | محسوب `_compute_amounts` |
| تأمينات (المنشأة) | `si_employer` | monetary | نعم |  | محسوب `_compute_amounts` |
| الحالة | `state` | selection | نعم |  |  |
| ضريبة المرتبات | `tax` | monetary | نعم |  | محسوب `_compute_amounts` |
| الوعاء الضريبي | `taxable` | monetary | نعم |  | محسوب `_compute_amounts` |
| إجمالي الاستقطاعات | `total_deductions` | monetary | نعم |  | محسوب `_compute_amounts` |
| أيام الحضور | `worked_days` | float | نعم |  |  |

**المفاتيح الخارجية:** `run_id` → `gs.payslip.run`، `employee_id` → `hr.employee`، `company_id` → `res.company`، `move_id` → `account.move`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `gs_payslip_employee_period_unique` unique(employee_id, date_from, run_id)

**قواعد الوصول للسجلات:** GS payslip multi-company `[('company_id', 'in', company_ids)]`

#### Advance installment on a payslip — `gs.payslip.advance`

- **الجدول:** `gs_payslip_advance` — **الوحدات:** gs_payroll
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| السلفة | `advance_id` | many2one | نعم | نعم | → `gs.salary.advance` (restrict) |
| القسط | `amount` | monetary | نعم |  |  |
| Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `payslip_id.currency_id` |
| Payslip | `payslip_id` | many2one | نعم | نعم | → `gs.payslip` (cascade) |

**المفاتيح الخارجية:** `payslip_id` → `gs.payslip`، `advance_id` → `gs.salary.advance`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### Payroll run — `gs.payslip.run`

- **الجدول:** `gs_payslip_run` — **الوحدات:** gs_access_payroll, gs_payroll
- **يرث من:** base, gs.approval.mixin
- **الترتيب الافتراضي:** `date_from desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Company | `company_id` | many2one | نعم | نعم | → `res.company` (restrict) |
| Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `company_id.currency_id` |
| من | `date_from` | date | نعم | نعم |  |
| إلى | `date_to` | date | نعم | نعم |  |
| الاعتمادات | `gs_approval_ids` | many2many | لا |  | → `gs.approval` محسوب `_compute_gs_approvals` |
| وقت الاعتماد | `gs_approved_at` | datetime | لا |  | محسوب `_compute_gs_approvals` |
| اعتمده | `gs_approved_by_id` | many2one | لا |  | → `res.users` (set null) محسوب `_compute_gs_approvals` |
| كشف الرواتب | `name` | char | نعم | نعم |  |
| الصرف من | `payment_journal_id` | many2one | نعم |  | → `account.journal` (set null) |
| قيد الصرف | `payment_move_id` | many2one | نعم |  | → `account.move` (set null) |
| القسائم | `slip_ids` | one2many | نعم |  | → `gs.payslip` |
| الحالة | `state` | selection | نعم |  |  |
| إجمالي الاستحقاق | `total_gross` | monetary | لا |  | محسوب `_compute_totals` |
| صافي الرواتب | `total_net` | monetary | لا |  | محسوب `_compute_totals` |
| التأمينات (الموظف + المنشأة) | `total_si` | monetary | لا |  | محسوب `_compute_totals` |
| الضريبة | `total_tax` | monetary | لا |  | محسوب `_compute_totals` |

**المفاتيح الخارجية:** `company_id` → `res.company`، `payment_journal_id` → `account.journal`، `payment_move_id` → `account.move`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** GS payroll run multi-company `[('company_id', 'in', company_ids)]`

#### GOLDEN ERP permission — `gs.permission`

- **الجدول:** `gs_permission` — **الوحدات:** gs_access
- **يرث من:** gs.uuid.mixin, base
- **الترتيب الافتراضي:** `unit, sequence, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| الكود | `code` | char | نعم | نعم |  |
| الوصف | `description` | text | نعم |  |  |
| المعرّف الثابت | `gs_uuid` | char | نعم |  |  |
| عملية حساسة | `is_sensitive` | boolean | نعم |  |  |
| اسم الجدول | `model` | char | نعم |  | محسوب `_compute_related` منقول `model_id.model` |
| الشاشة (الجدول) | `model_id` | many2one | نعم | نعم | → `ir.model` (cascade) |
| الصلاحية | `name` | char | نعم | نعم |  |
| العملية | `operation` | selection | نعم | نعم |  |
| Sequence | `sequence` | integer | نعم |  |  |
| الوحدة | `unit` | char | نعم | نعم |  |

**المفاتيح الخارجية:** `model_id` → `ir.model`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `gs_permission_code_unique` unique(code)؛ `gs_permission_model_operation_unique` unique(model_id, operation)؛ `gs_permission_gs_uuid_unique` unique(gs_uuid)

#### Supervisor approval on the register — `gs.pos.authorization`

- **الجدول:** `gs_pos_authorization` — **الوحدات:** gs_access_pos
- **يرث من:** base
- **الترتيب الافتراضي:** `id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Action | `action` | selection | نعم | نعم |  |
| Expires At | `expires_at` | datetime | نعم |  |  |
| Order Uuid | `order_uuid` | char | نعم | نعم |  |
| Session | `session_id` | many2one | نعم | نعم | → `pos.session` (restrict) |
| المشرف | `supervisor_id` | many2one | نعم |  | → `hr.employee` (set null) |
| Used At | `used_at` | datetime | نعم |  |  |
| حتى نسبة خصم | `value` | float | نعم |  |  |

**المفاتيح الخارجية:** `session_id` → `pos.session`، `supervisor_id` → `hr.employee`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### Register event — `gs.pos.event`

- **الجدول:** `gs_pos_event` — **الوحدات:** gs_access_pos
- **يرث من:** gs.uuid.mixin, base
- **الترتيب الافتراضي:** `id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| العملية | `action` | selection | نعم |  |  |
| Company | `company_id` | many2one | نعم |  | → `res.company` محسوب `_compute_related` منقول `session_id.config_id.company_id` |
| الكاشير | `config_id` | many2one | نعم |  | → `pos.config` محسوب `_compute_related` منقول `session_id.config_id` |
| التفاصيل | `detail` | char | نعم |  |  |
| الموظف | `employee_id` | many2one | نعم |  | → `hr.employee` (set null) |
| المعرّف الثابت | `gs_uuid` | char | نعم |  |  |
| الطلب | `order_ref` | char | نعم |  |  |
| Order Uuid | `order_uuid` | char | نعم |  |  |
| الصنف | `product_id` | many2one | نعم |  | → `product.product` (set null) |
| الوردية | `session_id` | many2one | نعم |  | → `pos.session` (set null) |
| المشرف | `supervisor_id` | many2one | نعم |  | → `hr.employee` (set null) |
| حساب الكاشير | `user_id` | many2one | نعم |  | → `res.users` (set null) |
| بعد | `value_after` | float | نعم |  |  |
| قبل | `value_before` | float | نعم |  |  |

**المفاتيح الخارجية:** `session_id` → `pos.session`، `config_id` → `pos.config`، `company_id` → `res.company`، `employee_id` → `hr.employee`، `supervisor_id` → `hr.employee`، `user_id` → `res.users`، `product_id` → `product.product`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### POS Session Cash Count per Currency — `gs.pos.session.cash.count`

- **الجدول:** `gs_pos_session_cash_count` — **الوحدات:** gs_pos_multicurrency
- **يرث من:** base
- **الترتيب الافتراضي:** `session_id, currency_id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Company Currency | `company_currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `session_id.currency_id` |
| Company | `company_id` | many2one | نعم |  | → `res.company` محسوب `_compute_related` منقول `session_id.company_id` |
| Counted Amount | `counted_amount` | monetary | نعم |  |  |
| Counted In Company Currency | `counted_in_company_currency` | monetary | نعم |  | محسوب `_compute_difference` |
| Currency | `currency_id` | many2one | نعم | نعم | → `res.currency` (restrict) |
| Difference | `difference` | monetary | نعم |  | محسوب `_compute_difference` |
| Expected Amount | `expected_amount` | monetary | نعم |  |  |
| Rate | `rate` | float | نعم |  |  |
| Session | `session_id` | many2one | نعم | نعم | → `pos.session` (cascade) |

**المفاتيح الخارجية:** `session_id` → `pos.session`، `company_id` → `res.company`، `currency_id` → `res.currency`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `gs_pos_session_cash_count_session_currency_unique` unique(session_id, currency_id)

**قواعد الوصول للسجلات:** GS cash count multi-company `[('company_id', 'in', company_ids)]`

#### تصميم الفاتورة الحرارية — `gs.receipt.design`

- **الجدول:** `gs_receipt_design` — **الوحدات:** gs_receipt_design
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Active | `active` | boolean | نعم |  |  |
| يُطبع في الكاشيرات | `config_ids` | one2many | نعم |  | → `pos.config` |
| نص أسفل الفاتورة | `footer_text` | text | نعم |  |  |
| لغة الفاتورة | `language` | selection | نعم | نعم |  |
| حجم الشعار | `logo_size` | selection | نعم | نعم |  |
| اسم التصميم | `name` | char | نعم | نعم |  |
| عرض الورق | `paper` | selection | نعم | نعم |  |
| المعاينة | `preview` | html | لا |  | محسوب `_compute_preview` |
| ملاحظة الأسعار | `price_note` | char | نعم |  |  |
| Sequence | `sequence` | integer | نعم |  |  |
| إطارات وخطوط | `show_borders` | boolean | نعم |  |  |
| اسم الكاشير | `show_cashier` | boolean | نعم |  |  |
| اسم المطعم | `show_company` | boolean | نعم |  |  |
| عدد الأصناف | `show_count` | boolean | نعم |  |  |
| اسم العميل وهاتفه | `show_customer` | boolean | نعم |  |  |
| التاريخ والوقت | `show_date` | boolean | نعم |  |  |
| الخصم | `show_discount` | boolean | نعم |  |  |
| عدد الأشخاص | `show_guests` | boolean | نعم |  |  |
| الشعار | `show_logo` | boolean | نعم |  |  |
| الملاحظات | `show_note` | boolean | نعم |  |  |
| رقم الفاتورة في الأعلى | `show_number` | boolean | نعم |  |  |
| رقم الفاتورة في الأسفل | `show_number_bottom` | boolean | نعم |  |  |
| المدفوع والباقي | `show_paid` | boolean | نعم |  |  |
| طريقة الدفع | `show_payment` | boolean | نعم |  |  |
| العنوان والهاتف | `show_phone` | boolean | نعم |  |  |
| عمود السعر | `show_price` | boolean | نعم |  |  |
| رمز QR لطلب الفاتورة عبر الموقع | `show_qr` | boolean | نعم |  |  |
| رقم الطلب بخط كبير | `show_queue` | boolean | نعم |  |  |
| الخدمات | `show_service` | boolean | نعم |  |  |
| الصالة والطاولة | `show_table` | boolean | نعم |  |  |
| الضرائب والرسوم | `show_taxes` | boolean | نعم |  |  |
| نوع الطلب (محلي، سفري، توصيل) | `show_type` | boolean | نعم |  |  |
| عمود الوحدة | `show_unit` | boolean | نعم |  |  |
| الرقم الضريبي | `show_vat` | boolean | نعم |  |  |
| اسم النادل | `show_waiter` | boolean | نعم |  |  |
| إظهار البنود الصفرية (خصم 0، خدمات 0) | `show_zero` | boolean | نعم |  |  |
| حجم الخط | `size` | selection | نعم | نعم |  |
| نص أعلى الفاتورة | `top_text` | text | نعم |  |  |

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### GOLDEN ERP report — `gs.report`

- **الجدول:** `gs_report` (مؤقت، يُمسح آلياً) — **الوحدات:** gs_reports
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| الحساب | `account_id` | many2one | نعم |  | → `account.account` (set null) |
| الحسابات | `account_kind` | selection | نعم |  |  |
| مجموعة الأصناف | `categ_id` | many2one | نعم |  | → `product.category` (set null) |
| الشركة | `company_id` | many2one | نعم | نعم | → `res.company` (cascade) |
| Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `company_id.currency_id` |
| من تاريخ | `date_from` | date | نعم | نعم |  |
| إلى تاريخ | `date_to` | date | نعم | نعم |  |
| القسم | `department_id` | many2one | نعم |  | → `hr.department` (set null) |
| إخفاء الأصناف الصفرية | `hide_zero` | boolean | نعم |  |  |
| الأسطر | `line_ids` | one2many | نعم |  | → `gs.report.line` |
| المورد | `partner_id` | many2one | نعم |  | → `res.partner` (set null) |
| نقطة البيع | `pos_config_id` | many2one | نعم |  | → `pos.config` (set null) |
| القيود المرحّلة فقط | `posted_only` | boolean | نعم |  |  |
| الصنف | `product_id` | many2one | نعم |  | → `product.product` (set null) |
| التقرير | `report_type` | selection | نعم | نعم |  |
| Show Filter | `show_filter` | char | لا |  | محسوب `_compute_show_filter` |
| العنوان | `title` | char | لا |  | محسوب `_compute_title` |
| المخزن | `warehouse_id` | many2one | نعم |  | → `stock.warehouse` (set null) |

**المفاتيح الخارجية:** `company_id` → `res.company`، `account_id` → `account.account`، `warehouse_id` → `stock.warehouse`، `categ_id` → `product.category`، `product_id` → `product.product`، `pos_config_id` → `pos.config`، `partner_id` → `res.partner`، `department_id` → `hr.department`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### GOLDEN ERP report line — `gs.report.line`

- **الجدول:** `gs_report_line` (مؤقت، يُمسح آلياً) — **الوحدات:** gs_reports
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| المبلغ 1 | `amt1` | monetary | نعم |  |  |
| المبلغ 2 | `amt2` | monetary | نعم |  |  |
| المبلغ 3 | `amt3` | monetary | نعم |  |  |
| المبلغ 4 | `amt4` | monetary | نعم |  |  |
| المبلغ 5 | `amt5` | monetary | نعم |  |  |
| الرقم | `code` | char | نعم |  |  |
| العدد | `count` | integer | نعم |  |  |
| Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `report_id.currency_id` |
| التاريخ | `date` | date | نعم |  |  |
| المجموعة | `group_name` | char | نعم |  |  |
| Line Type | `line_type` | selection | نعم |  |  |
| البيان | `name` | char | نعم |  |  |
| الجهة | `partner_name` | char | نعم |  |  |
| النسبة % | `percent` | float | نعم |  |  |
| السعر | `price` | float | نعم |  |  |
| الكمية | `qty` | float | نعم |  |  |
| وارد | `qty_in` | float | نعم |  |  |
| صادر | `qty_out` | float | نعم |  |  |
| المستند | `ref` | char | نعم |  |  |
| Report | `report_id` | many2one | نعم | نعم | → `gs.report` (cascade) |
| Res | `res_id` | integer | نعم |  |  |
| Res Model | `res_model` | char | نعم |  |  |
| Sequence | `sequence` | integer | نعم |  |  |
| الوحدة | `uom` | char | نعم |  |  |

**المفاتيح الخارجية:** `report_id` → `gs.report`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### GOLDEN ERP role — `gs.role`

- **الجدول:** `gs_role` — **الوحدات:** gs_access, gs_hr, gs_purchase
- **يرث من:** gs.uuid.mixin, base
- **الترتيب الافتراضي:** `sequence, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| سجلات الوصول المولّدة | `access_ids` | many2many | نعم |  | → `ir.access` |
| Active | `active` | boolean | نعم |  |  |
| الكود | `code` | char | نعم | نعم |  |
| منسوخ من | `copied_from_id` | many2one | نعم |  | → `gs.role` (set null) |
| نطاق البيانات الافتراضي | `default_scope` | selection | نعم | نعم |  |
| الوصف | `description` | text | نعم |  |  |
| مجموعة الدور | `group_id` | many2one | نعم |  | → `res.groups` (restrict) |
| المعرّف الثابت | `gs_uuid` | char | نعم |  |  |
| مجموعات Odoo المضمّنة | `implied_group_ids` | many2many | نعم |  | → `res.groups` |
| قالب جاهز | `is_template` | boolean | نعم |  |  |
| الدور | `name` | char | نعم | نعم |  |
| الصلاحيات | `permission_line_ids` | one2many | نعم |  | → `gs.role.permission` |
| إلغاء طلب أُرسل للمطبخ | `pos_can_cancel_sent` | boolean | نعم |  |  |
| تعديل السعر في الكاشير | `pos_can_change_price` | boolean | نعم |  |  |
| القبض في الكاشير | `pos_can_pay` | boolean | نعم |  |  |
| حذف صنف أُرسل للمطبخ | `pos_can_remove_sent` | boolean | نعم |  |  |
| أقصى خصم في الكاشير % | `pos_max_discount` | float | نعم |  |  |
| Sequence | `sequence` | integer | نعم |  |  |
| المستخدمون | `user_count` | integer | لا |  | محسوب `_compute_user_count` |
| الإسنادات | `user_role_ids` | one2many | نعم |  | → `gs.user.role` |

**المفاتيح الخارجية:** `copied_from_id` → `gs.role`، `group_id` → `res.groups`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `gs_role_code_unique` unique(code)؛ `gs_role_gs_uuid_unique` unique(gs_uuid)

#### GOLDEN ERP role permission — `gs.role.permission`

- **الجدول:** `gs_role_permission` — **الوحدات:** gs_access
- **يرث من:** base
- **الترتيب الافتراضي:** `role_id, permission_id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| العملية | `operation` | selection | لا |  | محسوب `_compute_related` منقول `permission_id.operation` |
| الصلاحية | `permission_id` | many2one | نعم | نعم | → `gs.permission` (cascade) |
| الدور | `role_id` | many2one | نعم | نعم | → `gs.role` (cascade) |
| النطاق | `scope` | selection | نعم |  |  |
| الوحدة | `unit` | char | لا |  | محسوب `_compute_related` منقول `permission_id.unit` |

**المفاتيح الخارجية:** `role_id` → `gs.role`، `permission_id` → `gs.permission`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `gs_role_permission_role_permission_unique` unique(role_id, permission_id)

#### Salary advance — `gs.salary.advance`

- **الجدول:** `gs_salary_advance` — **الوحدات:** gs_access_payroll, gs_payroll
- **يرث من:** base, gs.approval.mixin
- **الترتيب الافتراضي:** `date desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| المبلغ | `amount` | monetary | نعم | نعم |  |
| Company | `company_id` | many2one | نعم |  | → `res.company` محسوب `_compute_related` منقول `employee_id.company_id` |
| Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `company_id.currency_id` |
| التاريخ | `date` | date | نعم | نعم |  |
| المخصوم | `deducted` | monetary | نعم |  | محسوب `_compute_amounts` |
| الخصومات | `deduction_ids` | one2many | نعم |  | → `gs.payslip.advance` |
| الموظف | `employee_id` | many2one | نعم | نعم | → `hr.employee` (restrict) |
| الاعتمادات | `gs_approval_ids` | many2many | لا |  | → `gs.approval` محسوب `_compute_gs_approvals` |
| وقت الاعتماد | `gs_approved_at` | datetime | لا |  | محسوب `_compute_gs_approvals` |
| اعتمده | `gs_approved_by_id` | many2one | لا |  | → `res.users` (set null) محسوب `_compute_gs_approvals` |
| القسط الشهري | `installment` | monetary | نعم |  | محسوب `_compute_amounts` |
| عدد الأقساط | `installments` | integer | نعم | نعم |  |
| القيد | `move_id` | many2one | نعم |  | → `account.move` (set null) |
| المرجع | `name` | char | نعم | نعم |  |
| الصرف من | `payment_journal_id` | many2one | نعم |  | → `account.journal` (set null) |
| المتبقي | `remaining` | monetary | نعم |  | محسوب `_compute_amounts` |
| الحالة | `state` | selection | نعم |  |  |

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `company_id` → `res.company`، `payment_journal_id` → `account.journal`، `move_id` → `account.move`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### Segregation of duties policy — `gs.sod.policy`

- **الجدول:** `gs_sod_policy` — **الوحدات:** gs_access
- **يرث من:** gs.uuid.mixin, base
- **الترتيب الافتراضي:** `company_id, document`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| مفعّلة | `active` | boolean | نعم |  |  |
| من مبلغ | `amount_threshold` | monetary | نعم |  |  |
| الشركة | `company_id` | many2one | نعم | نعم | → `res.company` (cascade) |
| Currency | `currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `company_id.currency_id` |
| المستند | `document` | selection | نعم | نعم |  |
| المعرّف الثابت | `gs_uuid` | char | نعم |  |  |
| القاعدة | `rule` | selection | نعم | نعم |  |

**المفاتيح الخارجية:** `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `gs_sod_policy_company_document_unique` unique(company_id, document)؛ `gs_sod_policy_gs_uuid_unique` unique(gs_uuid)

#### Table reservation — `gs.table.reservation`

- **الجدول:** `gs_table_reservation` — **الوحدات:** gs_pos_reservation
- **يرث من:** base
- **الترتيب الافتراضي:** `date_start`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Color | `color` | integer | لا |  | محسوب `_compute_color` |
| Company | `company_id` | many2one | نعم |  | → `res.company` (set null) |
| ينتهي | `date_end` | datetime | نعم |  | محسوب `_compute_end` |
| الموعد | `date_start` | datetime | نعم | نعم |  |
| المدة (ساعات) | `duration` | float | نعم |  |  |
| الصالة | `floor_id` | many2one | نعم |  | → `restaurant.floor` (set null) |
| عدد الأشخاص | `guests` | integer | نعم |  |  |
| اسم العميل | `name` | char | نعم | نعم |  |
| ملاحظات | `note` | text | نعم |  |  |
| العميل | `partner_id` | many2one | نعم |  | → `res.partner` (set null) |
| الجوال | `phone` | char | نعم |  |  |
| الحالة | `state` | selection | نعم |  |  |
| الطاولة | `table_id` | many2one | نعم |  | → `restaurant.table` (set null) |

**المفاتيح الخارجية:** `partner_id` → `res.partner`، `floor_id` → `restaurant.floor`، `table_id` → `restaurant.table`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_overlap`

#### GOLDEN ERP role assignment — `gs.user.role`

- **الجدول:** `gs_user_role` — **الوحدات:** gs_access
- **يرث من:** gs.uuid.mixin, base
- **الترتيب الافتراضي:** `user_id, role_id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Active | `active` | boolean | نعم |  |  |
| الفروع | `company_ids` | many2many | نعم |  | → `res.company` |
| وقت الإسناد | `granted_at` | datetime | نعم |  |  |
| أسنده | `granted_by_id` | many2one | نعم |  | → `res.users` (set null) |
| المعرّف الثابت | `gs_uuid` | char | نعم |  |  |
| ساري الآن | `is_effective` | boolean | لا |  | محسوب `_compute_is_effective` |
| الدور | `role_id` | many2one | نعم | نعم | → `gs.role` (restrict) |
| المستخدم | `user_id` | many2one | نعم | نعم | → `res.users` (cascade) |
| من تاريخ | `valid_from` | date | نعم |  |  |
| حتى تاريخ | `valid_until` | date | نعم |  |  |

**المفاتيح الخارجية:** `user_id` → `res.users`، `role_id` → `gs.role`، `granted_by_id` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `gs_user_role_user_role_unique` unique(user_id, role_id)؛ `gs_user_role_gs_uuid_unique` unique(gs_uuid)؛ `gs_user_role_dates_order` CHECK(valid_until IS NULL OR valid_from IS NULL OR valid_until >= valid_from)

#### GOLDEN ERP UUIDv7 key — `gs.uuid.mixin`

- **الجدول:** `gs_uuid_mixin` — **الوحدات:** gs_access
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| المعرّف الثابت | `gs_uuid` | char | نعم |  |  |

#### جهاز نادل — `gs.waiter.device`

- **الجدول:** `gs_waiter_device` — **الوحدات:** gs_waiter
- **يرث من:** base
- **الترتيب الافتراضي:** `name`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Active | `active` | boolean | نعم |  |  |
| Company | `company_id` | many2one | نعم |  | → `res.company` محسوب `_compute_related` منقول `config_id.company_id` |
| الكاشير | `config_id` | many2one | نعم | نعم | → `pos.config` (restrict) |
| آخر استخدام | `last_seen` | datetime | نعم |  |  |
| اسم الجهاز | `name` | char | نعم | نعم |  |
| رمز الربط | `pair_code` | char | نعم |  |  |
| صالح حتى | `pair_until` | datetime | نعم |  |  |
| تاريخ الربط | `paired_at` | datetime | نعم |  |  |
| عنوان الخادم في التطبيق | `server_hint` | char | لا |  | محسوب `_compute_server_hint` |
| الحالة | `state` | selection | لا |  | محسوب `_compute_state` |
| Token Hash | `token_hash` | char | نعم |  |  |
| مستخدم الجهاز | `user_id` | many2one | نعم |  | → `res.users` (restrict) |

**المفاتيح الخارجية:** `config_id` → `pos.config`، `company_id` → `res.company`، `user_id` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`

### نماذج Odoo الأصلية المستخدمة في الشاشات (218)

للاختصار تُذكر هنا الحقول التي أضافتها وحداتنا، والعلاقات والتحققات. بقية الحقول في جداول الشاشات أعلاه.


#### الحساب — `account.account`

- **الجدول:** `account_account` — **الوحدات:** account, point_of_sale, spreadsheet_account
- **يرث من:** mail.thread, mail.activity.mixin, base, pos.load.mixin
- **الترتيب الافتراضي:** `code_path, account_type, name_path, id`

**المفاتيح الخارجية:** `currency_id` → `res.currency`، `parent_id` → `account.account`، `account_stock_variation_id` → `account.account`، `account_stock_expense_id` → `account.account`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_account_code`؛ `_check_account_is_bank_journal_bank_account`؛ `_check_account_type_sales_purchase_journal`؛ `_check_company_consistency`؛ `_check_journal_consistency`: Ensure the currency set on the journal is the same as the currency set on the linked accounts.؛ `_check_reconcile`؛ `_constrains_reconcile`

**قواعد الوصول للسجلات:** Account multi-company `[('company_ids', 'parent_of', company_ids)]`

#### الحساب التحليلي — `account.analytic.account`

- **الجدول:** `account_analytic_account` — **الوحدات:** account, analytic, mrp_account, purchase, stock_account
- **يرث من:** mail.thread, base
- **الترتيب الافتراضي:** `plan_id, name asc`

**المفاتيح الخارجية:** `plan_id` → `account.analytic.plan`، `root_plan_id` → `account.analytic.plan`، `company_id` → `res.company`، `partner_id` → `res.partner`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_company_consistency`

**قواعد الوصول للسجلات:** Analytic multi company rule `['\|',('company_id','=',False),('company_id', 'parent_of', company_ids)]`

#### نموذج التوزيع التحليلي — `account.analytic.distribution.model`

- **الجدول:** `account_analytic_distribution_model` — **الوحدات:** account, analytic
- **يرث من:** analytic.mixin, base
- **الترتيب الافتراضي:** `sequence, id desc`

**المفاتيح الخارجية:** `partner_id` → `res.partner`، `partner_category_id` → `res.partner.category`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`، `product_id` → `product.product`، `product_categ_id` → `product.category`

**التحققات:** `_check_analytic_distribution`؛ `_check_company_accounts`: Ensure accounts specific to a company isn't used in any distribution model that wouldn't be specific to the company

**قواعد الوصول للسجلات:** Analytic distribution model multi company rule `['\|',('company_id','=',False),('company_id', 'parent_of', company_ids)]`

#### البند التحليلي — `account.analytic.line`

- **الجدول:** `account_analytic_line` — **الوحدات:** account, analytic, mrp_account
- **يرث من:** analytic.plan.fields.mixin, base
- **الترتيب الافتراضي:** `date desc, id desc`

**المفاتيح الخارجية:** `account_id` → `account.analytic.account`، `product_uom_id` → `uom.uom`، `partner_id` → `res.partner`، `user_id` → `res.users`، `company_id` → `res.company`، `currency_id` → `res.currency`، `create_uid` → `res.users`، `write_uid` → `res.users`، `product_id` → `product.product`، `general_account_id` → `account.account`، `journal_id` → `account.journal`، `move_line_id` → `account.move.line`، `x_plan1_id` → `account.analytic.account`

**التحققات:** `wrapper`؛ `_check_general_account_id`

**قواعد الوصول للسجلات:** Analytic line multi company rule `[('company_id', 'in', company_ids)]`

#### الخطة التحليلية — `account.analytic.plan`

- **الجدول:** `account_analytic_plan` — **الوحدات:** analytic, stock_account
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence asc, id`

**المفاتيح الخارجية:** `parent_id` → `account.analytic.plan`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### معاملة بنكية — `account.bank.statement.line`

- **الجدول:** `account_bank_statement_line` — **الوحدات:** account, point_of_sale, pos_hr
- **يرث من:** base
- **الترتيب الافتراضي:** `internal_index desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| المبلغ كتابةً | `gs_amount_words` | char | لا |  | محسوب `_compute_related` منقول `move_id.gs_amount_words` |
| الاعتمادات | `gs_approval_ids` | many2many | لا |  | → `gs.approval` محسوب `_compute_related` منقول `move_id.gs_approval_ids` |
| وقت الاعتماد | `gs_approved_at` | datetime | لا |  | محسوب `_compute_related` منقول `move_id.gs_approved_at` |
| اعتمده | `gs_approved_by_id` | many2one | لا |  | → `res.users` محسوب `_compute_related` منقول `move_id.gs_approved_by_id` |
| إجمالي الخصم | `gs_total_discount` | monetary | لا |  | محسوب `_compute_related` منقول `move_id.gs_total_discount` |
| إجمالي الكميات | `gs_total_qty` | float | لا |  | محسوب `_compute_related` منقول `move_id.gs_total_qty` |

**المفاتيح الخارجية:** `move_id` → `account.move`، `journal_id` → `account.journal`، `company_id` → `res.company`، `statement_id` → `account.bank.statement`، `partner_id` → `res.partner`، `currency_id` → `res.currency`، `foreign_currency_id` → `res.currency`، `create_uid` → `res.users`، `write_uid` → `res.users`، `pos_session_id` → `pos.session`، `employee_id` → `hr.employee`

**التحققات:** `_check_amounts_currencies`: Ensure the consistency the specified amounts and the currencies.

**قواعد قاعدة البيانات:** `account_bank_statement_line_unreconciled_idx` ؛ `account_bank_statement_line_orphan_idx` ؛ `account_bank_statement_line_main_idx` 

**قواعد الوصول للسجلات:** Point Of Sale Bank Statement Line POS User `[('pos_session_id', '!=', False)]`؛ Point Of Sale Bank Statement Line POS User `[('pos_session_id', '!=', False)]`؛ Account bank statement line company rule `[('company_id', 'in', company_ids)]`

#### تقريب القيم المالية في الحساب — `account.cash.rounding`

- **الجدول:** `account_cash_rounding` — **الوحدات:** account, point_of_sale
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `profit_account_id` → `account.account`، `loss_account_id` → `account.account`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_session_state`؛ `validate_rounding`

**قواعد الوصول للسجلات:** Account cash rounding multi-company `['\|', ('company_id', '=', False), ('company_id', 'parent_of', company_ids)]`

#### التصنيف الضريبي — `account.fiscal.position`

- **الجدول:** `account_fiscal_position` — **الوحدات:** account, point_of_sale
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `country_id` → `res.country`، `country_group_id` → `res.country.group`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_zip`؛ `_validate_foreign_vat_country`

**قواعد الوصول للسجلات:** Account fiscal Mapping company rule `[('company_id', 'parent_of', company_ids)]`

#### الشروط التجارية — `account.incoterms`

- **الجدول:** `account_incoterms` — **الوحدات:** account
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### إحصائيات الفواتير — `account.invoice.report`

- **الجدول:** `account_invoice_report` — **الوحدات:** account
- **يرث من:** base
- **الترتيب الافتراضي:** `invoice_date desc`

**المفاتيح الخارجية:** `move_id` → `account.move`، `journal_id` → `account.journal`، `company_id` → `res.company`، `company_currency_id` → `res.currency`، `partner_id` → `res.partner`، `commercial_partner_id` → `res.partner`، `country_id` → `res.country`، `invoice_user_id` → `res.users`، `fiscal_position_id` → `account.fiscal.position`، `product_id` → `product.product`، `product_uom_id` → `uom.uom`، `product_categ_id` → `product.category`، `account_id` → `account.account`، `currency_id` → `res.currency`

**قواعد الوصول للسجلات:** Invoice Analysis multi-company `[('company_id', 'in', company_ids)]`

#### دفتر اليومية — `account.journal`

- **الجدول:** `account_journal` — **الوحدات:** account, account_payment, point_of_sale
- **يرث من:** portal.mixin, mail.alias.mixin.optional, mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `sequence, type, code`

**المفاتيح الخارجية:** `alias_id` → `mail.alias`، `default_account_id` → `account.account`، `suspense_account_id` → `account.account`، `non_deductible_account_id` → `account.account`، `currency_id` → `res.currency`، `company_id` → `res.company`، `invoice_template_pdf_report_id` → `ir.actions.report`، `profit_account_id` → `account.account`، `loss_account_id` → `account.account`، `bank_account_id` → `res.partner.bank`، `journal_group_id` → `account.journal.group`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_auto_post_draft_entries`؛ `_check_bank_account`؛ `_check_company_consistency`؛ `_check_incoming_einvoice_notification_email`؛ `_check_payment_method_line_ids_multiplicity`: Check and ensure that the payment method lines multiplicity is respected.؛ `_check_type`؛ `_check_type_default_account_id_type`

**قواعد قاعدة البيانات:** `account_journal_code_company_uniq` unique (company_id, code)

**قواعد الوصول للسجلات:** Journal multi-company `[('company_id', 'parent_of', company_ids)]`

#### مجموعة حساب اليومية — `account.journal.group`

- **الجدول:** `account_journal_group` — **الوحدات:** account
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `account_journal_group_uniq_name` unique(name)

#### قيد اليومية — `account.move`

- **الجدول:** `account_move` — **الوحدات:** account, account_edi_ubl_cii, account_payment, gs_access, gs_accounting, mrp_account, point_of_sale, pos_stock, purchase, purchase_edi_ubl_bis3, stock_account
- **يرث من:** portal.mixin, mail.thread.main.attachment, mail.activity.mixin, sequence.mixin, product.catalog.mixin, account.document.import.mixin, base, pos.load.mixin, gs.approval.mixin
- **الترتيب الافتراضي:** `date desc, name desc, invoice_date desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| المبلغ كتابةً | `gs_amount_words` | char | لا |  | محسوب `_compute_gs_totals` |
| الاعتمادات | `gs_approval_ids` | many2many | لا |  | → `gs.approval` محسوب `_compute_gs_approvals` |
| وقت الاعتماد | `gs_approved_at` | datetime | لا |  | محسوب `_compute_gs_approvals` |
| اعتمده | `gs_approved_by_id` | many2one | لا |  | → `res.users` (set null) محسوب `_compute_gs_approvals` |
| إجمالي الخصم | `gs_total_discount` | monetary | لا |  | محسوب `_compute_gs_totals` |
| إجمالي الكميات | `gs_total_qty` | float | لا |  | محسوب `_compute_gs_totals` |

**المفاتيح الخارجية:** `message_main_attachment_id` → `ir.attachment`، `journal_id` → `account.journal`، `company_id` → `res.company`، `origin_payment_id` → `account.payment`، `statement_line_id` → `account.bank.statement.line`، `tax_cash_basis_rec_id` → `account.partial.reconcile`، `tax_cash_basis_origin_move_id` → `account.move`، `auto_post_origin_id` → `account.move`، `invoice_payment_term_id` → `account.payment.term`، `partner_id` → `res.partner`، `commercial_partner_id` → `res.partner`، `partner_shipping_id` → `res.partner`، `partner_bank_id` → `res.partner.bank`، `fiscal_position_id` → `account.fiscal.position`، `preferred_payment_method_line_id` → `account.payment.method.line`، `currency_id` → `res.currency`، `reversed_entry_id` → `account.move`، `invoice_user_id` → `res.users`، `import_source_attachment_id` → `ir.attachment`، `invoice_incoterm_id` → `account.incoterms`، `invoice_cash_rounding_id` → `account.cash.rounding`، `create_uid` → `res.users`، `write_uid` → `res.users`، `reversed_pos_order_id` → `pos.order`، `pos_session_sales_id` → `pos.session`، `pos_session_refunds_id` → `pos.session`، `pos_session_correction_id` → `pos.session`

**التحققات:** `_check_invoice_currency_rate`: Ensure the currency rate is strictly positive when invoice currency differs from company currency.؛ `_check_journal_move_type`؛ `_check_statement_journal`؛ `wrapper`؛ `_require_bill_date_for_autopost`: Vendor bills must have an invoice date set to be posted. Require it for auto-posted bills.؛ `_validate_taxes_country`: By playing with the fiscal position in the form view, it is possible to keep taxes on the invoices from a different country than the one allowed by the fiscal c

**قواعد قاعدة البيانات:** `account_move_checked_idx` ؛ `account_move_payment_idx` ؛ `account_move_unique_name` ؛ `account_move_journal_id_date_idx` ؛ `account_move_journal_id_company_id_idx` ؛ `account_move_made_gaps` ؛ `account_move_duplicate_bills_idx` ؛ `account_move_duplicate_invoices_idx` ؛ `account_move_account_move_sanitize_payment_ref_idx` ؛ `account_move_check_document_tax_mode_set` check(move_type NOT IN ('out_invoice', 'out_refund', 'out_receipt', 'in_invoice', 'in_refund', 'in_receipt') OR document_tax_mode IS NOT NULL)

**قواعد الوصول للسجلات:** Purchase User Journal Entry `[('move_type', 'in', ('in_invoice', 'in_refund', 'in_receipt'))]`؛ Invoice POS User `[('pos_order_ids', '!=', False)]`؛ Portal Personal Account Invoices `[('state', 'not in', ('cancel', 'draft')), ('move_type', 'in', ('out_invoice', 'out_refund', 'in_invoice', 'in_refund'))`؛ Account Entry `[('company_id', 'in', company_ids)]`؛ GOLDEN ERP scope: account.move `user.gs_scope_domain('account.move')`

#### حركة القيد — `account.move.line`

- **الجدول:** `account_move_line` — **الوحدات:** account, mrp_account, point_of_sale, pos_loyalty, pos_stock, purchase, purchase_stock, stock_account
- **يرث من:** analytic.mixin, mail.track.mixin, res.currency.rate.consolidation.mixin, product.catalog.line.mixin, base
- **الترتيب الافتراضي:** `date desc, move_name desc, id`

**المفاتيح الخارجية:** `product_id` → `product.product`، `move_id` → `account.move`، `journal_id` → `account.journal`، `company_id` → `res.company`، `company_currency_id` → `res.currency`، `account_id` → `account.account`، `currency_id` → `res.currency`، `partner_id` → `res.partner`، `reconcile_model_id` → `account.reconcile.model`، `payment_id` → `account.payment`، `statement_line_id` → `account.bank.statement.line`، `statement_id` → `account.bank.statement`، `group_tax_id` → `account.tax`، `tax_line_id` → `account.tax`، `tax_group_id` → `account.tax.group`، `tax_repartition_line_id` → `account.tax.repartition.line`، `full_reconcile_id` → `account.full.reconcile`، `product_uom_id` → `uom.uom`، `cogs_origin_id` → `account.move.line`، `create_uid` → `res.users`، `write_uid` → `res.users`، `pos_order_line_id` → `pos.order.line`، `purchase_line_id` → `purchase.order.line`، `stock_move_id` → `stock.move`

**التحققات:** `_check_analytic_distribution`؛ `_check_caba_non_caba_shared_tags`: When mixing cash basis and non cash basis taxes, it is important that those taxes don't share tags on the repartition creating a single account.move.line.  Shar؛ `_check_off_balance`؛ `_check_payable_receivable`؛ `_constrains_deductible_percentage`؛ `_constrains_matching_number`

**قواعد قاعدة البيانات:** `account_move_line_check_credit_debit` CHECK(display_type IN ('line_section', 'line_subsection', 'line_note') OR credit * debit=0)؛ `account_move_line_check_amount_currency_balance_sign` CHECK(                 display_type IN ('line_section', 'line_subsection', 'line_note')                 OR (                     (balance <= 0 AND amount_currency <= 0)                     OR                     (balance >= 0 AND amount_currency >= 0)                 )             )؛ `account_move_line_check_accountable_required_fields` CHECK(display_type IN ('line_section', 'line_subsection', 'line_note') OR account_id IS NOT NULL)؛ `account_move_line_check_non_accountable_fields_null` CHECK(display_type NOT IN ('line_section', 'line_subsection', 'line_note') OR (amount_currency = 0 AND debit = 0 AND credit = 0 AND account_id IS NULL))؛ `account_move_line_partner_id_ref_idx` ؛ `account_move_line_date_name_id_idx` ؛ `account_move_line_unreconciled_index` ؛ `account_move_line_journal_id_neg_amnt_residual_idx` ؛ `account_move_line_account_id_date_idx` 

**قواعد الوصول للسجلات:** Normal User Account Move Line `[('move_id', 'access', 'read')]`؛ Normal User Account Move Line `[('move_id', 'access', 'read')]`؛ Normal User Account Move Line `[('move_id', 'access', 'read')]`؛ Portal Invoice Lines `[('parent_state', 'not in', ('cancel', 'draft')), ('move_id.move_type', 'in', ('out_invoice', 'out_refund', 'in_invoice'`؛ Entry lines `[('company_id', 'in', company_ids)]`

#### الدفع — `account.payment`

- **الجدول:** `account_payment` — **الوحدات:** account, account_payment, gs_access, point_of_sale, pos_online_payment
- **يرث من:** mail.thread.main.attachment, mail.activity.mixin, base, gs.approval.mixin
- **الترتيب الافتراضي:** `date desc, name desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| الاعتمادات | `gs_approval_ids` | many2many | لا |  | → `gs.approval` محسوب `_compute_gs_approvals` |
| وقت الاعتماد | `gs_approved_at` | datetime | لا |  | محسوب `_compute_gs_approvals` |
| اعتمده | `gs_approved_by_id` | many2one | لا |  | → `res.users` (set null) محسوب `_compute_gs_approvals` |

**المفاتيح الخارجية:** `message_main_attachment_id` → `ir.attachment`، `move_id` → `account.move`، `journal_id` → `account.journal`، `company_id` → `res.company`، `partner_bank_id` → `res.partner.bank`، `return_partner_bank_id` → `res.partner.bank`، `paired_internal_transfer_payment_id` → `account.payment`، `payment_method_line_id` → `account.payment.method.line`، `payment_method_id` → `account.payment.method`، `currency_id` → `res.currency`، `partner_id` → `res.partner`، `commercial_partner_id` → `res.partner`، `outstanding_account_id` → `account.account`، `destination_account_id` → `account.account`، `create_uid` → `res.users`، `write_uid` → `res.users`، `payment_transaction_id` → `payment.transaction`، `payment_token_id` → `payment.token`، `source_payment_id` → `account.payment`، `pos_payment_method_id` → `pos.payment.method`، `force_outstanding_account_id` → `account.account`، `pos_session_id` → `pos.session`، `pos_order_id` → `pos.order`

**التحققات:** `_check_move_id`؛ `_check_payment_method_line_id`: Ensure the 'payment_method_line_id' field is not null. Can't be done using the regular 'required=True' because the field is a computed editable stored one.

**قواعد قاعدة البيانات:** `account_payment_check_amount_not_negative` CHECK(amount >= 0.0)؛ `account_payment_journal_id_company_id_idx` ؛ `account_payment_unmatched_idx` 

**قواعد الوصول للسجلات:** Account payment company rule `[('company_id', 'in', company_ids)]`؛ GOLDEN ERP scope: account.payment `user.gs_scope_domain('account.payment')`

#### شروط السداد — `account.payment.term`

- **الجدول:** `account_payment_term` — **الوحدات:** account
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_lines`

**قواعد الوصول للسجلات:** Account payment term company rule `['\|', ('company_id', '=', False), ('company_id', 'parent_of', company_ids)]`

#### تأمين قيود اليومية — `account.secure.entries.wizard`

- **الجدول:** `account_secure_entries_wizard` (مؤقت، يُمسح آلياً) — **الوحدات:** account
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### الضريبة — `account.tax`

- **الجدول:** `account_tax` — **الوحدات:** account, account_edi_ubl_cii, point_of_sale, purchase
- **يرث من:** mail.thread, base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence,id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `tax_group_id` → `account.tax.group`، `cash_basis_transition_account_id` → `account.account`، `country_id` → `res.country`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_children_scope`؛ `_check_company_consistency`؛ `_check_default_taxes`؛ `_constrains_name`؛ `_validate_repartition_lines`؛ `validate_tax_group_id`

**قواعد الوصول للسجلات:** Tax multi-company `[('company_id', 'parent_of', company_ids)]`

#### مجموعة الضريبة — `account.tax.group`

- **الجدول:** `account_tax_group` — **الوحدات:** account, point_of_sale
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence asc, id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `country_id` → `res.country`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** Tax group multi-company `[('company_id', 'parent_of', company_ids)]`

#### نظام ترقيم الباركود — `barcode.nomenclature`

- **الجدول:** `barcode_nomenclature` — **الوحدات:** barcodes, barcodes_gs1_nomenclature
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_pattern`

#### قاعدة — `base`

- **الجدول:** `base` — **الوحدات:** base, base_import, gs_access, hr, html_editor, mail, phone_validation, web, web_hierarchy
- **الترتيب الافتراضي:** `id`

#### استيراد تطبيق — `base.import.module`

- **الجدول:** `base_import_module` (مؤقت، يُمسح آلياً) — **الوحدات:** base_import_module
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### تصدير اللغة — `base.language.export`

- **الجدول:** `base_language_export` (مؤقت، يُمسح آلياً) — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `model_id` → `ir.model`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### استيراد لغة — `base.language.import`

- **الجدول:** `base_language_import` (مؤقت، يُمسح آلياً) — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### تحديث التطبيق — `base.module.update`

- **الجدول:** `base_module_update` (مؤقت، يُمسح آلياً) — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### ترقية التطبيق — `base.module.upgrade`

- **الجدول:** `base_module_upgrade` (مؤقت، يُمسح آلياً) — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### تنبيه الفعالية — `calendar.alarm`

- **الجدول:** `calendar_alarm` — **الوحدات:** calendar, calendar_sms
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `mail_template_id` → `mail.template`، `create_uid` → `res.users`، `write_uid` → `res.users`، `sms_template_id` → `sms.template`

#### User Calendar — `calendar.calendar`

- **الجدول:** `calendar_calendar` — **الوحدات:** calendar
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** Calendar: update `[('calendar_user_ids', 'any', [('user_id', '=', user.id)])]`

#### فعالية التقويم — `calendar.event`

- **الجدول:** `calendar_event` — **الوحدات:** calendar, calendar_sms, hr_calendar, hr_holidays
- **يرث من:** mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `start desc`

**المفاتيح الخارجية:** `calendar_id` → `calendar.calendar`، `user_id` → `res.users`، `videocall_channel_id` → `discuss.channel`، `res_model_id` → `ir.model`، `recurrence_id` → `calendar.recurrence`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_closing_date`

**قواعد قاعدة البيانات:** `calendar_event_access_token_unique` unique(access_token)؛ `calendar_event_check_no_recurrent_draft` CHECK(NOT (is_draft AND recurrency))

**قواعد الوصول للسجلات:** Own events `[('partner_ids', 'in', user.partner_id.id)]`؛ Private events `['\|', '\|', '\|', '\|', ('effective_privacy', 'in', ['public', 'confidential']), ('user_id', '=', user.id), '\|', ('cre`

#### نوع اجتماع الفعالية — `calendar.event.type`

- **الجدول:** `calendar_event_type` — **الوحدات:** calendar
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `calendar_event_type_name_uniq` unique (name)

#### الدقة العشرية — `decimal.precision`

- **الجدول:** `decimal_precision` — **الوحدات:** account, base, point_of_sale
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `decimal_precision_name_uniq` unique (name)

#### الموجز — `digest.digest`

- **الجدول:** `digest_digest` — **الوحدات:** account, digest, point_of_sale, stock
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### Digest Tip — `digest.tip`

- **الجدول:** `digest_tip` — **الوحدات:** digest
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence`

**المفاتيح الخارجية:** `group_id` → `res.groups`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### احتفظ بسجل المكالمات — `discuss.call.history`

- **الجدول:** `discuss_call_history` — **الوحدات:** mail
- **يرث من:** base
- **الترتيب الافتراضي:** `start_dt DESC, id DESC`

**المفاتيح الخارجية:** `channel_id` → `discuss.channel`، `start_call_message_id` → `mail.message`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `discuss_call_history_channel_id_not_null_constraint` CHECK (channel_id IS NOT NULL)؛ `discuss_call_history_start_dt_is_not_null_constraint` CHECK (start_dt IS NOT NULL)؛ `discuss_call_history_message_id_unique_constraint` UNIQUE (start_call_message_id)؛ `discuss_call_history_channel_id_end_dt_idx` 

**قواعد الوصول للسجلات:** discuss.call.history: read call history of accessible channels `[('channel_id', 'access', 'read')]`

#### Discussion Category — `discuss.category`

- **الجدول:** `discuss_category` — **الوحدات:** mail
- **يرث من:** bus.sync.mixin, bus.listener.mixin, base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `discuss_category_name_unique` UNIQUE(name)

#### قناة المناقشة — `discuss.channel`

- **الجدول:** `discuss_channel` — **الوحدات:** calendar, hr, mail, mail_bot, portal_discuss
- **يرث من:** mail.thread, bus.sync.mixin, base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `discuss_category_id` → `discuss.category`، `parent_channel_id` → `discuss.channel`، `from_message_id` → `mail.message`، `group_public_id` → `res.groups`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_constraint_from_message_id`؛ `_constraint_group_id_channel`؛ `_constraint_parent_channel_id`؛ `_constraint_partners_chat`؛ `_constraint_subscription_department_ids_channel`

**قواعد قاعدة البيانات:** `discuss_channel_from_message_id_unique` UNIQUE(from_message_id)؛ `discuss_channel_member_indices_unique` ؛ `discuss_channel_member_indices_channel_check` CHECK(channel_type = 'chat' OR member_indices IS NULL)؛ `discuss_channel_member_indices_chat_check` CHECK(channel_type != 'chat' OR member_indices IS NOT NULL AND trim(member_indices) <> '')؛ `discuss_channel_uuid_unique` UNIQUE(uuid)؛ `discuss_channel_group_public_id_check` CHECK (channel_type = 'channel' OR group_public_id IS NULL)؛ `discuss_channel_readonly_channel_type_check` CHECK (is_readonly IS NOT TRUE OR channel_type = 'channel')

**قواعد الوصول للسجلات:** discuss.channel: can access channels (as member or as group allowed) `[                     "\|",                         "&",                             ("channel_type", "!=", "channel"), `؛ discuss.channel: can update channels (as member or as group allowed) `[                     "\|",                         "&",                             ("channel_type", "!=", "channel"), `

#### عضو القناة — `discuss.channel.member`

- **الجدول:** `discuss_channel_member` — **الوحدات:** mail
- **يرث من:** bus.listener.mixin, bus.sync.mixin, base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `partner_id` → `res.partner`، `guest_id` → `mail.guest`، `channel_id` → `discuss.channel`، `seen_message_id` → `mail.message`، `rtc_inviting_session_id` → `discuss.channel.rtc.session`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_channel_role_supported`؛ `_constrains_rtc_inviting_session_id`؛ `_contrains_no_public_member`

**قواعد قاعدة البيانات:** `discuss_channel_member_channel_id_id_idx` ؛ `discuss_channel_member_seen_message_id_idx` ؛ `discuss_channel_member_partner_unique` ؛ `discuss_channel_member_guest_unique` ؛ `discuss_channel_member_partner_or_guest_exists` CHECK((partner_id IS NOT NULL AND guest_id IS NULL) OR (partner_id IS NULL AND guest_id IS NOT NULL))

**قواعد الوصول للسجلات:** discuss.channel.member: access their own entries `[                     ('is_self', '=', True),                     ('channel_id', 'access', 'read'),                 ]`؛ discuss.channel.member: leave a channel that can be left `[                     ('is_self', '=', True),                     ('channel_id', 'access', 'read'),                     `؛ discuss.channel.member: read members of accessible channels `[('channel_id', 'access', 'read')]`؛ discuss.channel.member: channel owner can remove members except owners `[                     ("channel_id.self_member_id.channel_role", "=", "owner"),                     ("channel_role", "!=`؛ discuss.channel.member: channel admin can remove members except admins and owners `[                     ("channel_id.self_member_id.channel_role", "=", "admin"),                     ("channel_role", "="`؛ discuss.channel.member: can join accessible channels `[                     ('is_self', '=', True),                     ('channel_id.channel_type', '=', 'channel'),          `؛ discuss.channel.member: internal users can invite others in accessible channels `[                     ('is_self', '=', False),                     ('channel_id.channel_type', '=', 'channel'),         `؛ discuss.channel.member: internal users can invite others in channels they are member of `[                     ('is_self', '=', False),                     ('channel_id.channel_type', 'not in', ('channel', 'ch`

#### جلسة بريد RTC — `discuss.channel.rtc.session`

- **الجدول:** `discuss_channel_rtc_session` — **الوحدات:** mail
- **يرث من:** bus.listener.mixin, base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `channel_member_id` → `discuss.channel.member`، `channel_id` → `discuss.channel`، `partner_id` → `res.partner`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `discuss_channel_rtc_session_channel_member_unique` UNIQUE(channel_member_id)

#### حفظ الـ GIF المفضل من الواجهة البرمجية لـ API — `discuss.gif.favorite`

- **الجدول:** `discuss_gif_favorite` — **الوحدات:** mail
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `discuss_gif_favorite_user_gif_favorite` unique(create_uid,tenor_gif_id)

**قواعد الوصول للسجلات:** Discuss.gif.favorite: User access `[('create_uid', '=', user.id)]`

#### خادم البريد الوارد — `fetchmail.server`

- **الجدول:** `fetchmail_server` — **الوحدات:** google_gmail, mail, microsoft_outlook
- **يرث من:** base, google.gmail.mixin, microsoft.outlook.mixin
- **الترتيب الافتراضي:** `priority`

**المفاتيح الخارجية:** `object_id` → `ir.model`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_use_google_gmail_service`؛ `_check_use_microsoft_outlook_service`

#### الحضور — `hr.attendance`

- **الجدول:** `hr_attendance` — **الوحدات:** hr_attendance, hr_holidays_attendance
- **يرث من:** mail.thread, hr.time.rule.source.mixin, base
- **الترتيب الافتراضي:** `check_in desc`

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `work_entry_type_id` → `hr.work.entry.type`، `time_rule_id` → `hr.time.rule`، `source_attendance_id` → `hr.attendance`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_break_duration`: Check that ``break_duration`` is positive, only set on closed attendances and not longer than the attendance.  :raise ValidationError: if one of these condition؛ `_check_validity`: Check the attendance against the other attendances of the employee.  An employee has at most one open attendance (without ``check_out``) and no overlapping atte؛ `_check_validity_check_in_check_out`: Check that ``check_out`` is not earlier than ``check_in``.  :raise ValidationError: if it is

**قواعد الوصول للسجلات:** Attendance own user: create/edit his own attendances `[('employee_id.user_id', '=', user.id), '\|', ('state', '!=', 'validated'), ('employee_id.company_id.attendance_validati`؛ Attendance Officer: Restrict Attendances to managed employees `[('employee_id.attendance_manager_id', '=', user.id)]`؛ Attendance base user: Read his own attendances in other apps `[('employee_id.user_id', '=', user.id)]`؛ Employee multi company rule `['\|',('employee_id.company_id','=',False),('employee_id.company_id', 'in', company_ids)]`

#### القسم — `hr.department`

- **الجدول:** `hr_department` — **الوحدات:** hr, hr_holidays
- **يرث من:** mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `name`

**المفاتيح الخارجية:** `company_id` → `res.company`، `parent_id` → `hr.department`، `manager_id` → `hr.employee`، `master_department_id` → `hr.department`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** Department Access For Managers `[             '\|',             ('manager_id', 'in', user.employee_id.ids),             ('manager_id.is_subordinate', '=`؛ Department multi company rule `[('company_id', 'in', company_ids + [False])]`

#### سبب المغادرة — `hr.departure.reason`

- **الجدول:** `hr_departure_reason` — **الوحدات:** hr
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence`

**المفاتيح الخارجية:** `country_id` → `res.country`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** Departure Reason: multi company `[('country_code', 'in', user.env.companies.mapped('country_code') + [False])]`

#### الموظف — `hr.employee`

- **الجدول:** `hr_employee` — **الوحدات:** gs_access_pos, gs_hr, gs_payroll, gs_pos_flow, hr, hr_attendance, hr_calendar, hr_holidays, hr_holidays_attendance, hr_skills, hr_work_entry, pos_hr
- **يرث من:** mail.thread.main.attachment, mail.thread.phone, mail.activity.mixin, resource.mixin, avatar.mixin, base, pos.load.mixin
- **الترتيب الافتراضي:** `name, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| السلف | `gs_advance_ids` | one2many | نعم |  | → `gs.salary.advance` |
| بدل إعاشة | `gs_allowance_food` | monetary | نعم |  |  |
| بدل سكن | `gs_allowance_housing` | monetary | نعم |  |  |
| بدلات أخرى | `gs_allowance_other` | monetary | نعم |  |  |
| بدل مواصلات | `gs_allowance_transport` | monetary | نعم |  |  |
| التقييمات | `gs_appraisal_ids` | one2many | نعم |  | → `gs.hr.appraisal` |
| رقم الموظف | `gs_code` | char | نعم |  |  |
| تاريخ التثبيت | `gs_confirm_date` | date | نعم |  |  |
| Currency | `gs_currency_id` | many2one | لا |  | → `res.currency` محسوب `_compute_related` منقول `company_id.currency_id` |
| العهد | `gs_custody_ids` | one2many | نعم |  | → `gs.hr.custody` |
| عهد لدى الموظف | `gs_custody_open` | integer | لا |  | محسوب `_compute_gs_counts` |
| الوثائق | `gs_document_ids` | one2many | نعم |  | → `gs.hr.document` |
| وثائق منتهية أو قريبة الانتهاء | `gs_documents_alert` | integer | لا |  | محسوب `_compute_gs_counts` |
| رقم البصمة | `gs_fingerprint_id` | char | نعم |  |  |
| الدرجة الوظيفية | `gs_grade` | char | نعم |  |  |
| الضامن | `gs_guarantor` | char | نعم |  |  |
| هاتف الضامن | `gs_guarantor_phone` | char | نعم |  |  |
| تاريخ التعيين | `gs_hire_date` | date | نعم |  |  |
| اللقب | `gs_name_family` | char | نعم |  |  |
| الاسم الأول | `gs_name_first` | char | نعم |  |  |
| الاسم الثاني | `gs_name_second` | char | نعم |  |  |
| الاسم الثالث | `gs_name_third` | char | نعم |  |  |
| سقف خصم خاص بالموظف | `gs_pos_discount_limit` | boolean | نعم |  |  |
| الصالات المسموحة | `gs_pos_floor_ids` | many2many | نعم |  | → `restaurant.floor` |
| سقف خصمه % | `gs_pos_max_discount` | float | نعم |  |  |
| القبض | `gs_pos_pay` | selection | نعم | نعم |  |
| نوع البيع الافتراضي في الكاشير | `gs_pos_preset_id` | many2one | نعم |  | → `pos.preset` (set null) |
| دوره في الكاشير | `gs_pos_role_id` | many2one | نعم |  | → `gs.role` (set null) |
| نهاية الفترة التجريبية | `gs_probation_end` | date | نعم |  |  |
| المؤهلات والخبرات | `gs_qualification_ids` | one2many | نعم |  | → `gs.hr.qualification` |
| المخالصات | `gs_settlement_ids` | one2many | نعم |  | → `gs.hr.settlement` |
| مشترك في التأمينات | `gs_si_enrolled` | boolean | نعم |  |  |
| حالة الموظف | `gs_status` | selection | نعم | نعم |  |
| معفى من ضريبة المرتبات | `gs_tax_exempt` | boolean | نعم |  |  |
| الدورات | `gs_training_line_ids` | one2many | نعم |  | → `gs.hr.training.line` |
| المخالفات | `gs_violation_ids` | one2many | نعم |  | → `gs.hr.violation` |

**المفاتيح الخارجية:** `resource_id` → `resource.resource`، `company_id` → `res.company`، `message_main_attachment_id` → `ir.attachment`، `current_version_id` → `hr.version`، `contract_template_id` → `hr.version`، `user_id` → `res.users`، `work_contact_id` → `res.partner`، `country_of_birth` → `res.country`، `parent_id` → `hr.employee`، `coach_id` → `hr.employee`، `monday_location_id` → `hr.work.location`، `tuesday_location_id` → `hr.work.location`، `wednesday_location_id` → `hr.work.location`، `thursday_location_id` → `hr.work.location`، `friday_location_id` → `hr.work.location`، `saturday_location_id` → `hr.work.location`، `sunday_location_id` → `hr.work.location`، `create_uid` → `res.users`، `write_uid` → `res.users`، `attendance_manager_id` → `res.users`، `last_attendance_id` → `hr.attendance`، `leave_manager_id` → `res.users`، `gs_pos_preset_id` → `pos.preset`، `gs_pos_role_id` → `gs.role`

**التحققات:** `_check_salary_distribution`؛ `_verify_barcode`؛ `_verify_pin`

**قواعد قاعدة البيانات:** `hr_employee_barcode_uniq` unique (barcode)؛ `hr_employee_user_uniq` unique (user_id, company_id)؛ `hr_employee_gs_code_unique` unique(gs_code, company_id)

**قواعد الوصول للسجلات:** Employee multi company rule `[('company_id', 'in', company_ids + [False])]`؛ GOLDEN ERP scope: hr.employee `user.gs_scope_domain('hr.employee')`

#### فئة الموظف — `hr.employee.category`

- **الجدول:** `hr_employee_category` — **الوحدات:** hr
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `hr_employee_category_name_uniq` unique (name)

#### مغادرة الموظف / إنهاء الخدمة — `hr.employee.departure`

- **الجدول:** `hr_employee_departure` — **الوحدات:** hr, hr_holidays
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `departure_reason_id` → `hr.departure.reason`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_departure_validity`

**قواعد الوصول للسجلات:** HR Employee Departure: Multi Company `[('employee_id.company_id', 'in', company_ids)]`؛ HR Departure: Multi Company `[('employee_id.company_id', 'in', company_ids)]`

#### موظف في القطاع العام — `hr.employee.public`

- **الجدول:** `hr_employee_public` — **الوحدات:** gs_access_pos, gs_pos_flow, hr, hr_attendance, hr_holidays, hr_skills
- **يرث من:** base
- **الترتيب الافتراضي:** `name, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| سقف خصم خاص بالموظف | `gs_pos_discount_limit` | boolean | نعم |  |  |
| الصالات المسموحة | `gs_pos_floor_ids` | many2many | نعم |  | → `restaurant.floor` |
| سقف خصمه % | `gs_pos_max_discount` | float | نعم |  |  |
| القبض | `gs_pos_pay` | selection | نعم |  |  |
| نوع البيع الافتراضي في الكاشير | `gs_pos_preset_id` | many2one | نعم |  | → `pos.preset` (set null) |
| دوره في الكاشير | `gs_pos_role_id` | many2one | نعم |  | → `gs.role` (set null) |

**المفاتيح الخارجية:** `department_id` → `hr.department`، `job_id` → `hr.job`، `company_id` → `res.company`، `address_id` → `res.partner`، `work_contact_id` → `res.partner`، `work_location_id` → `hr.work.location`، `user_id` → `res.users`، `resource_id` → `resource.resource`، `resource_calendar_id` → `resource.calendar`، `employee_id` → `hr.employee`، `parent_id` → `hr.employee.public`، `coach_id` → `hr.employee.public`، `monday_location_id` → `hr.work.location`، `tuesday_location_id` → `hr.work.location`، `wednesday_location_id` → `hr.work.location`، `thursday_location_id` → `hr.work.location`، `friday_location_id` → `hr.work.location`، `saturday_location_id` → `hr.work.location`، `sunday_location_id` → `hr.work.location`، `create_uid` → `res.users`، `write_uid` → `res.users`، `leave_manager_id` → `res.users`، `gs_pos_preset_id` → `pos.preset`، `gs_pos_role_id` → `gs.role`

#### مستوى المهارة المطلوب للموظف — `hr.employee.skill`

- **الجدول:** `hr_employee_skill` — **الوحدات:** hr_skills
- **يرث من:** hr.individual.skill.mixin, base
- **الترتيب الافتراضي:** `skill_type_id, skill_level_id desc`

**المفاتيح الخارجية:** `skill_id` → `hr.skill`، `skill_level_id` → `hr.skill.level`، `skill_type_id` → `hr.skill.type`، `employee_id` → `hr.employee`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_date`؛ `wrapper`؛ `_check_skill_level`؛ `_check_skill_type`

**قواعد الوصول للسجلات:** Employee skill: employee: create/write/unlink own `[('employee_id.user_id','=',user.id)]`

#### تقرير مهارات الموظفين — `hr.employee.skill.report`

- **الجدول:** `hr_employee_skill_report` — **الوحدات:** hr_skills
- **يرث من:** hr.manager.department.report, base
- **الترتيب الافتراضي:** `employee_id, level_progress desc`

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `company_id` → `res.company`، `department_id` → `hr.department`، `job_id` → `hr.job`، `skill_id` → `hr.skill`، `skill_type_id` → `hr.skill.type`

**قواعد الوصول للسجلات:** Employee Skill Report: employee's manager `[('has_department_manager_access', '=', True)]`؛ Employee Skill Report: Multi-Company Rule `[('company_id', 'in', company_ids + [False])]`

#### نوع الموظف — `hr.employee.type`

- **الجدول:** `hr_employee_type` — **الوحدات:** hr
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, name`

**المفاتيح الخارجية:** `country_id` → `res.country`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_country_id`

**قواعد الوصول للسجلات:** HR Contract Type: Multi Company `['\|', ('country_id', '=', False), ('country_id', 'in', user.env.companies.country_id.ids)]`

#### المسمى الوظيفي — `hr.job`

- **الجدول:** `hr_job` — **الوحدات:** hr, hr_skills
- **يرث من:** mail.thread, base
- **الترتيب الافتراضي:** `sequence`

**المفاتيح الخارجية:** `recruiter_id` → `hr.employee`، `department_id` → `hr.department`، `company_id` → `res.company`، `employee_type_id` → `hr.employee.type`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `hr_job_name_company_uniq` unique(name, company_id, department_id)؛ `hr_job_no_of_recruitment_positive` CHECK(no_of_recruitment >= 0)

**قواعد الوصول للسجلات:** Job multi company rule `[('company_id', 'in', company_ids + [False])]`

#### Skill for job position — `hr.job.skill`

- **الجدول:** `hr_job_skill` — **الوحدات:** hr_skills
- **يرث من:** hr.individual.skill.mixin, base
- **الترتيب الافتراضي:** `skill_type_id, skill_level_id desc`

**المفاتيح الخارجية:** `skill_id` → `hr.skill`، `skill_level_id` → `hr.skill.level`، `skill_type_id` → `hr.skill.type`، `job_id` → `hr.job`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_date`؛ `wrapper`؛ `_check_skill_level`؛ `_check_skill_type`

#### الإجازات — `hr.leave`

- **الجدول:** `hr_leave` — **الوحدات:** hr_holidays, hr_holidays_attendance
- **يرث من:** mail.thread.main.attachment, mail.activity.mixin, hr.leave.display.name.mixin, hr.time.rule.source.mixin, base
- **الترتيب الافتراضي:** `date_from desc`

**المفاتيح الخارجية:** `message_main_attachment_id` → `ir.attachment`، `user_id` → `res.users`، `work_entry_type_id` → `hr.work.entry.type`، `employee_id` → `hr.employee`، `employee_company_id` → `res.company`، `company_id` → `res.company`، `department_id` → `hr.department`، `resource_calendar_id` → `resource.calendar`، `meeting_id` → `calendar.event`، `first_approver_id` → `hr.employee`، `second_approver_id` → `hr.employee`، `time_rule_id` → `hr.time.rule`، `source_leave_id` → `hr.leave`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_contracts`: Forbid a time off over several versions with different working schedules.  A time off can still end up across such versions when the versions are changed after ؛ `_check_date`؛ `_check_date_state`؛ `_check_executive_employee_type`؛ `_check_max_absence_per_day`

**قواعد قاعدة البيانات:** `hr_leave_date_check2` CHECK ((date_from <= date_to))؛ `hr_leave_date_check3` CHECK ((request_date_from <= request_date_to))؛ `hr_leave_duration_check` CHECK ( number_of_days >= 0 )؛ `hr_leave_date_to_date_from_index` 

**قواعد الوصول للسجلات:** Time Off base.group_user read `[('employee_id.user_id', '=', user.id)]`؛ Time Off base.group_user create/write `[             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     `؛ Time Off base.group_user unlink `[('employee_id.user_id', '=', user.id), ('state', 'in', ['confirm', 'validate1'])]`؛ Time Off Responsible read `[                 ('employee_id.leave_manager_id', '=', user.id),         ]`؛ Time Off Responsible create/write `[             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     `؛ Time Off: multi company global rule `[('company_id', 'in', company_ids)]`

#### مستوى خطة الاستحقاق — `hr.leave.accrual.level`

- **الجدول:** `hr_leave_accrual_level` — **الوحدات:** hr_holidays, hr_holidays_attendance
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence asc`

**المفاتيح الخارجية:** `accrual_plan_id` → `hr.leave.accrual.plan`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_dates`؛ `_check_maximum_leaves`؛ `_check_worked_hours`: Forbid the ``worked_hours`` frequency on levels accruing at the start of the period.  :raise ValidationError: if ``frequency = 'worked_hours'`` and     ``accrue

**قواعد قاعدة البيانات:** `hr_leave_accrual_level_start_count_check` CHECK((start_count > 0 AND milestone_date = 'after') OR (start_count = 0 AND milestone_date = 'creation'))؛ `hr_leave_accrual_level_added_value_greater_than_zero` CHECK(added_value > 0)؛ `hr_leave_accrual_level_valid_max_carriedover_duration_value` CHECK(action_with_unused_accruals <> 'all' OR carryover_options <> 'limited' OR COALESCE(max_carriedover_duration, 0) > 0)؛ `hr_leave_accrual_level_valid_accrual_validity_value` CHECK(accrual_validity IS NOT TRUE OR COALESCE(accrual_validity_count, 0) > 0)؛ `hr_leave_accrual_level_valid_yearly_cap_value` CHECK(cap_accrued_time_yearly IS NOT TRUE OR COALESCE(maximum_leave_yearly, 0) > 0)

#### خطة الاستحقاق — `hr.leave.accrual.plan`

- **الجدول:** `hr_leave_accrual_plan` — **الوحدات:** hr_holidays
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `work_entry_type_id` → `hr.work.entry.type`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** Accrual plan multi company rule `[('company_id', 'in', company_ids + [False])]`

#### مخصص الإجازات — `hr.leave.allocation`

- **الجدول:** `hr_leave_allocation` — **الوحدات:** hr_holidays, hr_holidays_attendance
- **يرث من:** mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `create_date desc`

**المفاتيح الخارجية:** `work_entry_type_id` → `hr.work.entry.type`، `employee_id` → `hr.employee`، `employee_company_id` → `res.company`، `manager_id` → `hr.employee`، `approver_id` → `hr.employee`، `second_approver_id` → `hr.employee`، `department_id` → `hr.department`، `accrual_plan_id` → `hr.leave.accrual.plan`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_accrual_plan_id`؛ `_check_accrual_plan_work_entry_type`؛ `_check_date_from_date_to`؛ `_check_negative_allocation`: Allow negative allocations only for types allowing a negative balance, within their cap.  The negative allocations of the employee and type overlapping the vali

**قواعد الوصول للسجلات:** Allocations: employee: read own `[             '\|',                 ('employee_id.leave_manager_id', '=', user.id),                 ('employee_id.user_i`؛ Allocations: base.group_user create/write `[             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     `؛ Allocations base.group_user unlink `[('employee_id.user_id', '=', user.id), ('state', '=', 'draft')]`؛ Allocations: holiday user: create/write `[             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     `؛ Allocations: Responsible: create/write `[             '\|',                 '&',                     ('employee_id.user_id', '=', user.id),                     `؛ Time Off: multi company global rule `[             '\|',                 ('employee_id', '=', False),                 ('employee_id.company_id', 'in', compan`

#### تقرير تحليل الحضور والإجازات — `hr.leave.attendance.report`

- **الجدول:** `hr_leave_attendance_report` — **الوحدات:** hr_holidays_attendance
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `schedule_id` → `resource.calendar`

#### Time Off Per Employee Summary / Report — `hr.leave.employee.report`

- **الجدول:** `hr_leave_employee_report` — **الوحدات:** hr_holidays
- **يرث من:** base
- **الترتيب الافتراضي:** `False`

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `leave_id` → `hr.leave`، `work_entry_type_id` → `hr.work.entry.type`

#### يوم إلزامي — `hr.leave.mandatory.day`

- **الجدول:** `hr_leave_mandatory_day` — **الوحدات:** hr_holidays
- **يرث من:** base
- **الترتيب الافتراضي:** `start_date desc, end_date desc`

**المفاتيح الخارجية:** `company_id` → `res.company`، `resource_calendar_id` → `resource.calendar`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `hr_leave_mandatory_day_date_from_after_day_to` CHECK(start_date <= end_date)

**قواعد الوصول للسجلات:** Mandatory Day: multi company rule `[('company_id', 'in', company_ids + [False])]`

#### ملخص/تقرير الإجازة — `hr.leave.report`

- **الجدول:** `hr_leave_report` — **الوحدات:** hr_holidays
- **يرث من:** hr.manager.department.report, base
- **الترتيب الافتراضي:** `date_from DESC, employee_id`

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `leave_id` → `hr.leave`، `allocation_id` → `hr.leave.allocation`، `department_id` → `hr.department`، `work_entry_type_id` → `hr.work.entry.type`، `company_id` → `res.company`

**قواعد الوصول للسجلات:** Time Off Summary / Report: Internal User `[('has_department_manager_access', '=', True)]`؛ Time Off Report: multi company global rule `[('company_id', 'in', company_ids + [False])]`

#### تقويم الإجازات — `hr.leave.report.calendar`

- **الجدول:** `hr_leave_report_calendar` — **الوحدات:** hr_holidays
- **يرث من:** hr.leave.display.name.mixin, base
- **الترتيب الافتراضي:** `request_date_from DESC, employee_id`

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `user_id` → `res.users`، `department_id` → `hr.department`، `job_id` → `hr.job`، `company_id` → `res.company`، `work_entry_type_id` → `hr.work.entry.type`، `leave_id` → `hr.leave`

**قواعد الوصول للسجلات:** Time Off Report Calendar: multi company global rule `[('company_id', 'in', company_ids + [False])]`

#### نوع هيكل الراتب — `hr.payroll.structure.type`

- **الجدول:** `hr_payroll_structure_type` — **الوحدات:** hr
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `default_resource_calendar_id` → `resource.calendar`، `country_id` → `res.country`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** HR Payroll Structure Type: Multi Company `['\|', ('country_id', '=', False), ('country_id', 'in', user.env.companies.mapped('country_id').ids)]`

#### بند السيرة الذاتية لموظف — `hr.resume.line`

- **الجدول:** `hr_resume_line` — **الوحدات:** hr_skills
- **يرث من:** base
- **الترتيب الافتراضي:** `line_type_id, date_end desc, date_start desc`

**المفاتيح الخارجية:** `employee_id` → `hr.employee`، `line_type_id` → `hr.resume.line.type`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `hr_resume_line_date_check` CHECK ((date_start <= date_end OR date_end IS NULL))

**قواعد الوصول للسجلات:** Resume: employee: create/write/unlink own `[('employee_id.user_id','=',user.id)]`

#### نوع بند السيرة الذاتية — `hr.resume.line.type`

- **الجدول:** `hr_resume_line_type` — **الوحدات:** hr_skills
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### المهارة — `hr.skill`

- **الجدول:** `hr_skill` — **الوحدات:** hr_skills
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, name`

**المفاتيح الخارجية:** `skill_type_id` → `hr.skill.type`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### مستوى المهارة — `hr.skill.level`

- **الجدول:** `hr_skill_level` — **الوحدات:** hr_skills
- **يرث من:** base
- **الترتيب الافتراضي:** `level_progress`

**المفاتيح الخارجية:** `skill_type_id` → `hr.skill.type`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `hr_skill_level_check_level_progress` CHECK(level_progress BETWEEN 0 AND 100)

#### نوع المهارة — `hr.skill.type`

- **الجدول:** `hr_skill_type` — **الوحدات:** hr_skills
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, name`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_no_null_skill_or_skill_level`

#### قاعدة الوقت — `hr.time.rule`

- **الجدول:** `hr_time_rule` — **الوحدات:** hr_attendance, hr_holidays, hr_holidays_attendance, hr_work_entry
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `country_id` → `res.country`، `company_id` → `res.company`، `resource_calendar_id` → `resource.calendar`، `work_entry_type_id` → `hr.work.entry.type`، `create_uid` → `res.users`، `write_uid` → `res.users`، `allocation_type_id` → `hr.work.entry.type`

**التحققات:** `_check_employee_domain`

**قواعد قاعدة البيانات:** `hr_time_rule_timing_start_is_hour` CHECK(0 <= timing_start AND timing_start < 24)؛ `hr_time_rule_timing_stop_is_hour` CHECK(0 <= timing_stop AND timing_stop <= 24)؛ `hr_time_rule_timing_start_less_than_timing_stop` CHECK(timing_start < timing_stop)؛ `hr_time_rule_at_least_one_day` CHECK(apply_monday OR apply_tuesday OR apply_wednesday OR apply_thursday OR apply_friday OR apply_saturday OR apply_sunday OR apply_on_public_holidays)

**قواعد الوصول للسجلات:** HR Time Rule: multi-company `['\|', '&', ('company_id', '!=', False), ('company_id', 'in', company_ids), '&', ('company_id', '=', False), ('country_i`

#### عقد الموظف — `hr.version`

- **الجدول:** `hr_version` — **الوحدات:** hr, hr_attendance, hr_holidays, hr_holidays_attendance, hr_work_entry
- **يرث من:** mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `date_version`

**المفاتيح الخارجية:** `company_id` → `res.company`، `employee_id` → `hr.employee`، `last_modified_uid` → `res.users`، `country_id` → `res.country`، `private_state_id` → `res.country.state`، `private_country_id` → `res.country`، `department_id` → `hr.department`، `job_id` → `hr.job`، `address_id` → `res.partner`، `work_location_id` → `hr.work.location`، `departure_id` → `hr.employee.departure`، `resource_calendar_id` → `resource.calendar`، `contract_template_id` → `hr.version`، `structure_type_id` → `hr.payroll.structure.type`، `employee_type_id` → `hr.employee.type`، `hr_responsible_id` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`، `allocation_from_working_schedule_id` → `hr.leave.allocation`

**التحققات:** `_check_contracts`: Check that the time off of the versions does not span different working schedules.؛ `_check_dates`

**قواعد قاعدة البيانات:** `hr_version_check_contract_start_date_defined` CHECK(contract_date_end IS NULL OR contract_date_start IS NOT NULL)؛ `hr_version_check_unique_date_version` ؛ `hr_version_check_wage_positive` CHECK(wage >= 0)

**قواعد الوصول للسجلات:** HR Contract: Multi Company `[('company_id', 'in', company_ids)]`

#### نوع الوقت — `hr.work.entry.type`

- **الجدول:** `hr_work_entry_type` — **الوحدات:** hr_holidays, hr_work_entry
- **يرث من:** mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `sequence`

**المفاتيح الخارجية:** `country_id` → `res.country`، `create_uid` → `res.users`، `write_uid` → `res.users`، `leave_notif_subtype_id` → `mail.message.subtype`، `allocation_notif_subtype_id` → `mail.message.subtype`

**التحققات:** `_check_allow_request_on_top`: Forbid requests on top of absences.؛ `_check_code_unicity`: There should be maximum one work entry type per code, per country.؛ `_check_country_id`؛ `_check_elligible_for_accrual_rate`: Working time types always count for the accruals.؛ `_check_leaves_for_count_days_as`: Forbid changing ``count_days_as`` once requests of the type exist.؛ `_check_overlapping_public_holidays`: Forbid changing whether public holidays count when this year's requests overlap one.؛ `check_allocation_requirement_edit_validity`: Forbid changing ``requires_allocation`` once requests of the type exist.

**قواعد قاعدة البيانات:** `hr_work_entry_type_check_negative` CHECK(NOT allows_negative OR max_allowed_negative > 0)

**قواعد الوصول للسجلات:** HR Work Entry: Multi Company `[('country_id', 'in', user.env.companies.mapped('country_id').ids + [False])]`

#### مكان العمل — `hr.work.location`

- **الجدول:** `hr_work_location` — **الوحدات:** hr
- **يرث من:** base
- **الترتيب الافتراضي:** `name`

**المفاتيح الخارجية:** `company_id` → `res.company`، `address_id` → `res.partner`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### حساب IAP — `iap.account`

- **الجدول:** `iap_account` — **الوحدات:** iap, iap_mail, sms
- **يرث من:** base, mail.thread
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `service_id` → `iap.service`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `validate_warning_alerts`

**قواعد الوصول للسجلات:** User IAP Account `['\|', ('company_ids', '=', False), ('company_ids', 'in', company_ids)]`؛ User IAP Account `['\|', ('company_ids', '=', False), ('company_ids', 'in', company_ids)]`

#### قاعدة — `ir.access`

- **الجدول:** `ir_access` — **الوحدات:** base, mail
- **يرث من:** base, mail.thread
- **الترتيب الافتراضي:** `model_id, group_id, id`

**المفاتيح الخارجية:** `model_id` → `ir.model`، `group_id` → `res.groups`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_domain`؛ `_check_model_name`

#### نافذة الإجراء — `ir.actions.act_window`

- **الجدول:** `ir_act_window` — **الوحدات:** base
- **يرث من:** ir.actions.actions, base
- **الترتيب الافتراضي:** `name, id`

**المفاتيح الخارجية:** `binding_model_id` → `ir.model`، `create_uid` → `res.users`، `write_uid` → `res.users`، `view_id` → `ir.ui.view`، `search_view_id` → `ir.ui.view`

**التحققات:** `_check_model`؛ `_check_path`؛ `_check_view_mode`

**قواعد قاعدة البيانات:** `ir_act_window_path_unique` unique(path)

#### إجراء — `ir.actions.actions`

- **الجدول:** `ir_actions` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `name, id`

**المفاتيح الخارجية:** `binding_model_id` → `ir.model`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_path`

**قواعد قاعدة البيانات:** `ir_actions_path_unique` unique(path)

#### إجراء العميل — `ir.actions.client`

- **الجدول:** `ir_act_client` — **الوحدات:** base
- **يرث من:** ir.actions.actions, base
- **الترتيب الافتراضي:** `name, id`

**المفاتيح الخارجية:** `binding_model_id` → `ir.model`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_path`

**قواعد قاعدة البيانات:** `ir_act_client_path_unique` unique(path)

#### إجراء التقرير — `ir.actions.report`

- **الجدول:** `ir_act_report_xml` — **الوحدات:** account, account_edi_ubl_cii, base, base_report_wkhtmltox, gs_access, purchase, stock
- **يرث من:** ir.actions.actions, base
- **الترتيب الافتراضي:** `name, id`

**المفاتيح الخارجية:** `binding_model_id` → `ir.model`، `create_uid` → `res.users`، `write_uid` → `res.users`، `paperformat_id` → `report.paperformat`

**التحققات:** `_check_path`

**قواعد قاعدة البيانات:** `ir_act_report_xml_path_unique` unique(path)

#### إجراء الخادم — `ir.actions.server`

- **الجدول:** `ir_act_server` — **الوحدات:** base, mail, sms
- **يرث من:** ir.actions.actions, base, mail.thread, mail.activity.mixin
- **الترتيب الافتراضي:** `sequence,name,id`

**المفاتيح الخارجية:** `activity_user_id` → `res.users`، `activity_type_id` → `mail.activity.type`، `binding_model_id` → `ir.model`، `create_uid` → `res.users`، `write_uid` → `res.users`، `model_id` → `ir.model`، `parent_id` → `ir.actions.server`، `crud_model_id` → `ir.model`، `link_field_id` → `ir.model.fields`، `update_field_id` → `ir.model.fields`، `update_related_model_id` → `ir.model`، `sequence_id` → `ir.sequence`، `selection_value` → `ir.model.fields.selection`، `template_id` → `mail.template`، `activity_plan_id` → `mail.activity.plan`، `activity_role_id` → `res.role`، `sms_template_id` → `sms.template`

**التحققات:** `_check_activity_plan_and_type`؛ `_check_children`؛ `_check_path`؛ `_check_python_code`

**قواعد قاعدة البيانات:** `ir_act_server_path_unique` unique(path)

#### معالج التهيئة — `ir.actions.todo`

- **الجدول:** `ir_actions_todo` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `action_id` → `ir.actions.actions`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### أصل — `ir.asset`

- **الجدول:** `ir_asset` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### مرفق — `ir.attachment`

- **الجدول:** `ir_attachment` — **الوحدات:** account, api_doc, base, bus, html_editor, mail, product, web, web_unsplash
- **يرث من:** base, bus.listener.mixin
- **الترتيب الافتراضي:** `id desc`

**المفاتيح الخارجية:** `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`، `original_id` → `ir.attachment`

**التحققات:** `_check_circular_attachment`؛ `_check_unsplash`

**قواعد قاعدة البيانات:** `ir_attachment_res_idx` ؛ `ir_attachment_mail_call_artifact_uniq` 

**قواعد الوصول للسجلات:** read public attachments `[('public', '=', True)]`؛ read res_model `[('res_access_read', '=', True)]`؛ write res_model `[('res_access_write', '=', True)]`

#### معيار النظام — `ir.config_parameter`

- **الجدول:** `ir_config_parameter` — **الوحدات:** analytic, base, mail
- **يرث من:** base
- **الترتيب الافتراضي:** `key`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `ir_config_parameter_key_uniq` unique (key)

#### إجراء مجدول — `ir.cron`

- **الجدول:** `ir_cron` — **الوحدات:** base, mail
- **يرث من:** base, mail.thread, mail.activity.mixin
- **الترتيب الافتراضي:** `cron_name, id`

**المفاتيح الخارجية:** `ir_actions_server_id` → `ir.actions.server`، `user_id` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `ir_cron_check_strictly_positive_interval` CHECK(interval_number > 0)

#### الإجراء المُشغَّل — `ir.cron.trigger`

- **الجدول:** `ir_cron_trigger` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `cron_id` → `ir.cron`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### القيمة الافتراضية — `ir.default`

- **الجدول:** `ir_default` — **الوحدات:** base, mail
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `field_id` → `ir.model.fields`، `user_id` → `res.users`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_json_format`

**قواعد الوصول للسجلات:** Defaults: alter personal defaults `[('user_id','=',user.id)]`

#### إجراء مضمن — `ir.embedded.actions`

- **الجدول:** `ir_embedded_actions` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `parent_action_id` → `ir.actions.act_window`، `action_id` → `ir.actions.actions`، `user_id` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `ir_embedded_actions_check_only_one_action_defined` CHECK(             (action_id IS NOT NULL AND python_method IS NULL)             OR (action_id IS NULL AND python_method IS NOT NULL)         )؛ `ir_embedded_actions_check_python_method_requires_name` CHECK(NOT (python_method IS NOT NULL AND name IS NULL))

**قواعد الوصول للسجلات:** Users can modify or delete embedded actions that they have created or that are shared `[('user_id', 'in', [user.id, False])]`

#### تصفية — `ir.filters`

- **الجدول:** `ir_filters` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `model_id, name, id desc`

**المفاتيح الخارجية:** `action_id` → `ir.actions.actions`، `embedded_action_id` → `ir.embedded.actions`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_sort`

**قواعد قاعدة البيانات:** `ir_filters_get_filters_index` ؛ `ir_filters_check_res_id_only_when_embedded_action` CHECK(NOT (embedded_parent_res_id IS NOT NULL AND embedded_action_id IS NULL))؛ `ir_filters_check_sort_json` CHECK(sort IS NULL OR jsonb_typeof(sort::jsonb) = 'array')

**قواعد الوصول للسجلات:** ir.filter: portal/public `[('user_ids', 'in', user.ids)]`؛ ir.filter: owner or global `[('user_ids','in',[False,user.id])]`

#### مسار HTTP — `ir.http`

- **الجدول:** `ir_http` — **الوحدات:** account, auth_signup, auth_totp, auth_totp_mail, barcodes, barcodes_gs1_nomenclature, base, base_import_module, base_setup, bus, calendar, gs_access, gs_license, hr_attendance, html_editor, http_routing, mail, partner_autocomplete, payment, point_of_sale, portal, pos_online_payment_self_order, pos_self_order, spreadsheet, utm, web, web_tour
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

#### تسجيل — `ir.logging`

- **الجدول:** `ir_logging` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `id DESC`

#### خادم البريد الإلكتروني — `ir.mail_server`

- **الجدول:** `ir_mail_server` — **الوحدات:** base, google_gmail, mail, microsoft_outlook
- **يرث من:** base, google.gmail.mixin, microsoft.outlook.mixin
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`، `owner_user_id` → `res.users`

**التحققات:** `_check_smtp_ssl_files`؛ `_check_use_google_gmail_service`؛ `_check_use_microsoft_outlook_service`

**قواعد قاعدة البيانات:** `ir_mail_server_certificate_requires_tls` CHECK(smtp_encryption != 'none' OR smtp_authentication != 'certificate')؛ `ir_mail_server_unique_owner_user_id` UNIQUE(owner_user_id)

#### النموذج — `ir.model`

- **الجدول:** `ir_model` — **الوحدات:** base, bus, mail, sms, spreadsheet, web
- **يرث من:** base
- **الترتيب الافتراضي:** `is_mail_thread DESC, name ASC`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_fold_name`؛ `_check_model_name`؛ `_check_order`

**قواعد قاعدة البيانات:** `ir_model_obj_name_uniq` UNIQUE (model)

#### قيود النموذج — `ir.model.constraint`

- **الجدول:** `ir_model_constraint` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `model` → `ir.model`، `module` → `ir.module.module`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `ir_model_constraint_module_name_uniq` UNIQUE (name, module)

#### بيانات النموذج — `ir.model.data`

- **الجدول:** `ir_model_data` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `module, model, name`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `ir_model_data_name_nospaces` CHECK(name NOT LIKE '% %')؛ `ir_model_data_module_name_uniq_index` ؛ `ir_model_data_model_res_id_index` 

#### حقل — `ir.model.fields`

- **الجدول:** `ir_model_fields` — **الوحدات:** base, mail
- **يرث من:** base
- **الترتيب الافتراضي:** `name, id`

**المفاتيح الخارجية:** `relation_field_id` → `ir.model.fields`، `model_id` → `ir.model`، `related_field_id` → `ir.model.fields`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_currency_field`؛ `_check_depends`: Check whether all fields in dependencies are valid.؛ `_check_domain`؛ `_check_index`؛ `_check_name`؛ `_check_on_delete_required_m2o`؛ `_check_related`؛ `_check_relation`؛ `_check_relation_field`؛ `_check_relation_table`

**قواعد قاعدة البيانات:** `ir_model_fields_name_unique` UNIQUE(model, name)؛ `ir_model_fields_size_gt_zero` CHECK (size>=0)؛ `ir_model_fields_name_manual_field` CHECK (state != 'manual' OR name LIKE 'x\_%')

#### اختيار الحقول — `ir.model.fields.selection`

- **الجدول:** `ir_model_fields_selection` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `field_id` → `ir.model.fields`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `ir_model_fields_selection_selection_field_uniq` UNIQUE (field_id, value)

#### نموذج العلاقة — `ir.model.relation`

- **الجدول:** `ir_model_relation` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `model` → `ir.model`، `module` → `ir.module.module`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### التطبيق — `ir.module.module`

- **الجدول:** `ir_module_module` — **الوحدات:** account, base, base_import_module, base_install_request, gs_arabic
- **يرث من:** base
- **الترتيب الافتراضي:** `application desc,sequence,name`

**المفاتيح الخارجية:** `category_id` → `ir.module.category`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `ir_module_module_name_uniq` UNIQUE (name)

#### نتيجة تحليل الأداء — `ir.profile`

- **الجدول:** `ir_profile` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `session desc, id desc`

#### تسلسل — `ir.sequence`

- **الجدول:** `ir_sequence` — **الوحدات:** base, point_of_sale
- **يرث من:** base
- **الترتيب الافتراضي:** `name, id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### القائمة — `ir.ui.menu`

- **الجدول:** `ir_ui_menu` — **الوحدات:** base, gs_home, hr, hr_holidays_attendance, mail, web
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence,id`

**المفاتيح الخارجية:** `parent_id` → `ir.ui.menu`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### أداة العرض — `ir.ui.view`

- **الجدول:** `ir_ui_view` — **الوحدات:** base, base_import_module, gs_receipt_design, html_editor, mail, point_of_sale, portal, pos_self_order, web, web_hierarchy
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `priority,name,id`

**المفاتيح الخارجية:** `inherit_id` → `ir.ui.view`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_000_inheritance`؛ `_check_groups`

**قواعد قاعدة البيانات:** `ir_ui_view_inheritance_mode` CHECK (mode != 'extension' OR inherit_id IS NOT NULL)؛ `ir_ui_view_qweb_required_key` CHECK (type != 'qweb' OR key IS NOT NULL)؛ `ir_ui_view_model_type_inherit_id` 

#### طريقة عرض مخصصة — `ir.ui.view.custom`

- **الجدول:** `ir_ui_view_custom` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `create_date desc, id desc`

**المفاتيح الخارجية:** `ref_id` → `ir.ui.view`، `user_id` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `ir_ui_view_custom_user_id_ref_id` 

**قواعد الوصول للسجلات:** ir.ui.view_custom rule `[('user_id','=',user.id)]`

#### متتبع الرابط — `link.tracker`

- **الجدول:** `link_tracker` — **الوحدات:** link_tracker
- **يرث من:** utm.mixin, base
- **الترتيب الافتراضي:** `count DESC`

**المفاتيح الخارجية:** `campaign_id` → `utm.campaign`، `source_id` → `utm.source`، `medium_id` → `utm.medium`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_unicity`: Check that the link trackers are unique.

#### برنامج الولاء — `loyalty.program`

- **الجدول:** `loyalty_program` — **الوحدات:** gs_promotions, loyalty, pos_loyalty
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| الجمعة | `gs_fri` | boolean | نعم |  |  |
| من الساعة | `gs_hour_from` | float | نعم |  |  |
| إلى الساعة | `gs_hour_to` | float | نعم |  |  |
| في أيام وساعات محددة | `gs_hours` | boolean | نعم |  |  |
| الاثنين | `gs_mon` | boolean | نعم |  |  |
| السبت | `gs_sat` | boolean | نعم |  |  |
| الأحد | `gs_sun` | boolean | نعم |  |  |
| الخميس | `gs_thu` | boolean | نعم |  |  |
| الثلاثاء | `gs_tue` | boolean | نعم |  |  |
| الأربعاء | `gs_wed` | boolean | نعم |  |  |

**المفاتيح الخارجية:** `company_id` → `res.company`، `currency_id` → `res.currency`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_date_from_date_to`؛ `_check_pricelist_currency`؛ `_constrains_reward_ids`؛ `_gs_check_hours`

**قواعد قاعدة البيانات:** `loyalty_program_check_max_usage` CHECK (limit_usage = False OR max_usage > 0)؛ `loyalty_program_check_expire_after` CHECK (expire_after >= 0)

**قواعد الوصول للسجلات:** Loyalty program multi company rule `['\|', ('company_id', 'in', company_ids + [False]), ('company_id', 'parent_of', company_ids)]`

#### النشاط — `mail.activity`

- **الجدول:** `mail_activity` — **الوحدات:** calendar, hr, mail, phone_validation
- **يرث من:** base
- **الترتيب الافتراضي:** `date_deadline ASC, id ASC`

**المفاتيح الخارجية:** `res_model_id` → `ir.model`، `activity_type_id` → `mail.activity.type`، `activity_plan_id` → `mail.activity.plan`، `activity_template_id` → `mail.activity.plan.template`، `user_id` → `res.users`، `role_id` → `res.role`، `create_uid` → `res.users`، `write_uid` → `res.users`، `calendar_event_id` → `calendar.event`

**قواعد قاعدة البيانات:** `mail_activity_check_res_id_is_set_if_model` CHECK(             (COALESCE(res_model, '') <> '' AND (res_id IS NOT NULL AND res_id != 0)) OR             (COALESCE(res_model, '') = '' AND (res_id IS NULL OR res_id = 0))         )؛ `mail_activity_check_user_id_is_set_if_model` CHECK(             (COALESCE(res_model, '') <> '' OR user_id IS NOT NULL)         )؛ `mail_activity_unassigned_role_idx` 

**قواعد الوصول للسجلات:** read res_model `['\|', ('user_id', '=', user.id), ('res_access_read', '=', True)]`؛ mail.activity: write/unlink only (created or assigned) `['\|', ('user_id', '=', user.id), ('create_uid', '=', user.id)]`؛ write res_model `['\|',                  '&', ('res_model', '=', False), ('user_id', '=', user.id),                 ('res_access_write', `؛ create res_model `['\|',                  '&', ('res_model', '=', False), ('user_id', '=', user.id),                 ('res_access_create',`؛ unlink res_model `['\|',                  '&', ('res_model', '=', False), ('user_id', '=', user.id),                 ('res_access_unlink',`

#### خطة النشاط — `mail.activity.plan`

- **الجدول:** `mail_activity_plan` — **الوحدات:** hr, mail
- **يرث من:** base
- **الترتيب الافتراضي:** `id DESC`

**المفاتيح الخارجية:** `company_id` → `res.company`، `res_model_id` → `ir.model`، `create_uid` → `res.users`، `write_uid` → `res.users`، `department_id` → `hr.department`

**التحققات:** `_check_compatibility_with_model`: Check that when the model is updated to a model different from employee, there are no remaining specific values to employee.؛ `_check_res_model_compatibility_with_templates`

**قواعد الوصول للسجلات:** Manager can edit employee plan `[('res_model', '=', 'hr.employee')]`

#### نوع النشاط — `mail.activity.type`

- **الجدول:** `mail_activity_type` — **الوحدات:** calendar, hr_holidays, mail
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `suggested_next_type_id` → `mail.activity.type`، `default_user_id` → `res.users`، `default_role_id` → `res.role`، `write_uid` → `res.users`

**التحققات:** `_check_activity_type_res_model`

#### لقب البريد الإلكتروني — `mail.alias`

- **الجدول:** `mail_alias` — **الوحدات:** hr, mail
- **يرث من:** base
- **الترتيب الافتراضي:** `alias_model_id, alias_name`

**المفاتيح الخارجية:** `alias_domain_id` → `mail.alias.domain`، `alias_model_id` → `ir.model`، `alias_parent_model_id` → `ir.model`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_alias_defaults`؛ `_check_alias_domain_clash`: Within a given alias domain, aliases should not conflict with bounce or catchall email addresses, as emails should be unique for the gateway.؛ `_check_alias_domain_id_mc`: Check for invalid alias domains based on company configuration. When having a parent record and/or updating an existing record alias domain should match the one؛ `_check_alias_is_ascii`: The local-part ("display-name" <local-part@domain>) of an address only contains limited range of ascii characters. We DO NOT allow anything else than ASCII dot-

**قواعد قاعدة البيانات:** `mail_alias_name_domain_unique` 

#### نطاق البريد الإلكتروني — `mail.alias.domain`

- **الجدول:** `mail_alias_domain` — **الوحدات:** mail
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence ASC, id ASC`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_bounce_catchall_uniqueness`؛ `_check_name`: Should match a sanitized version of itself, otherwise raise to warn user (do not dynamically change it, would be confusing).

**قواعد قاعدة البيانات:** `mail_alias_domain_bounce_email_uniques` UNIQUE(bounce_alias, name)؛ `mail_alias_domain_catchall_email_uniques` UNIQUE(catchall_alias, name)

#### القائمة السوداء للبريد — `mail.blacklist`

- **الجدول:** `mail_blacklist` — **الوحدات:** mail
- **يرث من:** mail.thread, base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `mail_blacklist_unique_email` unique (email)

#### الردود الجاهزة — `mail.canned.response`

- **الجدول:** `mail_canned_response` — **الوحدات:** mail
- **يرث من:** base
- **الترتيب الافتراضي:** `id desc`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** Canned response: admin has all access on shared canned response `[('is_shared', '=', True)]`؛ Canned response: User read: own or in groups `['\|', ('create_uid', '=', user.id), ('group_ids', 'in', user.all_group_ids.ids)]`؛ Canned response: User write/unlink: own only `[('create_uid', '=', user.id)]`

#### Document Follower — `mail.followers`

- **الجدول:** `mail_followers` — **الوحدات:** mail, sms
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `partner_id` → `res.partner`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `mail_followers_mail_followers_res_partner_res_model_id_uniq` unique(res_model,res_id,partner_id)

#### بوابة البريد الإلكتروني المسموح بها — `mail.gateway.allowed`

- **الجدول:** `mail_gateway_allowed` — **الوحدات:** mail
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### ضيف — `mail.guest`

- **الجدول:** `mail_guest` — **الوحدات:** mail
- **يرث من:** avatar.mixin, bus.listener.mixin, base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `country_id` → `res.country`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### خادم ICE — `mail.ice.server`

- **الجدول:** `mail_ice_server` — **الوحدات:** mail
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### تخزين بيانات معاينة الرابط — `mail.link.preview`

- **الجدول:** `mail_link_preview` — **الوحدات:** mail
- **يرث من:** bus.listener.mixin, base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `mail_link_preview_unique_source_url` 

#### Outgoing Mail — `mail.mail`

- **الجدول:** `mail_mail` — **الوحدات:** mail
- **يرث من:** base
- **الترتيب الافتراضي:** `id desc`

**المفاتيح الخارجية:** `mail_message_id` → `mail.message`، `fetchmail_server_id` → `fetchmail.server`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_mail_server_id`

#### الرسالة — `mail.message`

- **الجدول:** `mail_message` — **الوحدات:** account, mail, portal, sms
- **يرث من:** bus.listener.mixin, base
- **الترتيب الافتراضي:** `id desc`

**المفاتيح الخارجية:** `parent_id` → `mail.message`، `record_alias_domain_id` → `mail.alias.domain`، `record_company_id` → `res.company`، `subtype_id` → `mail.message.subtype`، `mail_activity_type_id` → `mail.activity.type`، `author_id` → `res.partner`، `author_guest_id` → `mail.guest`، `mail_server_id` → `ir.mail_server`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `mail_message_model_res_id_idx` ؛ `mail_message_model_res_id_id_idx` 

**قواعد الوصول للسجلات:** read res_model `[('res_access_read', '=', True)]`؛ write res_model `[('res_access_write', '=', True)]`؛ create res_model `[('res_access_create', '=', True)]`؛ unlink res_model `[('res_access_unlink', '=', True)]`؛ write res_model `[('res_access_write', '=', True)]`؛ create res_model `[('res_access_create', '=', True)]`؛ unlink res_model `[('res_access_unlink', '=', True)]`

#### تعبير الرسالة — `mail.message.reaction`

- **الجدول:** `mail_message_reaction` — **الوحدات:** mail
- **يرث من:** base
- **الترتيب الافتراضي:** `id desc`

**المفاتيح الخارجية:** `message_id` → `mail.message`، `partner_id` → `res.partner`، `guest_id` → `mail.guest`

**قواعد قاعدة البيانات:** `mail_message_reaction_partner_unique` ؛ `mail_message_reaction_guest_unique` ؛ `mail_message_reaction_partner_or_guest_exists` CHECK((partner_id IS NOT NULL AND guest_id IS NULL) OR (partner_id IS NULL AND guest_id IS NOT NULL))

#### الرسالة المجدولة — `mail.message.schedule`

- **الجدول:** `mail_message_schedule` — **الوحدات:** mail
- **يرث من:** base
- **الترتيب الافتراضي:** `scheduled_datetime DESC, id DESC`

**المفاتيح الخارجية:** `mail_message_id` → `mail.message`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### Message Subtype — `mail.message.subtype`

- **الجدول:** `mail_message_subtype` — **الوحدات:** hr_holidays, mail
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `parent_id` → `mail.message.subtype`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** mail.message.subtype: portal/public: read public subtypes `[('internal', '=', False)]`

#### Message Notification — `mail.notification`

- **الجدول:** `mail_notification` — **الوحدات:** mail, sms
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `author_id` → `res.partner`، `mail_message_id` → `mail.message`، `mail_mail_id` → `mail.mail`، `res_partner_id` → `res.partner`

**قواعد قاعدة البيانات:** `mail_notification_notification_partner_required` CHECK(notification_type != 'inbox' OR res_partner_id IS NOT NULL)؛ `mail_notification_notification_partner_or_email_required` CHECK(notification_type != 'email' OR failure_type IS NOT NULL OR res_partner_id IS NOT NULL OR COALESCE(mail_email_address, '') != '')؛ `mail_notification_res_partner_id_is_read_notification__e5e0b7fb` ؛ `mail_notification_author_id_notification_status_failure` ؛ `mail_notification_unique_mail_message_id_res_partner_id_` 

**قواعد الوصول للسجلات:** mail.notifications: group_user: write its own entries `[('res_partner_id', '=', user.partner_id.id)]`؛ mail.notifications: group_portal: own entries `['\|', ('res_partner_id', '=', user.partner_id.id), ('author_id', '=', user.partner_id.id)]`

#### قالب البريد الإلكتروني — `mail.template`

- **الجدول:** `mail_template` — **الوحدات:** account, mail, pos_self_order
- **يرث من:** mail.render.mixin, template.reset.mixin, base, pos.load.mixin
- **الترتيب الافتراضي:** `user_id, name, id`

**المفاتيح الخارجية:** `model_id` → `ir.model`، `user_id` → `res.users`، `mail_server_id` → `ir.mail_server`، `ref_ir_act_window` → `ir.actions.act_window`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** Employees can only modify templates they have created or been assigned `['\|', ('create_uid', '=', user.id), ('user_id', '=', user.id)]`

#### مقادير الطبق — `mrp.bom`

- **الجدول:** `mrp_bom` — **الوحدات:** mrp, mrp_account, purchase_mrp
- **يرث من:** mail.thread, product.catalog.mixin, base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `product_tmpl_id` → `product.template`، `product_id` → `product.product`، `uom_id` → `uom.uom`، `picking_type_id` → `stock.picking.type`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_bom_cycle`؛ `_check_bom_lines`؛ `_check_valid_batch_size`؛ `check_kit_has_not_orderpoint`

**قواعد قاعدة البيانات:** `mrp_bom_qty_positive` check (product_qty > 0)

**قواعد الوصول للسجلات:** mrp_bom multi-company `[('company_id', 'in', company_ids + [False])]`

#### بند مقادير الطبق — `mrp.bom.line`

- **الجدول:** `mrp_bom_line` — **الوحدات:** mrp, purchase_mrp
- **يرث من:** product.catalog.line.mixin, base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `product_id` → `product.product`، `product_tmpl_id` → `product.template`، `company_id` → `res.company`، `uom_id` → `uom.uom`، `bom_id` → `mrp.bom`، `operation_id` → `mrp.routing.workcenter`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_bom_product_template_attribute_value_ids`

**قواعد قاعدة البيانات:** `mrp_bom_line_bom_qty_zero` CHECK (product_qty>=0)

**قواعد الوصول للسجلات:** mrp_bom_line multi-company `[('company_id', 'in', company_ids + [False])]`

#### أمر التحضير — `mrp.production`

- **الجدول:** `mrp_production` — **الوحدات:** mrp, mrp_account, purchase_mrp
- **يرث من:** mail.thread, mail.activity.mixin, product.catalog.mixin, base, res.currency.rate.consolidation.mixin
- **الترتيب الافتراضي:** `priority desc, date_start asc,id`

**المفاتيح الخارجية:** `product_id` → `product.product`، `production_group_id` → `mrp.production.group`، `uom_id` → `uom.uom`، `picking_type_id` → `stock.picking.type`، `location_src_id` → `stock.location`، `location_dest_id` → `stock.location`، `forecasted_location_id` → `stock.location`، `bom_id` → `mrp.bom`، `user_id` → `res.users`، `company_id` → `res.company`، `orderpoint_id` → `stock.warehouse.orderpoint`، `production_location_id` → `stock.location`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_byproducts`؛ `_check_date_finished_not_future`؛ `_check_lot_producing_ids`

**قواعد قاعدة البيانات:** `mrp_production_name_uniq` unique(name, company_id)؛ `mrp_production_qty_positive` check (product_qty > 0)

**قواعد الوصول للسجلات:** mrp_production multi-company `[('company_id', 'in', company_ids)]`

#### استخدام مركز العمل — `mrp.routing.workcenter`

- **الجدول:** `mrp_routing_workcenter` — **الوحدات:** mrp
- **يرث من:** mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `bom_id, sequence, id`

**المفاتيح الخارجية:** `workcenter_id` → `mrp.workcenter`، `bom_id` → `mrp.bom`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_no_cyclic_dependencies`

**قواعد الوصول للسجلات:** mrp_routing_workcenter multi-company `[('company_id', 'in', company_ids + [False])]`

#### أمر التفكيك — `mrp.unbuild`

- **الجدول:** `mrp_unbuild` — **الوحدات:** mrp
- **يرث من:** mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `id desc`

**المفاتيح الخارجية:** `product_id` → `product.product`، `company_id` → `res.company`، `uom_id` → `uom.uom`، `bom_id` → `mrp.bom`، `mo_id` → `mrp.production`، `location_id` → `stock.location`، `location_dest_id` → `stock.location`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `mrp_unbuild_qty_positive` check (product_qty > 0)

**قواعد الوصول للسجلات:** mrp_unbuild multi-company `[('company_id', 'in', company_ids)]`

#### مركز العمل — `mrp.workcenter`

- **الجدول:** `mrp_workcenter` — **الوحدات:** mrp, mrp_account
- **يرث من:** mail.thread, resource.mixin, base, analytic.mixin
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `resource_id` → `resource.resource`، `company_id` → `res.company`، `resource_calendar_id` → `resource.calendar`، `create_uid` → `res.users`، `write_uid` → `res.users`، `expense_account_id` → `account.account`

**التحققات:** `_check_alternative_workcenter`؛ `_check_analytic_distribution`

**قواعد قاعدة البيانات:** `mrp_workcenter_barcode_company_uniq` unique (barcode, company_id)

**قواعد الوصول للسجلات:** mrp_workcenter multi-company `[('company_id', 'in', company_ids + [False])]`

#### سجل إنتاجية مركز العمل — `mrp.workcenter.productivity`

- **الجدول:** `mrp_workcenter_productivity` — **الوحدات:** mrp, mrp_account
- **يرث من:** base
- **الترتيب الافتراضي:** `id desc`

**المفاتيح الخارجية:** `workcenter_id` → `mrp.workcenter`، `company_id` → `res.company`، `workorder_id` → `mrp.workorder`، `user_id` → `res.users`، `loss_id` → `mrp.workcenter.productivity.loss`، `create_uid` → `res.users`، `write_uid` → `res.users`، `account_move_line_id` → `account.move.line`

**التحققات:** `_check_open_time_ids`

**قواعد الوصول للسجلات:** mrp_workcenter_productivity multi-company `[('company_id', 'in', company_ids)]`

#### أمر العمل — `mrp.workorder`

- **الجدول:** `mrp_workorder` — **الوحدات:** mrp, mrp_account
- **يرث من:** mail.thread, mail.activity.mixin, product.catalog.mixin, base
- **الترتيب الافتراضي:** `date_start, sequence, id`

**المفاتيح الخارجية:** `workcenter_id` → `mrp.workcenter`، `production_id` → `mrp.production`، `leave_id` → `resource.calendar.leaves`، `operation_id` → `mrp.routing.workcenter`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_no_cyclic_dependencies`

**قواعد الوصول للسجلات:** mrp_workorder multi-company `[('company_id', 'in', company_ids)]`

#### تهيئة المتقدمين — `onboarding.onboarding`

- **الجدول:** `onboarding_onboarding` — **الوحدات:** onboarding
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence asc, id desc`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `onboarding_onboarding_route_name_uniq` UNIQUE (route_name)

#### خطة تمهيدية — `onboarding.onboarding.step`

- **الجدول:** `onboarding_onboarding_step` — **الوحدات:** account, onboarding
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence asc, id asc`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `check_step_on_onboarding_has_action`

#### مزود الدفع — `payment.provider`

- **الجدول:** `payment_provider` — **الوحدات:** account_payment, payment
- **يرث من:** base
- **الترتيب الافتراضي:** `module_state desc, is_published desc, sequence, name`

**المفاتيح الخارجية:** `company_id` → `res.company`، `redirect_form_view_id` → `ir.ui.view`، `inline_form_view_id` → `ir.ui.view`، `token_inline_form_view_id` → `ir.ui.view`، `express_checkout_form_view_id` → `ir.ui.view`، `module_id` → `ir.module.module`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_manual_capture_supported_by_payment_methods`

**قواعد الوصول للسجلات:** Access providers in own companies only `[('company_id', 'parent_of', company_ids)]`

#### القائمة السوداء لأرقام الهواتف — `phone.blacklist`

- **الجدول:** `phone_blacklist` — **الوحدات:** phone_validation
- **يرث من:** mail.thread, base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `phone_blacklist_unique_number` unique (number)

#### فئة نقدية — `pos.bill`

- **الجدول:** `pos_bill` — **الوحدات:** point_of_sale
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `value`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_value_not_zero`

#### مجموعة الأصناف — `pos.category`

- **الجدول:** `pos_category` — **الوحدات:** point_of_sale, pos_restaurant, pos_self_order
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `sequence, name`

**المفاتيح الخارجية:** `parent_id` → `pos.category`، `create_uid` → `res.users`، `write_uid` → `res.users`، `course_id` → `pos.course`

**التحققات:** `_check_category_recursion`؛ `_check_hour`

#### تهيئة نقطة البيع — `pos.config`

- **الجدول:** `pos_config` — **الوحدات:** gs_pos_kds, gs_pos_multicurrency, gs_receipt_design, point_of_sale, pos_hr, pos_loyalty, pos_online_payment, pos_online_payment_self_order, pos_restaurant, pos_self_order, pos_stock
- **يرث من:** pos.bus.mixin, pos.load.mixin, base, hr.mixin
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Change in Base Currency | `gs_change_in_base_currency` | boolean | نعم |  |  |
| Mixed Currencies per Order | `gs_mixed_currency` | boolean | نعم |  |  |
| تصميم الفاتورة | `gs_receipt_design_id` | many2one | نعم |  | → `gs.receipt.design` (set null) |

**المفاتيح الخارجية:** `journal_id` → `account.journal`، `closing_journal_id` → `account.journal`، `default_partner_id` → `res.partner`، `currency_id` → `res.currency`، `order_seq_id` → `ir.sequence`، `order_backend_seq_id` → `ir.sequence`، `order_line_seq_id` → `ir.sequence`، `device_seq_id` → `ir.sequence`، `pricelist_id` → `product.pricelist`، `company_id` → `res.company`، `group_pos_manager_id` → `res.groups`، `group_pos_user_id` → `res.groups`، `tip_product_id` → `product.product`، `default_fiscal_position_id` → `account.fiscal.position`، `default_preset_id` → `pos.preset`، `rounding_method` → `account.cash.rounding`، `fallback_nomenclature_id` → `barcode.nomenclature`، `create_uid` → `res.users`، `write_uid` → `res.users`، `picking_type_id` → `stock.picking.type`، `warehouse_id` → `stock.warehouse`، `route_id` → `stock.route`، `gs_receipt_design_id` → `gs.receipt.design`، `self_ordering_default_language_id` → `res.lang`، `self_ordering_default_user_id` → `res.users`، `self_order_online_payment_method_id` → `pos.payment.method`

**التحققات:** `_check_companies`؛ `_check_currencies`؛ `_check_default_user`؛ `_check_online_payment_methods`: Checks the journal currency with _get_online_payment_providers(..., error_if_invalid=True)؛ `_check_payment_method_ids_journal`؛ `_check_payment_methods`؛ `_check_pricelists`؛ `_check_rounding_method_strategy`؛ `_check_self_order_online_payment_method_id`؛ `_check_trusted_config_ids_currency`

**قواعد الوصول للسجلات:** Point Of Sale Config `[('company_id', 'in', company_ids)]`

#### مرحلة التقديم — `pos.course`

- **الجدول:** `pos_course` — **الوحدات:** pos_restaurant
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `sequence`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `pos_course_name_unique` unique (name)

#### التقرير اليومي لنقطة البيع — `pos.daily.sales.reports.wizard`

- **الجدول:** `pos_daily_sales_reports_wizard` (مؤقت، يُمسح آلياً) — **الوحدات:** point_of_sale, pos_hr
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `pos_session_id` → `pos.session`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### تقرير تفاصيل نقطة البيع — `pos.details.wizard`

- **الجدول:** `pos_details_wizard` (مؤقت، يُمسح آلياً) — **الوحدات:** point_of_sale
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### ملاحظة نقطة البيع — `pos.note`

- **الجدول:** `pos_note` — **الوحدات:** point_of_sale
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `sequence`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `pos_note_name_unique` unique (name)

#### طلب نقطة بيع — `pos.order`

- **الجدول:** `pos_order` — **الوحدات:** gs_access, gs_access_pos, gs_pos_delivery_api, gs_pos_multicurrency, gs_promotions, gs_receipt_design, point_of_sale, pos_hr, pos_loyalty, pos_mrp, pos_online_payment, pos_online_payment_self_order, pos_restaurant, pos_self_order, pos_stock
- **يرث من:** portal.mixin, pos.bus.mixin, pos.order.receipt, pos.load.mixin, mail.thread, base
- **الترتيب الافتراضي:** `date_order desc, name desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| عنوان التوصيل | `gs_delivery_address` | char | نعم |  |  |
| رقم الطلب في تطبيق التوصيل | `gs_external_ref` | char | نعم |  |  |
| النادل | `gs_waiter_name` | char | نعم |  |  |

**المفاتيح الخارجية:** `user_id` → `res.users`، `company_id` → `res.company`، `pricelist_id` → `product.pricelist`، `partner_id` → `res.partner`، `session_id` → `pos.session`، `config_id` → `pos.config`، `account_move` → `account.move`، `preset_id` → `pos.preset`، `sale_journal` → `account.journal`، `fiscal_position_id` → `account.fiscal.position`، `create_uid` → `res.users`، `write_uid` → `res.users`، `employee_id` → `hr.employee`، `table_id` → `restaurant.table`، `self_ordering_table_id` → `restaurant.table`

**قواعد قاعدة البيانات:** `pos_order_unique_uuid` unique (uuid)؛ `pos_order_gs_external_ref_unique` unique(gs_external_ref)

**قواعد الوصول للسجلات:** Point Of Sale Order `[('company_id', 'in', company_ids)]`؛ GOLDEN ERP scope: pos.order `user.gs_scope_domain('pos.order')`

#### بند طلب نقطة بيع — `pos.order.line`

- **الجدول:** `pos_order_line` — **الوحدات:** gs_restaurant, point_of_sale, pos_loyalty, pos_mrp, pos_restaurant, pos_self_order, pos_stock
- **يرث من:** pos.load.mixin, res.currency.rate.consolidation.mixin, base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `product_id` → `product.product`، `order_id` → `pos.order`، `refunded_orderline_id` → `pos.order.line`، `combo_parent_id` → `pos.order.line`، `combo_item_id` → `product.combo.item`، `create_uid` → `res.users`، `write_uid` → `res.users`، `reward_id` → `loyalty.reward`، `card_id` → `loyalty.card`، `course_id` → `restaurant.order.course`، `combo_id` → `product.combo`

**التحققات:** `_gs_check_refund_not_more_than_sold`: Odoo checks this only on the screen: a second register, an old copy of the screen or a repeated sending could return the same dish twice. The server refuses it 

**قواعد قاعدة البيانات:** `pos_order_line_unique_uuid` unique (uuid)

**قواعد الوصول للسجلات:** Point Of Sale Order Line `[('company_id', 'in', company_ids)]`

#### منشئ إيصالات طلبات نقاط البيع — `pos.order.receipt`

- **الجدول:** `pos_order_receipt` — **الوحدات:** gs_receipt_design, point_of_sale, pos_hr, pos_loyalty, pos_restaurant, pos_self_order, pos_stock
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

#### دفعة نقطة بيع — `pos.payment`

- **الجدول:** `pos_payment` — **الوحدات:** point_of_sale, pos_hr, pos_online_payment
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `id desc`

**المفاتيح الخارجية:** `pos_order_id` → `pos.order`، `foreign_currency_id` → `res.currency`، `payment_method_id` → `pos.payment.method`، `session_id` → `pos.session`، `company_id` → `res.company`، `account_move_id` → `account.move`، `create_uid` → `res.users`، `write_uid` → `res.users`، `employee_id` → `hr.employee`، `online_account_payment_id` → `account.payment`

**التحققات:** `_check_amount`؛ `_check_payment_method_id`

**قواعد قاعدة البيانات:** `pos_payment_unique_uuid` unique (uuid)

**قواعد الوصول للسجلات:** PoS Payment `[('company_id', 'in', company_ids)]`

#### طريقة دفع نقطة البيع — `pos.payment.method`

- **الجدول:** `pos_payment_method` — **الوحدات:** point_of_sale, pos_online_payment, pos_online_payment_self_order, pos_self_order
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `outstanding_account_id` → `account.account`، `receivable_account_id` → `account.account`، `journal_id` → `account.journal`، `account_bank_statement_id` → `account.bank.statement`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_cash_method_single_shop`؛ `_check_company_config`؛ `_check_currency_ids`؛ `_check_payment_method`؛ `_check_pos_config_online_payment`: Check that each POS config has at most one online payment method,؛ `_constraint_journal_payment_method_type`

**قواعد الوصول للسجلات:** PoS Payment Method `[('company_id', 'in', company_ids)]`

#### بند أمر التحضير في نقطة البيع — `pos.prep.line`

- **الجدول:** `pos_prep_line` — **الوحدات:** gs_pos_kds, point_of_sale, pos_self_order
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| منتهي | `gs_done` | boolean | نعم |  |  |

**المفاتيح الخارجية:** `prep_order_id` → `pos.prep.order`، `pos_order_line_id` → `pos.order.line`، `product_id` → `product.product`، `combo_parent_id` → `pos.prep.line`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### أمر التحضير في نقطة البيع — `pos.prep.order`

- **الجدول:** `pos_prep_order` — **الوحدات:** gs_pos_kds, gs_waiter, point_of_sale, pos_self_order
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| حالة المطبخ | `gs_state` | selection | نعم |  |  |
| آخر تغيير | `gs_state_date` | datetime | نعم |  |  |

**المفاتيح الخارجية:** `pos_order_id` → `pos.order`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### تمكن من تحميل مجموعة من خيارات التهيئة بسهولة — `pos.preset`

- **الجدول:** `pos_preset` — **الوحدات:** gs_pos_flow, point_of_sale, pos_online_payment_self_order, pos_restaurant, pos_self_order
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| نوع البيع | `gs_kind` | selection | نعم |  |  |

**المفاتيح الخارجية:** `pricelist_id` → `product.pricelist`، `fiscal_position_id` → `account.fiscal.position`، `service_fee_product_id` → `product.product`، `resource_calendar_id` → `resource.calendar`، `create_uid` → `res.users`، `write_uid` → `res.users`، `delivery_from_country_id` → `res.country`، `delivery_from_state_id` → `res.country.state`، `delivery_product_id` → `product.product`، `mail_template_id` → `mail.template`

**التحققات:** `_check_service_fee`؛ `_check_slots`

#### طابعة نقطة البيع — `pos.printer`

- **الجدول:** `pos_printer` — **الوحدات:** gs_pos_printer, point_of_sale
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| العنوان | `gs_address` | char | لا |  | محسوب `_compute_gs_address` |
| آخر فحص | `gs_checked_at` | datetime | نعم |  |  |
| نقاط البيع (طلبات المطبخ) | `gs_config_ids` | many2many | نعم |  | → `pos.config` |
| منفذ الطابعة | `gs_port` | integer | نعم |  |  |
| الحالة | `gs_state` | selection | نعم |  |  |
| نتيجة الفحص | `gs_state_message` | char | نعم |  |  |
| الطابعة الافتراضية في ويندوز | `gs_windows_default` | boolean | نعم |  |  |
| الطابعات المثبّتة على الخادم | `gs_windows_list` | text | لا |  | محسوب `_compute_gs_windows_list` |
| اسم الطابعة في ويندوز | `gs_windows_name` | char | نعم |  |  |
| Printer Type | `printer_type` | selection | نعم |  |  |

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_constrains_printer_ip`؛ `_gs_check_ip`

#### وردية الصندوق — `pos.session`

- **الجدول:** `pos_session` — **الوحدات:** gs_access, gs_access_pos, gs_pos_multicurrency, point_of_sale, pos_hr, pos_loyalty, pos_restaurant, pos_self_order, pos_stock
- **يرث من:** mail.thread, mail.activity.mixin, pos.bus.mixin, pos.load.mixin, base
- **الترتيب الافتراضي:** `id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| Cash Count per Currency | `gs_cash_count_ids` | one2many | نعم |  | → `gs.pos.session.cash.count` |

**المفاتيح الخارجية:** `config_id` → `pos.config`، `user_id` → `res.users`، `bank_statement_id` → `account.bank.statement`، `create_uid` → `res.users`، `write_uid` → `res.users`، `employee_id` → `hr.employee`

**التحققات:** `_check_pos_config`؛ `_check_start_date`

**قواعد الوصول للسجلات:** Point Of Sale Session `[('config_id.company_id', 'in', company_ids)]`؛ GOLDEN ERP scope: pos.session `user.gs_scope_domain('pos.session')`

#### سجل الخصوصية — `privacy.log`

- **الجدول:** `privacy_log` — **الوحدات:** privacy_lookup
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `user_id` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### خاصية الصنف — `product.attribute`

- **الجدول:** `product_attribute` — **الوحدات:** point_of_sale, product
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `product_attribute_check_multi_checkbox_no_variant` CHECK(display_type != 'multi' OR create_variant = 'no_variant')

#### قيمة الخاصية — `product.attribute.value`

- **الجدول:** `product_attribute_value` — **الوحدات:** product
- **يرث من:** base
- **الترتيب الافتراضي:** `attribute_id, sequence, id`

**المفاتيح الخارجية:** `attribute_id` → `product.attribute`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### مجموعة الأصناف — `product.category`

- **الجدول:** `product_category` — **الوحدات:** account, mrp_account, point_of_sale, pos_stock, product, purchase, stock, stock_account
- **يرث من:** mail.thread, base, pos.load.mixin
- **الترتيب الافتراضي:** `parent_path`

**المفاتيح الخارجية:** `parent_id` → `product.category`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`، `property_account_income_categ_id` → `account.account`، `property_account_expense_categ_id` → `account.account`، `property_stock_valuation_account_id` → `account.account`، `property_stock_journal` → `account.journal`، `property_price_difference_account_id` → `account.account`، `removal_strategy_id` → `product.removal`، `property_account_bills_to_receive_id` → `account.account`، `property_account_billed_not_received_id` → `account.account`، `property_stock_account_production_cost_id` → `account.account`

**التحققات:** `_check_company_id`

**قواعد الوصول للسجلات:** Product category multi-company rule `['\|', ('company_id', '=', False), ('company_id', 'parent_of', company_ids)]`

#### صنف يتكون من عدة عناصر — `product.combo`

- **الجدول:** `product_combo` — **الوحدات:** point_of_sale, product
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_combo_item_ids_no_duplicates`؛ `_check_combo_item_ids_not_empty`؛ `_check_company_id`؛ `_check_qty_free`؛ `_check_qty_max`؛ `_check_qty_max_greater_than_qty_free`

**قواعد الوصول للسجلات:** Product combo multi-company rule `['\|', ('company_id', '=', False), ('company_id', 'parent_of', company_ids)]`

#### صنف يتكون من عدة عناصر — `product.combo.item`

- **الجدول:** `product_combo_item` — **الوحدات:** point_of_sale, product
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `combo_id` → `product.combo`، `product_id` → `product.product`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_product_id_no_combo`

#### قائمة الأسعار — `product.pricelist`

- **الجدول:** `product_pricelist` — **الوحدات:** loyalty, point_of_sale, product
- **يرث من:** mail.thread, mail.activity.mixin, base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence, id, name`

**المفاتيح الخارجية:** `currency_id` → `res.currency`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** product pricelist company rule `['\|', ('company_id', 'parent_of', company_ids), ('company_id', '=', False)]`

#### قاعدة قائمة الأسعار — `product.pricelist.item`

- **الجدول:** `product_pricelist_item` — **الوحدات:** point_of_sale, product
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `applied_on, min_quantity desc, categ_id desc, id desc`

**المفاتيح الخارجية:** `pricelist_id` → `product.pricelist`، `company_id` → `res.company`، `currency_id` → `res.currency`، `categ_id` → `product.category`، `product_tmpl_id` → `product.template`، `product_id` → `product.product`، `uom_id` → `uom.uom`، `base_pricelist_id` → `product.pricelist`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_base_pricelist_id`؛ `_check_date_range`؛ `_check_margin`؛ `_check_pricelist_recursion`؛ `_check_product_consistency`

**قواعد الوصول للسجلات:** product pricelist item company rule `['\|', ('company_id', 'parent_of', company_ids), ('company_id', '=', False)]`

#### متغير الصنف — `product.product`

- **الجدول:** `product_product` — **الوحدات:** account, loyalty, mrp, mrp_account, point_of_sale, pos_hr, pos_loyalty, pos_self_order, product, purchase, purchase_requisition, purchase_stock, stock, stock_account
- **يرث من:** mail.thread, mail.activity.mixin, base, pos.load.mixin
- **الترتيب الافتراضي:** `default_code, name, id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| الربح | `gs_margin` | monetary | لا |  | محسوب `_compute_related` منقول `product_tmpl_id.gs_margin` |
| نسبة الربح % | `gs_margin_pct` | float | لا |  | محسوب `_compute_related` منقول `product_tmpl_id.gs_margin_pct` |
| تكلفة المقادير | `gs_recipe_cost` | monetary | لا |  | محسوب `_compute_related` منقول `product_tmpl_id.gs_recipe_cost` |
| مقادير الطبق | `gs_recipe_id` | many2one | لا |  | → `mrp.bom` محسوب `_compute_related` منقول `product_tmpl_id.gs_recipe_id` |

**المفاتيح الخارجية:** `product_tmpl_id` → `product.template`، `base_unit_id` → `product.base.unit`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_base_unit_count`؛ `_check_company_id`

**قواعد قاعدة البيانات:** `product_product_combination_unique` ؛ `product_product_is_favorite_index` 

#### استراتيجية الإزالة — `product.removal`

- **الجدول:** `product_removal` — **الوحدات:** pos_stock, stock
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### قائمة أسعار المورد — `product.supplierinfo`

- **الجدول:** `product_supplierinfo` — **الوحدات:** product, purchase, purchase_requisition, purchase_stock
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, min_qty DESC, price, id`

**المفاتيح الخارجية:** `partner_id` → `res.partner`، `uom_id` → `uom.uom`، `company_id` → `res.company`، `currency_id` → `res.currency`، `product_id` → `product.product`، `product_tmpl_id` → `product.template`، `create_uid` → `res.users`، `write_uid` → `res.users`، `purchase_requisition_line_id` → `purchase.requisition.line`

**التحققات:** `_check_dates`

**قواعد الوصول للسجلات:** product supplierinfo company rule `['\|', ('company_id', '=', False), ('company_id', 'parent_of', company_ids)]`

#### وسم الصنف — `product.tag`

- **الجدول:** `product_tag` — **الوحدات:** point_of_sale, pos_self_order, product
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `product_tag_name_uniq` unique (name)

#### الصنف — `product.template`

- **الجدول:** `product_template` — **الوحدات:** account, gs_access_pos, gs_pos_quick_code, gs_pos_recipes, loyalty, mrp, mrp_account, point_of_sale, pos_loyalty, pos_restaurant, pos_self_order, pos_stock, product, purchase, purchase_stock, stock, stock_account
- **يرث من:** mail.thread, mail.activity.mixin, image.mixin, base, pos.load.mixin
- **الترتيب الافتراضي:** `is_favorite desc, name`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| الربح | `gs_margin` | monetary | لا |  | محسوب `_compute_gs_recipe` |
| نسبة الربح % | `gs_margin_pct` | float | لا |  | محسوب `_compute_gs_recipe` |
| تكلفة المقادير | `gs_recipe_cost` | monetary | لا |  | محسوب `_compute_gs_recipe` |
| مقادير الطبق | `gs_recipe_id` | many2one | لا |  | → `mrp.bom` (set null) محسوب `_compute_gs_recipe` |

**المفاتيح الخارجية:** `categ_id` → `product.category`، `uom_id` → `uom.uom`، `company_id` → `res.company`، `base_unit_id` → `product.base.unit`، `create_uid` → `res.users`، `write_uid` → `res.users`، `property_account_income_id` → `account.account`، `property_account_expense_id` → `account.account`، `responsible_id` → `res.users`، `property_stock_production` → `stock.location`، `property_stock_inventory` → `stock.location`، `lot_sequence_id` → `ir.sequence`

**التحققات:** `_check_combo_ids_not_empty`؛ `_check_combo_inclusions`؛ `_check_sale_combo_ids`؛ `_check_uom_not_in_invoice`

**قواعد قاعدة البيانات:** `product_template_is_favorite_index` 

**قواعد الوصول للسجلات:** Product multi-company `['\|', ('company_id', 'parent_of', company_ids), ('company_id', '=', False)]`

#### بند خاصية قالب الصنف — `product.template.attribute.line`

- **الجدول:** `product_template_attribute_line` — **الوحدات:** point_of_sale, product
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence, attribute_id, id`

**المفاتيح الخارجية:** `product_tmpl_id` → `product.template`، `attribute_id` → `product.attribute`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_valid_values`

#### قيمة خاصية قالب الصنف — `product.template.attribute.value`

- **الجدول:** `product_template_attribute_value` — **الوحدات:** point_of_sale, product
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence, attribute_line_id, product_attribute_value_id, id`

**المفاتيح الخارجية:** `product_attribute_value_id` → `product.attribute.value`، `attribute_line_id` → `product.template.attribute.line`، `product_tmpl_id` → `product.template`، `attribute_id` → `product.attribute`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_valid_values`

**قواعد قاعدة البيانات:** `product_template_attribute_value_attribute_value_unique` unique(attribute_line_id, product_attribute_value_id)

#### رابط بين الأصناف ووحدات القياس الخاصة بها — `product.uom`

- **الجدول:** `product_uom` — **الوحدات:** mrp, point_of_sale, product
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `uom_id` → `uom.uom`، `product_id` → `product.product`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_barcode_uniqueness`: With GS1 nomenclature, products and packagings use the same pattern. Therefore, we need to ensure the uniqueness between products' barcodes and packagings' ones

**قواعد قاعدة البيانات:** `product_uom_barcode_uniq` unique(barcode)

#### قيمة الصنف — `product.value`

- **الجدول:** `product_value` — **الوحدات:** stock_account
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `product_id` → `product.product`، `lot_id` → `stock.lot`، `move_id` → `stock.move`، `company_id` → `res.company`، `user_id` → `res.users`، `account_move_id` → `account.move`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** Product Value multi-company `[('company_id','in', company_ids)]`

#### أمر شراء — `purchase.order`

- **الجدول:** `purchase_order` — **الوحدات:** gs_purchase, purchase, purchase_edi_ubl_bis3, purchase_mrp, purchase_requisition, purchase_requisition_stock, purchase_stock
- **يرث من:** portal.mixin, product.catalog.mixin, mail.thread, mail.activity.mixin, account.document.import.mixin, base
- **الترتيب الافتراضي:** `priority desc, id desc`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| المبلغ كتابةً | `gs_amount_words` | char | لا |  | محسوب `_compute_gs_totals` |
| إجمالي الخصم | `gs_total_discount` | monetary | لا |  | محسوب `_compute_gs_totals` |
| إجمالي الكميات | `gs_total_qty` | float | لا |  | محسوب `_compute_gs_totals` |

**المفاتيح الخارجية:** `partner_id` → `res.partner`، `dest_address_id` → `res.partner`، `currency_id` → `res.currency`، `fiscal_position_id` → `account.fiscal.position`، `payment_term_id` → `account.payment.term`، `incoterm_id` → `account.incoterms`، `user_id` → `res.users`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`، `requisition_id` → `purchase.requisition`، `picking_type_id` → `stock.picking.type`

**التحققات:** `_check_order_line_company_id`

**قواعد الوصول للسجلات:** Portal Purchase Orders `[('partner_id', 'child_of', [user.commercial_partner_id.id])]`؛ Purchase Order multi-company `[('company_id', 'in', company_ids)]`

#### تقرير الشراء — `purchase.report`

- **الجدول:** `purchase_report` — **الوحدات:** purchase, purchase_stock
- **يرث من:** base
- **الترتيب الافتراضي:** `date_order desc, price_total desc`

**المفاتيح الخارجية:** `product_id` → `product.product`، `partner_id` → `res.partner`، `uom_id` → `uom.uom`، `company_id` → `res.company`، `currency_id` → `res.currency`، `user_id` → `res.users`، `category_id` → `product.category`، `product_tmpl_id` → `product.template`، `country_id` → `res.country`، `fiscal_position_id` → `account.fiscal.position`، `commercial_partner_id` → `res.partner`، `order_id` → `purchase.order`، `picking_type_id` → `stock.warehouse`

**قواعد الوصول للسجلات:** Purchase Order Report multi-company `[('company_id', 'in', company_ids)]`

#### طلب الشراء — `purchase.requisition`

- **الجدول:** `purchase_requisition` — **الوحدات:** purchase_requisition, purchase_requisition_stock
- **يرث من:** mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `id desc`

**المفاتيح الخارجية:** `vendor_id` → `res.partner`، `user_id` → `res.users`، `company_id` → `res.company`، `currency_id` → `res.currency`، `create_uid` → `res.users`، `write_uid` → `res.users`، `warehouse_id` → `stock.warehouse`، `picking_type_id` → `stock.picking.type`

**التحققات:** `_check_dates`

**قواعد الوصول للسجلات:** Purchase Requisition multi-company `[('company_id', 'in', company_ids)]`

#### تهيئة تنسيق الورقة — `report.paperformat`

- **الجدول:** `report_paperformat` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_format_or_page`

#### تقرير طلبات نقطة البيع — `report.pos.order`

- **الجدول:** `report_pos_order` — **الوحدات:** point_of_sale, pos_hr
- **يرث من:** base
- **الترتيب الافتراضي:** `date desc, id desc`

**المفاتيح الخارجية:** `order_id` → `pos.order`، `partner_id` → `res.partner`، `product_id` → `product.product`، `product_tmpl_id` → `product.template`، `user_id` → `res.users`، `company_id` → `res.company`، `journal_id` → `account.journal`، `product_categ_id` → `product.category`، `pos_categ_id` → `pos.category`، `config_id` → `pos.config`، `pricelist_id` → `product.pricelist`، `session_id` → `pos.session`، `payment_method_id` → `pos.payment.method`، `preset_id` → `pos.preset`، `currency_id` → `res.currency`، `employee_id` → `hr.employee`

**قواعد الوصول للسجلات:** Point Of Sale Order Analysis multi-company `[('company_id', 'in', company_ids)]`

#### الشركة — `res.company`

- **الجدول:** `res_company` — **الوحدات:** account, account_edi_ubl_cii, barcodes, base, gs_access, gs_home, gs_payroll, hr, hr_attendance, hr_holidays, hr_holidays_attendance, hr_work_entry, mail, mrp, mrp_account, partner_autocomplete, payment, point_of_sale, pos_stock, product, purchase, purchase_stock, resource, sms, spreadsheet_account, stock, stock_account, stock_sms, web
- **يرث من:** format.address.mixin, format.vat.label.mixin, base, mail.thread, pos.load.mixin
- **الترتيب الافتراضي:** `sequence, name`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| حساب سلف الموظفين | `gs_advance_account_id` | many2one | نعم |  | → `account.account` (set null) |
| ساعات العمل اليومية | `gs_day_hours` | float | نعم |  |  |
| أيام الشهر لحساب اليومية | `gs_month_days` | integer | نعم |  |  |
| معامل الساعة الإضافية | `gs_overtime_factor` | float | نعم |  |  |
| يومية الرواتب | `gs_payroll_journal_id` | many2one | نعم |  | → `account.journal` (set null) |
| حساب الجزاءات (إيراد) | `gs_penalty_account_id` | many2one | نعم |  | → `account.account` (set null) |
| حساب مصروف الرواتب | `gs_salary_expense_account_id` | many2one | نعم |  | → `account.account` (set null) |
| حساب الرواتب المستحقة | `gs_salary_payable_account_id` | many2one | نعم |  | → `account.account` (set null) |
| تأمينات حصة الموظف % | `gs_si_employee_rate` | float | نعم |  |  |
| تأمينات حصة المنشأة % | `gs_si_employer_rate` | float | نعم |  |  |
| حساب مصروف التأمينات (حصة المنشأة) | `gs_si_expense_account_id` | many2one | نعم |  | → `account.account` (set null) |
| حساب التأمينات المستحقة | `gs_si_payable_account_id` | many2one | نعم |  | → `account.account` (set null) |
| نهاية الشريحة الأولى | `gs_tax_band1` | float | نعم |  |  |
| حد الإعفاء الشهري | `gs_tax_exempt` | float | نعم |  |  |
| حساب ضريبة المرتبات المستحقة | `gs_tax_payable_account_id` | many2one | نعم |  | → `account.account` (set null) |
| نسبة الشريحة الأولى % | `gs_tax_rate1` | float | نعم |  |  |
| نسبة ما زاد عليها % | `gs_tax_rate2` | float | نعم |  |  |

**المفاتيح الخارجية:** `parent_id` → `res.company`، `partner_id` → `res.partner`، `currency_id` → `res.currency`، `paperformat_id` → `report.paperformat`، `external_report_layout_id` → `ir.ui.view`، `create_uid` → `res.users`، `write_uid` → `res.users`، `nomenclature_id` → `barcode.nomenclature`، `resource_calendar_id` → `resource.calendar`، `alias_domain_id` → `mail.alias.domain`، `transfer_account_id` → `account.account`، `default_cash_difference_income_account_id` → `account.account`، `default_cash_difference_expense_account_id` → `account.account`، `account_journal_suspense_account_id` → `account.account`، `account_journal_early_pay_discount_gain_account_id` → `account.account`، `account_journal_early_pay_discount_loss_account_id` → `account.account`، `account_sale_tax_id` → `account.tax`، `account_purchase_tax_id` → `account.tax`، `account_purchase_receipt_fiscal_position_id` → `account.fiscal.position`، `currency_exchange_journal_id` → `account.journal`، `income_currency_exchange_account_id` → `account.account`، `expense_currency_exchange_account_id` → `account.account`، `incoterm_id` → `account.incoterms`، `batch_payment_sequence_id` → `ir.sequence`، `account_opening_move_id` → `account.move`، `account_default_pos_receivable_account_id` → `account.account`، `expense_accrual_account_id` → `account.account`، `revenue_accrual_account_id` → `account.account`، `automatic_entry_default_journal_id` → `account.journal`، `domestic_fiscal_position_id` → `account.fiscal.position`، `account_fiscal_country_id` → `res.country`، `tax_cash_basis_journal_id` → `account.journal`، `account_cash_basis_base_account_id` → `account.account`، `account_discount_income_allocation_id` → `account.account`، `account_discount_expense_allocation_id` → `account.account`، `price_difference_account_id` → `account.account`، `internal_transit_location_id` → `stock.location`، `stock_mail_confirmation_template_id` → `mail.template`، `account_production_wip_account_id` → `account.account`، `account_production_wip_overhead_account_id` → `account.account`

**التحققات:** `_check_active`؛ `_check_audit_trail_restriction`؛ `_check_country_change_holidays`؛ `_check_default_taxes_type`؛ `_check_fiscalyear_last_day`؛ `wrapper`؛ `validate_lock_dates`: This constrains makes it impossible to change the relevant lock dates if some open POS session would violate them. Without that, these POS sessions could not be

**قواعد قاعدة البيانات:** `res_company_name_uniq` unique (name)؛ `res_company_check_auto_check_out_specific_time_range` CHECK (NOT (auto_check_out = true AND auto_check_out_mode = 'specific_time') OR (auto_check_out_specific_time >= 0 AND auto_check_out_specific_time < 24))

**قواعد الوصول للسجلات:** company rule public `[('id','in', company_ids)]`

#### تهيئة الإعدادات — `res.config.settings`

- **الجدول:** `res_config_settings` (مؤقت، يُمسح آلياً) — **الوحدات:** account, account_payment, analytic, auth_signup, auth_totp_mail, base, base_geolocalize, base_setup, digest, google_address_autocomplete, google_gmail, gs_no_upgrade, gs_pos_multicurrency, gs_restaurant, hr, hr_attendance, hr_work_entry, iap, mail, microsoft_outlook, mrp, partner_autocomplete, payment, point_of_sale, portal, pos_hr, pos_online_payment_self_order, pos_restaurant, pos_self_order, pos_stock, product, purchase, purchase_stock, stock, stock_account, stock_sms, web, web_unsplash
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| أيام الشهر لحساب اليومية | `gs_month_days` | integer | لا |  | محسوب `_compute_related` منقول `company_id.gs_month_days` |
| طباعة التقارير (PDF) | `gs_pdf_state` | char | لا |  | محسوب `_compute_gs_pdf_state` |
| Change in Base Currency | `pos_gs_change_in_base_currency` | boolean | لا |  | محسوب `_compute_related` منقول `pos_config_id.gs_change_in_base_currency` |
| Mixed Currencies per Order | `pos_gs_mixed_currency` | boolean | لا |  | محسوب `_compute_related` منقول `pos_config_id.gs_mixed_currency` |

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`، `company_id` → `res.company`، `geoloc_provider_id` → `base.geo_provider`، `auth_signup_template_user_id` → `res.users`، `digest_id` → `digest.digest`، `pos_config_id` → `pos.config`، `pos_default_fiscal_position_id` → `account.fiscal.position`، `pos_pricelist_id` → `product.pricelist`، `pos_tip_product_id` → `product.product`

#### العملة — `res.currency`

- **الجدول:** `res_currency` — **الوحدات:** account, base, point_of_sale, product, spreadsheet
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `active desc, name`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_company_currency_stays_active`

**قواعد قاعدة البيانات:** `res_currency_unique_name` unique (name)؛ `res_currency_rounding_gt_zero` CHECK (rounding>0)

#### الجهاز — `res.device`

- **الجدول:** `res_device` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `last_activity desc`

**المفاتيح الخارجية:** `user_id` → `res.users`

**قواعد الوصول للسجلات:** Users can read only their own devices `[('user_id', '=', user.id)]`

#### مجموعات الوصول — `res.groups`

- **الجدول:** `res_groups` — **الوحدات:** account, analytic, base, bus, hr_attendance, hr_holidays, mail, mrp, point_of_sale, product, purchase, stock, stock_account, uom
- **يرث من:** base, bus.listener.mixin
- **الترتيب الافتراضي:** `privilege_id, sequence, name, id`

**المفاتيح الخارجية:** `privilege_id` → `res.groups.privilege`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_at_least_one_administrator`؛ `_check_disjoint_groups`؛ `_check_inherited_view_groups`؛ `_check_user_disjoint_groups`

**قواعد قاعدة البيانات:** `res_groups_check_api_key_duration` CHECK(api_key_duration >= 0)

#### امتياز — `res.groups.privilege`

- **الجدول:** `res_groups_privilege` — **الوحدات:** base
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, name, id`

**المفاتيح الخارجية:** `category_id` → `ir.module.category`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### اللغة — `res.lang`

- **الجدول:** `res_lang` — **الوحدات:** base, http_routing, point_of_sale, spreadsheet
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `active desc,name`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_active`؛ `_check_format`

**قواعد قاعدة البيانات:** `res_lang_name_uniq` unique(name)؛ `res_lang_code_uniq` unique(code)؛ `res_lang_url_code_uniq` unique(url_code)

#### جهة الاتصال — `res.partner`

- **الجدول:** `res_partner` — **الوحدات:** account, account_edi_ubl_cii, auth_signup, base, base_address_extended, base_geolocalize, bus, calendar, google_address_autocomplete, hr, hr_calendar, hr_holidays, loyalty, mail, partner_autocomplete, payment, phone_validation, point_of_sale, portal, pos_hr, pos_self_order, privacy_lookup, product, purchase, purchase_stock, stock, web
- **يرث من:** format.address.mixin, format.vat.label.mixin, avatar.mixin, properties.base.definition.mixin, base, bus.listener.mixin, mail.thread.blacklist, mail.activity.mixin, mail.thread.phone, pos.load.mixin
- **الترتيب الافتراضي:** `complete_name ASC, id DESC`

**المفاتيح الخارجية:** `parent_id` → `res.partner`، `user_id` → `res.users`، `state_id` → `res.country.state`، `country_id` → `res.country`، `industry_id` → `res.partner.industry`، `company_id` → `res.company`، `commercial_partner_id` → `res.partner`، `create_uid` → `res.users`، `write_uid` → `res.users`، `city_id` → `res.city`، `specific_property_product_pricelist` → `product.pricelist`، `property_account_payable_id` → `account.account`، `property_account_receivable_id` → `account.account`، `property_account_position_id` → `account.fiscal.position`، `property_payment_term_id` → `account.payment.term`، `property_supplier_payment_term_id` → `account.payment.term`، `invoice_template_pdf_report_id` → `ir.actions.report`، `property_outbound_payment_method_line_id` → `account.payment.method.line`، `property_inbound_payment_method_line_id` → `account.payment.method.line`، `property_stock_customer` → `stock.location`، `property_stock_supplier` → `stock.location`، `property_purchase_currency_id` → `res.currency`، `buyer_id` → `res.users`، `purchase_incoterm_id` → `account.incoterms`

**التحققات:** `_check_additional_identifiers`: Safety guard for paths that bypass `_clean_additional_identifiers`, so malformed values never reach the JSON.؛ `_check_barcode_prefix`؛ `_check_barcode_unicity`؛ `_check_identifier_combination`: A partner cannot combine an individual identifier (citizen number) with a company identifier (tax or enterprise number).؛ `_check_parent_id`؛ `_check_partner_company`: Check that for every partner which has a company, if there exists a company linked to that partner, the company_id set on the partner is that company؛ `_check_users_email`

**قواعد قاعدة البيانات:** `res_partner_check_name` CHECK( (type='contact' AND name IS NOT NULL) or (type!='contact') )؛ `res_partner_internal_active_idx` 

**قواعد الوصول للسجلات:** self user write access `[('id', '=', user.partner_id.id)]`؛ res_partner: portal/public: read access on my commercial partner `[('id', 'child_of', user.commercial_partner_id.id)]`؛ self user write access `[('id', '=', user.partner_id.id)]`؛ res.partner company `['\|', '\|', ('partner_share', '=', False), ('company_id', 'parent_of', company_ids), ('company_id', '=', False)]`

#### يُمثّل الدور في النظام الذي يُستخدم لتصنيف المستخدمين. لكل دور اسم فريد ويمكن ربطه بعدة مستخدمين. يمكن ذكر الأدوار في الرسائل لإعلام كافة المستخدمين المرتبطين. — `res.role`

- **الجدول:** `res_role` — **الوحدات:** mail
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `res_role_unique_name` 

#### الجلسة — `res.session`

- **الجدول:** `res_session` — **الوحدات:** base
- **يرث من:** res.device, base
- **الترتيب الافتراضي:** `last_activity desc`

**المفاتيح الخارجية:** `user_id` → `res.users`

**قواعد الوصول للسجلات:** Users can read only their own sessions `[('user_id', '=', user.id)]`

#### المستخدم — `res.users`

- **الجدول:** `res_users` — **الوحدات:** auth_passkey, auth_signup, auth_totp, auth_totp_mail, auth_totp_portal, base, base_import, base_setup, bus, calendar, digest, google_gmail, gs_access, gs_home, gs_waiter, hr, hr_attendance, hr_holidays, mail, mail_bot, microsoft_outlook, phone_validation, point_of_sale, resource, stock, web, web_tour, web_unsplash
- **يرث من:** base, bus.listener.mixin, mail.thread, mail.activity.mixin, pos.load.mixin
- **الترتيب الافتراضي:** `name, login`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| محاولات دخول فاشلة متتالية | `gs_failed_logins` | integer | نعم |  |  |
| المفضلة في الشاشة الرئيسية | `gs_home_favorites` | char | نعم |  |  |
| مقفل حتى | `gs_locked_until` | datetime | نعم |  |  |
| الأدوار السارية | `gs_role_ids` | many2many | لا |  | → `gs.role` محسوب `_compute_gs_role_ids` |
| Gs Session Salt | `gs_session_salt` | char | نعم |  |  |
| أدوار GOLDEN ERP | `gs_user_role_ids` | one2many | نعم |  | → `gs.user.role` |

**المفاتيح الخارجية:** `partner_id` → `res.partner`، `action_id` → `ir.actions.actions`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`، `primary_calendar_id` → `calendar.calendar`

**التحققات:** `_check_action_id`؛ `_check_at_least_one_administrator`؛ `_check_disjoint_groups`: We check that no users are both portal and users (same with public). This could typically happen because of implied groups.؛ `_check_email`؛ `_check_user_company`

**قواعد قاعدة البيانات:** `res_users_login_key` UNIQUE (login)؛ `res_users_notification_type` CHECK (notification_type = 'email' OR NOT share)

**قواعد الوصول للسجلات:** res_users all `[('id', '=', user.id)]`؛ self user write access `[('id', '=', user.id)]`؛ portal user access `[('commercial_partner_id', '=', user.commercial_partner_id.id)]`؛ user rule `['\|', ('share', '=', False), ('company_ids', 'in', company_ids)]`

#### إعدادات المستخدم — `res.users.settings`

- **الجدول:** `res_users_settings` — **الوحدات:** base, bus, calendar, mail, web
- **يرث من:** base, bus.listener.mixin, bus.sync.mixin
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `user_id` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `res_users_settings_unique_user_id` UNIQUE(user_id)

**قواعد الوصول للسجلات:** res.users.settings: access their own entries `[('user_id', '=', user.id)]`

#### فترة عمل المَورِد — `resource.calendar`

- **الجدول:** `resource_calendar` — **الوحدات:** hr, hr_holidays, hr_work_entry, resource
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `reference_calendar_id` → `resource.calendar`، `create_uid` → `res.users`، `write_uid` → `res.users`، `leave_accrual_plan_id` → `hr.leave.accrual.plan`

**التحققات:** `_check_company_id`؛ `_verify_hours`

**قواعد الوصول للسجلات:** resource.calendar.rule.multi.company `[             '\|', ('company_id', '=', False), ('company_id', 'in', company_ids)         ]`؛ resource.calendar.rule.multi.company.parents `[             '&', ('company_id', 'not in', company_ids), ('company_id', 'parent_of', company_ids)         ]`

#### تفاصيل إجازة المَورد — `resource.calendar.leaves`

- **الجدول:** `resource_calendar_leaves` — **الوحدات:** hr, hr_holidays, hr_holidays_attendance, hr_work_entry, resource
- **يرث من:** base
- **الترتيب الافتراضي:** `date_from`

**المفاتيح الخارجية:** `company_id` → `res.company`، `calendar_id` → `resource.calendar`، `resource_id` → `resource.resource`، `create_uid` → `res.users`، `write_uid` → `res.users`، `work_entry_type_id` → `hr.work.entry.type`، `holiday_id` → `hr.leave`

**التحققات:** `_check_compare_dates`: Forbid overlapping public holidays in the same company and calendar.؛ `check_dates`

**قواعد الوصول للسجلات:** resource.calendar.leaves: employee reads own or global `['\|', ('resource_id', '=', False), ('resource_id.user_id', 'in', [False, user.id])]`؛ resource.calendar.leaves: employee modifies own `[('resource_id', '!=', False), ('resource_id.user_id', 'in', [False, user.id])]`؛ resource.calendar.leaves: employee reads own or global `['\|', ('resource_id', '=', False), ('resource_id.user_id', 'in', [False, user.id])]`؛ resource.calendar.leaves: employee modifies own `[('resource_id', '!=', False), ('resource_id.user_id', 'in', [False, user.id])]`؛ resource.calendar.leaves: admin modifies global `[('resource_id', '=', False)]`؛ resource.calendar.leaves: multi-company rule `[('company_id', 'in', company_ids + [False])]`

#### المورد — `resource.resource`

- **الجدول:** `resource_resource` — **الوحدات:** hr, hr_holidays, hr_skills, resource, resource_mail
- **يرث من:** base
- **الترتيب الافتراضي:** `name`

**المفاتيح الخارجية:** `company_id` → `res.company`، `user_id` → `res.users`، `calendar_id` → `resource.calendar`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `resource_resource_check_time_efficiency` CHECK(time_efficiency>0)

**قواعد الوصول للسجلات:** resource.resource multi-company `[('company_id', 'in', company_ids + [False])]`

#### صالة المطعم — `restaurant.floor`

- **الجدول:** `restaurant_floor` — **الوحدات:** pos_restaurant, pos_self_order
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `sequence, name`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### طاولة المطعم — `restaurant.table`

- **الجدول:** `restaurant_table` — **الوحدات:** pos_restaurant, pos_self_order
- **يرث من:** pos.load.mixin, base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `floor_id` → `restaurant.floor`، `parent_id` → `restaurant.table`، `create_uid` → `res.users`، `write_uid` → `res.users`

#### الرسائل النصية القصيرة الصادرة — `sms.sms`

- **الجدول:** `sms_sms` — **الوحدات:** sms
- **يرث من:** base
- **الترتيب الافتراضي:** `id DESC`

**المفاتيح الخارجية:** `partner_id` → `res.partner`، `mail_message_id` → `mail.message`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `sms_sms_uuid_unique` unique(uuid)

#### قوالب الرسائل النصية القصيرة — `sms.template`

- **الجدول:** `sms_template` — **الوحدات:** sms
- **يرث من:** mail.render.mixin, template.reset.mixin, base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `model_id` → `ir.model`، `sidebar_action_id` → `ir.actions.act_window`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** SMS Template: stock manager CUD on stock picking templates `[('model_id.model', '=', 'stock.picking')]`

#### لوحة بيانات جداول البيانات — `spreadsheet.dashboard`

- **الجدول:** `spreadsheet_dashboard` — **الوحدات:** spreadsheet_dashboard
- **يرث من:** spreadsheet.mixin, base
- **الترتيب الافتراضي:** `sequence`

**المفاتيح الخارجية:** `dashboard_group_id` → `spreadsheet.dashboard.group`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_spreadsheet_data`

**قواعد الوصول للسجلات:** Spreadsheet dashboard: groups `[('group_ids', 'in', user.all_group_ids.ids)]`؛ Spreadsheet dashboard: users `[('allowed_user_ids', 'in', user.id)]`؛ Dashboard multi-company `[('company_ids', 'in', company_ids + [False])]`

#### Dashboard Favorite Filter — `spreadsheet.dashboard.favorite.filters`

- **الجدول:** `spreadsheet_dashboard_favorite_filters` — **الوحدات:** spreadsheet_dashboard
- **يرث من:** base
- **الترتيب الافتراضي:** `id asc`

**المفاتيح الخارجية:** `dashboard_id` → `spreadsheet.dashboard`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** Dashboard Favorite Filters: user `[('user_ids', 'in', [False,user.id])]`

#### مجموعات لوحات البيانات — `spreadsheet.dashboard.group`

- **الجدول:** `spreadsheet_dashboard_group` — **الوحدات:** spreadsheet_dashboard
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### نسخة من لوحة بيانات تمت مشاركتها — `spreadsheet.dashboard.share`

- **الجدول:** `spreadsheet_dashboard_share` — **الوحدات:** spreadsheet_dashboard
- **يرث من:** spreadsheet.mixin, base
- **الترتيب الافتراضي:** `create_date desc`

**المفاتيح الخارجية:** `dashboard_id` → `spreadsheet.dashboard`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_spreadsheet_data`

**قواعد الوصول للسجلات:** spreadsheet.dashboard.share: create uid `[('create_uid', '=', user.id)]`

#### موقع المخزون — `stock.location`

- **الجدول:** `stock_location` — **الوحدات:** stock, stock_account
- **يرث من:** base
- **الترتيب الافتراضي:** `complete_name, id`

**المفاتيح الخارجية:** `location_id` → `stock.location`، `company_id` → `res.company`، `removal_strategy_id` → `product.removal`، `warehouse_id` → `stock.warehouse`، `storage_category_id` → `stock.storage.category`، `create_uid` → `res.users`، `write_uid` → `res.users`، `valuation_account_id` → `account.account`

**التحققات:** `_check_replenish_location`؛ `_check_scrap_location`

**قواعد قاعدة البيانات:** `stock_location_barcode_company_uniq` unique (barcode,company_id)؛ `stock_location_inventory_freq_nonneg` check(cyclic_inventory_frequency >= 0)؛ `stock_location_parent_path_id_idx` 

**قواعد الوصول للسجلات:** Location multi-company `[('company_id', 'in', company_ids + [False])]`

#### رقم الدفعة/الرقم التسلسلي — `stock.lot`

- **الجدول:** `stock_lot` — **الوحدات:** mrp, purchase_stock, stock, stock_account
- **يرث من:** mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `name, id`

**المفاتيح الخارجية:** `product_id` → `product.product`، `company_id` → `res.company`، `location_id` → `stock.location`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_unique_lot`

**قواعد الوصول للسجلات:** Stock Production Lot multi-company `[('company_id', 'in', company_ids + [False])]`

#### حركة المخزون — `stock.move`

- **الجدول:** `stock_move` — **الوحدات:** mrp, mrp_account, pos_mrp, pos_stock, purchase_mrp, purchase_requisition_stock, purchase_stock, stock, stock_account
- **يرث من:** product.catalog.line.mixin, base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `product_id` → `product.product`، `company_id` → `res.company`، `uom_id` → `uom.uom`، `location_id` → `stock.location`، `location_dest_id` → `stock.location`، `forecasted_location_id` → `stock.location`، `partner_id` → `res.partner`، `picking_id` → `stock.picking`، `rule_id` → `stock.rule`، `picking_type_id` → `stock.picking.type`، `origin_returned_move_id` → `stock.move`، `restrict_partner_id` → `res.partner`، `warehouse_id` → `stock.warehouse`، `orderpoint_id` → `stock.warehouse.orderpoint`، `packaging_uom_id` → `uom.uom`، `create_uid` → `res.users`، `write_uid` → `res.users`، `created_production_id` → `mrp.production`، `production_id` → `mrp.production`، `raw_material_production_id` → `mrp.production`، `production_group_id` → `mrp.production.group`، `unbuild_id` → `mrp.unbuild`، `consume_unbuild_id` → `mrp.unbuild`، `operation_id` → `mrp.routing.workcenter`، `workorder_id` → `mrp.workorder`، `bom_line_id` → `mrp.bom.line`، `byproduct_id` → `mrp.bom.byproduct`، `account_move_id` → `account.move`، `purchase_line_id` → `purchase.order.line`

**التحققات:** `_check_negative_quantity`

**قواعد قاعدة البيانات:** `stock_move_product_location_index` 

**قواعد الوصول للسجلات:** stock_move multi-company `[('company_id', 'in', company_ids)]`

#### تحركات الصنف (بنود حركة المخزون) — `stock.move.line`

- **الجدول:** `stock_move_line` — **الوحدات:** mrp, stock, stock_account
- **يرث من:** base
- **الترتيب الافتراضي:** `result_package_id desc, id`

**المفاتيح الخارجية:** `picking_id` → `stock.picking`، `move_id` → `stock.move`، `company_id` → `res.company`، `product_id` → `product.product`، `uom_id` → `uom.uom`، `package_id` → `stock.package`، `lot_id` → `stock.lot`، `result_package_id` → `stock.package`، `package_history_id` → `stock.package.history`، `owner_id` → `res.partner`، `location_id` → `stock.location`، `location_dest_id` → `stock.location`، `create_uid` → `res.users`، `write_uid` → `res.users`، `workorder_id` → `mrp.workorder`، `production_id` → `mrp.production`

**التحققات:** `_check_lot_product`؛ `_check_positive_quantity`

**قواعد قاعدة البيانات:** `stock_move_line_free_reservation_index` 

**قواعد الوصول للسجلات:** stock_move_line multi-company `[('company_id', 'in', company_ids + [False])]`

#### الطرد — `stock.package`

- **الجدول:** `stock_package` — **الوحدات:** mrp, stock
- **يرث من:** base
- **الترتيب الافتراضي:** `name, id`

**المفاتيح الخارجية:** `package_type_id` → `stock.package.type`، `location_id` → `stock.location`، `company_id` → `res.company`، `parent_package_id` → `stock.package`، `package_dest_id` → `stock.package`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** stock_package multi-company `[('company_id', 'in', company_ids + [False])]`

#### نوع طرود المخزون — `stock.package.type`

- **الجدول:** `stock_package_type` — **الوحدات:** stock
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `sequence_id` → `ir.sequence`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `stock_package_type_barcode_uniq` unique(barcode)؛ `stock_package_type_positive_height` CHECK(height>=0.0)؛ `stock_package_type_positive_width` CHECK(width>=0.0)؛ `stock_package_type_positive_length` CHECK(packaging_length>=0.0)؛ `stock_package_type_positive_max_weight` CHECK(max_weight>=0.0)

#### الحركة المخزنية — `stock.picking`

- **الجدول:** `stock_picking` — **الوحدات:** gs_access, mrp, pos_stock, purchase_stock, stock, stock_account, stock_sms
- **يرث من:** mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `priority desc, scheduled_date asc, id desc`

**المفاتيح الخارجية:** `backorder_id` → `stock.picking`، `return_id` → `stock.picking`، `location_id` → `stock.location`، `location_dest_id` → `stock.location`، `picking_type_id` → `stock.picking.type`، `partner_id` → `res.partner`، `company_id` → `res.company`، `user_id` → `res.users`، `owner_id` → `res.partner`، `batch_id` → `stock.picking.batch`، `create_uid` → `res.users`، `write_uid` → `res.users`، `pos_session_id` → `pos.session`، `pos_order_id` → `pos.order`

**قواعد قاعدة البيانات:** `stock_picking_name_uniq` unique(name, company_id)

**قواعد الوصول للسجلات:** stock_picking multi-company `[('company_id', 'in', company_ids)]`؛ GOLDEN ERP scope: stock.picking `user.gs_scope_domain('stock.picking')`

#### تحويل مجمّع (دفعة) — `stock.picking.batch`

- **الجدول:** `stock_picking_batch` — **الوحدات:** stock
- **يرث من:** mail.thread, mail.activity.mixin, base
- **الترتيب الافتراضي:** `priority desc, name desc`

**المفاتيح الخارجية:** `user_id` → `res.users`، `company_id` → `res.company`، `picking_type_id` → `stock.picking.type`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** stock.picking.batch multi-company `[('company_id', 'in', company_ids)]`

#### نوع التجهيز — `stock.picking.type`

- **الجدول:** `stock_picking_type` — **الوحدات:** mrp, pos_stock, stock, stock_account
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `is_favorite desc, sequence, id`

**المفاتيح الخارجية:** `sequence_id` → `ir.sequence`، `default_location_src_id` → `stock.location`، `default_location_dest_id` → `stock.location`، `allocated_location_id` → `stock.location`، `return_picking_type_id` → `stock.picking.type`، `warehouse_id` → `stock.warehouse`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_active`؛ `wrapper`؛ `_check_default_location`

**قواعد الوصول للسجلات:** Stock Operation Type multi-company `[('company_id','in', company_ids)]`

#### قاعدة التخزين — `stock.putaway.rule`

- **الجدول:** `stock_putaway_rule` — **الوحدات:** stock
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence,product_id`

**المفاتيح الخارجية:** `product_id` → `product.product`، `category_id` → `product.category`، `location_in_id` → `stock.location`، `location_out_id` → `stock.location`، `company_id` → `res.company`، `storage_category_id` → `stock.storage.category`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد الوصول للسجلات:** Stock Operation Type multi-company `[('company_id','in', company_ids)]`

#### سجل الكميات — `stock.quant`

- **الجدول:** `stock_quant` — **الوحدات:** gs_access, mrp, stock, stock_account
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |
|---|---|---|---|---|---|
| عدّه | `gs_counted_by_id` | many2one | نعم |  | → `res.users` (set null) |

**المفاتيح الخارجية:** `product_id` → `product.product`، `company_id` → `res.company`، `location_id` → `stock.location`، `lot_id` → `stock.lot`، `package_id` → `stock.package`، `owner_id` → `res.partner`، `user_id` → `res.users`، `create_uid` → `res.users`، `write_uid` → `res.users`، `gs_counted_by_id` → `res.users`

**التحققات:** `_check_kits`؛ `check_location_id`؛ `check_lot_id`؛ `check_product_id`

**قواعد الوصول للسجلات:** stock_quant multi-company `[('company_id', 'in', company_ids + [False])]`

#### المرجع بين مستندات المخزون — `stock.reference`

- **الجدول:** `stock_reference` — **الوحدات:** mrp, pos_stock, purchase_stock, stock
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

#### مسار المخزون — `stock.route`

- **الجدول:** `stock_route` — **الوحدات:** mrp, purchase_stock, stock
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence`

**المفاتيح الخارجية:** `supplied_wh_id` → `stock.warehouse`، `supplier_wh_id` → `stock.warehouse`، `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_company_consistency`

**قواعد الوصول للسجلات:** stock_route multi-company `[('company_id', 'in', company_ids + [False])]`

#### قاعدة المخزون — `stock.rule`

- **الجدول:** `stock_rule` — **الوحدات:** mrp, pos_stock, purchase_mrp, purchase_requisition_stock, purchase_stock, stock
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `location_dest_id` → `stock.location`، `location_src_id` → `stock.location`، `route_id` → `stock.route`، `picking_type_id` → `stock.picking.type`، `partner_address_id` → `res.partner`، `warehouse_id` → `stock.warehouse`، `create_uid` → `res.users`، `write_uid` → `res.users`

**التحققات:** `_check_company_consistency`

**قواعد الوصول للسجلات:** product_pulled_flow multi-company `[('company_id', 'in', company_ids + [False])]`

#### فئة التخزين — `stock.storage.category`

- **الجدول:** `stock_storage_category` — **الوحدات:** stock
- **يرث من:** base
- **الترتيب الافتراضي:** `name`

**المفاتيح الخارجية:** `company_id` → `res.company`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `stock_storage_category_positive_max_weight` CHECK(max_weight >= 0)

**قواعد الوصول للسجلات:** stock_storage_category multi-company `[('company_id', 'in', company_ids + [False])]`

#### المخزن — `stock.warehouse`

- **الجدول:** `stock_warehouse` — **الوحدات:** mrp, pos_stock, purchase_stock, stock
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence,id`

**المفاتيح الخارجية:** `company_id` → `res.company`، `partner_id` → `res.partner`، `view_location_id` → `stock.location`، `lot_stock_id` → `stock.location`، `wh_input_stock_loc_id` → `stock.location`، `wh_qc_stock_loc_id` → `stock.location`، `wh_output_stock_loc_id` → `stock.location`، `wh_pack_stock_loc_id` → `stock.location`، `mto_pull_id` → `stock.rule`، `pick_type_id` → `stock.picking.type`، `pack_type_id` → `stock.picking.type`، `out_type_id` → `stock.picking.type`، `in_type_id` → `stock.picking.type`، `int_type_id` → `stock.picking.type`، `qc_type_id` → `stock.picking.type`، `store_type_id` → `stock.picking.type`، `xdock_type_id` → `stock.picking.type`، `reception_route_id` → `stock.route`، `delivery_route_id` → `stock.route`، `create_uid` → `res.users`، `write_uid` → `res.users`، `manufacture_pull_id` → `stock.rule`، `manufacture_mto_pull_id` → `stock.rule`، `pbm_mto_pull_id` → `stock.rule`، `sam_rule_id` → `stock.rule`، `manu_type_id` → `stock.picking.type`، `pbm_type_id` → `stock.picking.type`، `sam_type_id` → `stock.picking.type`، `pbm_route_id` → `stock.route`، `pbm_loc_id` → `stock.location`، `sam_loc_id` → `stock.location`، `pos_type_id` → `stock.picking.type`، `buy_pull_id` → `stock.rule`

**قواعد قاعدة البيانات:** `stock_warehouse_warehouse_name_uniq` unique(name, company_id)؛ `stock_warehouse_warehouse_code_uniq` unique(code, company_id)

**قواعد الوصول للسجلات:** Warehouse multi-company `[('company_id', 'in', company_ids)]`

#### وحدة قياس الصنف — `uom.uom`

- **الجدول:** `uom_uom` — **الوحدات:** account, account_edi_ubl_cii, point_of_sale, product, stock, uom
- **يرث من:** base, pos.load.mixin
- **الترتيب الافتراضي:** `sequence, relative_uom_id, id`

**المفاتيح الخارجية:** `relative_uom_id` → `uom.uom`، `create_uid` → `res.users`، `write_uid` → `res.users`، `package_type_id` → `stock.package.type`

**التحققات:** `_check_factor`

**قواعد قاعدة البيانات:** `uom_uom_factor_gt_zero` CHECK (relative_factor!=0)؛ `uom_uom_unece_code_unique` unique (unece_code)

#### حملة UTM — `utm.campaign`

- **الجدول:** `utm_campaign` — **الوحدات:** link_tracker, utm
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `user_id` → `res.users`، `stage_id` → `utm.stage`، `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `utm_campaign_unique_name` UNIQUE(name)

#### وسط UTM — `utm.medium`

- **الجدول:** `utm_medium` — **الوحدات:** utm
- **يرث من:** base
- **الترتيب الافتراضي:** `name`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `utm_medium_unique_name` UNIQUE(name)

#### مصدر UTM — `utm.source`

- **الجدول:** `utm_source` — **الوحدات:** utm
- **يرث من:** base
- **الترتيب الافتراضي:** `id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `utm_source_unique_name` UNIQUE(name)

#### الجولة — `web_tour.tour`

- **الجدول:** `web_tour_tour` — **الوحدات:** web_tour
- **يرث من:** base
- **الترتيب الافتراضي:** `sequence, name, id`

**المفاتيح الخارجية:** `create_uid` → `res.users`، `write_uid` → `res.users`

**قواعد قاعدة البيانات:** `web_tour_tour_uniq_name` unique(name)

## العمليات الآلية المجدولة

| العملية | على | كل | مفعّلة؟ |
|---|---|---|---|
| Attendance: Process daily time rules | `hr.attendance` | 1 days | نعم |
| Attendance: Process weekly time rules | `hr.attendance` | 1 days | نعم |
| Discuss: sync channel last interest | `discuss.channel` | 1 days | نعم |
| GOLDEN ERP: تفعيل وإنهاء الأدوار المؤقتة | `gs.user.role` | 1 days | نعم |
| GOLDEN ERP: تنبيه الوثائق قبل انتهائها | `hr.employee` | 1 days | نعم |
| Geolocalize Partners | `res.partner` | 9999 months | نعم |
| Mail: End polls | `mail.poll` | 1 days | نعم |
| Payment: Run Post-processing | `payment.transaction` | 1 days | لا |
| Payment: Run Processing | `payment.data` | 1 days | نعم |
| Resource: Clean up calendar attendances | `resource.calendar` | 1 months | نعم |
| Skills: Add an activity to employees with missing or expiring certifications | `hr.employee` | 1 days | نعم |
| Time Off: Generate Public Holidays | `resource.calendar.leaves` | 1 months | نعم |
| Time Off: Process daily time rules | `hr.leave` | 1 days | نعم |
| Time Off: Process weekly time rules | `hr.leave` | 1 days | نعم |
| أيام الإجازة المستحقة: يقوم بتحديث أيام الإجازة | `hr.leave.allocation` | 1 days | نعم |
| إجازة: إلغاء الإجازات غير الصالحة | `hr.leave` | 1 days | نعم |
| إرسال الفواتير تلقائياً | `account.move` | 1 days | نعم |
| إشعار: الإشعار بالرسائل المجدولة | `mail.message.schedule` | 1 hours | نعم |
| الأساس: التفريغ التلقائي للبيانات الداخلية | `ir.autovacuum` | 1 days | نعم |
| الأساس: حذف مستخدمي البوابة | `res.users.deletion` | 1 days | نعم |
| الإشعارات: حذف الإشعارات التي مضى عليها أكثر من 6 أشهر | `mail.notification` | 1 months | نعم |
| البريد: إرسال إشعارات الويب المنبثقة | `mail.push` | 1 days | نعم |
| البريد: خدمة جلب الرسائل | `fetchmail.server` | 5 minutes | لا |
| البريد: منظم قائمة انتظار البريد الإلكتروني | `mail.mail` | 1 hours | نعم |
| البريد: نشر الرسائل التي تمت جدولتها | `mail.scheduled.message` | 1 days | نعم |
| التقويم: التذكير بالفعالية | `calendar.alarm_manager` | 1 days | نعم |
| التوريد: تشغيل المجدوِل | `stock.rule` | 1 days | نعم |
| الحساب: قم بترحيل مسودات القيود عندما تكون خاصية auto_post مُمَكّنة ويكون تاريخ المحاسبة حتى اليوم | `account.move` | 1 days | نعم |
| الحضور: الكشف عن حالات الغياب للموظفين | `hr.attendance` | 4 hours | نعم |
| الحضور: تسجيل خروج الموظفين تلقائياً | `hr.attendance` | 4 hours | نعم |
| الرسائل النصية القصيرة: منظم قائمة انتظار الرسائل | `sms.sms` | 24 hours | نعم |
| المستخدمين: الإخطار في حال وجود مستخدمين غير مسجلين | `res.users` | 1 days | نعم |
| المناقشة: إلغاء كتم صوت عضو القناة | `discuss.channel.member` | 1 days | نعم |
| الموارد البشرية: تطبيق مغادرة الموظفين | `hr.employee.departure` | 1 days | نعم |
| الناشر: تحديث التنبيه | `publisher_warranty.contract` | 1 weeks | نعم |
| تذكير الشراء | `purchase.order` | 1 days | نعم |
| حساب المخزون: إقفال تقييم المخزون | `res.company` | 1 days | نعم |
| رسائل البريد الإلكتروني الموجزة | `digest.digest` | 1 days | نعم |
| موظف الموارد البشرية: إشعار بانتهاء العقد أو تصريح العمل | `hr.employee` | 1 days | نعم |
| موظف الموارد البشرية: تحديث النسخة الحالية | `hr.employee` | 1 days | نعم |
| نقاط البيع: إنهاء الإيقاف المؤقت المنتهي للأصناف | `pos.snooze` | 1 days | نعم |
| نقاط البيع: الفوترة التلقائية للطلبات | `pos.session` | 10 minutes | نعم |
| نقاط البيع: معالجة مهام الطلبات | `pos.order` | 5 minutes | نعم |

## الوحدات المثبتة

| الوحدة | الاسم | الوصف | تعتمد على |
|---|---|---|---|
| `gs_access` | GOLDEN ERP - Users, roles and permissions | Ready roles that can be copied and edited, a permission per operation and screen, role assignment per branch with an end date, UUIDv7 keys (batch 1 of the access system) | point_of_sale, account, hr, stock |
| `gs_access_payroll` | GOLDEN ERP - Payroll permissions | Payroll runs and salary advances in the permission catalog, two approvers for a payroll run, no deletion after approval (installs by itself with gs_access and gs_payroll) | gs_access, gs_payroll |
| `gs_access_pos` | GOLDEN ERP - Register permissions | Register rules checked on the server: allowed registers and floors per employee, discount ceiling per role and employee, price changes, cancelling or removing what the kitchen already received, superv | gs_access, pos_hr, pos_restaurant, gs_pos_recipes |
| `gs_accounting` | GOLDEN ERP - Accounting | Arabic accounting screen: chart of accounts, entries, general ledger, trial balance, profit and loss, balance sheet | account, gs_license |
| `gs_arabic` | GOLDEN ERP - Arabic wording | Clearer Arabic words on Odoo's buttons and screens (إلغاء instead of إهمال, طاولة instead of جدول ...) | base |
| `gs_devpanel` | GOLDEN ERP - Developer panel | For the system administrator: change any screen without programming (hide, show, rename fields and columns, add new fields), design receipts, invoices and reports, and the full developer mode; every c | base_setup, web, gs_home, gs_receipt_design |
| `gs_home` | GOLDEN ERP - Main screen | A main screen like classic Arabic ERPs: the systems as a tree on the side, each branch opening its real screen, favourites and recently opened screens | web, base_setup |
| `gs_hr` | GOLDEN ERP - Human Resources | The employee file as in the desktop HR systems (number, four-part name, hiring, grade, status, guarantor, qualifications, documents with expiry), Yemeni time-off types, permissions to leave or come la | hr, hr_holidays, gs_payroll, gs_access, gs_home |
| `gs_license` | GOLDEN ERP - License | License keys for the GOLDEN ERP modules (per database, expiry, number of registers) | base, web |
| `gs_no_upgrade` | GOLDEN ERP - Clean screens | Hides the paid Odoo apps and the settings that only ask for an upgrade | base |
| `gs_payroll` | GOLDEN ERP - Payroll (Yemen) | Monthly payroll: allowances, overtime, absences, advances, Yemeni salary tax and social insurance, accounting entries, payslips | hr, hr_attendance, account, gs_license |
| `gs_pos_delivery_api` | GOLDEN ERP - Delivery App API | Secure API for the delivery app: menu, new delivery orders straight to the register and kitchen, order status | pos_restaurant, gs_license, gs_pos_kds |
| `gs_pos_flow` | GOLDEN ERP - Register sale types | Each register and each cashier has a default sale type (dine in, takeaway, delivery); after a payment the register goes back to it: the tables for dine in, a new takeaway or delivery order otherwise | pos_restaurant, pos_hr, gs_license |
| `gs_pos_kds` | GOLDEN ERP - Kitchen Display | Kitchen screen (KDS): orders sent from the registers appear per station, new, preparing, ready | pos_restaurant, gs_license |
| `gs_pos_look` | GOLDEN ERP - Register look | A darker, cleaner register: food groups in one row at the top, smaller item tiles so more items fit, gold payment button | point_of_sale |
| `gs_pos_multicurrency` | GOLDEN ERP - POS Mixed Currency Cash | Pay one POS order in several currencies, give change in the base currency, and count the cash drawer per currency at closing. | point_of_sale, gs_license |
| `gs_pos_printer` | GOLDEN ERP - Network Kitchen Printers | Printers screen: kitchen and receipt printers on the network or installed in Windows, status check, test ticket, Arabic included | point_of_sale, gs_license |
| `gs_pos_quick_code` | GOLDEN ERP - Item numbers at the register | The cashier types an item's number (or 3*12 for three of item 12) and presses Enter instead of tapping it; items get numbers by category | point_of_sale |
| `gs_pos_recipes` | GOLDEN ERP - Recipes and Stock | Dish recipes that consume ingredients from stock on every sale, dish cost and margin | pos_mrp, gs_license |
| `gs_pos_reservation` | GOLDEN ERP - Table Reservations | Table reservations with calendar, no double booking, and reserved tables shown on the register's floor plan | pos_restaurant, gs_license |
| `gs_promotions` | GOLDEN ERP - Promotions | Odoo's offers, coupons and loyalty at the register, plus offers limited to days and hours (happy hour, e.g. every Thursday and Friday 15:00-18:00) | pos_loyalty, gs_access_pos |
| `gs_purchase` | GOLDEN ERP - Purchases | Purchases for the restaurant: vendors, purchase requests and vendor quotes, purchase orders, receiving into stock, purchase invoices and returns, vendor payments; stock, accounting and recipe costs fo | purchase_stock, purchase_requisition, stock_account, gs_access, gs_accounting, gs_home |
| `gs_receipt_design` | GOLDEN ERP - Receipt design | Design the thermal receipt from a screen with a live preview: 58/80 mm, text size, Arabic or English or both, and what is printed (table, note, unit, taxes, discount, service, waiter, cashier ...) | pos_restaurant, pos_hr, pos_loyalty, gs_license |
| `gs_reports` | GOLDEN ERP - Reports | The reports of every system as in the desktop systems: account ledger, debt aging, stock balances, item card, sales by item / day / cashier / payment, purchases by item and supplier, payroll sheet, HR | gs_accounting, stock_account, point_of_sale, purchase, gs_payroll, gs_hr, gs_home, gs_license |
| `gs_restaurant` | GOLDEN ERP - Restaurant | Ready restaurant point of sale: halls and tables, Arabic menu, YER with SAR/USD cash, staff levels | pos_restaurant, pos_hr, gs_pos_multicurrency, gs_accounting, gs_pos_printer, gs_receipt_design, gs_pos_recipes, gs_pos_kds, gs_payroll, gs_pos_delivery_api |
| `gs_waiter` | GOLDEN ERP - Waiter App | Waiters' phones: pair once with a code, then work with the employee PIN; orders reach the kitchen as from the register, and the waiter is told when they are ready | pos_restaurant, pos_hr, gs_access, gs_pos_kds |
| `account` | الفوترة | الفواتير والمدفوعات | base_setup, onboarding, product, analytic, portal, digest |
| `hr` | الموظفون | توحيد وإدارة بيانات الموظفين مركزيًا | auth_signup, base_setup, digest, phone_validation, resource_mail, web_hierarchy |
| `hr_attendance` | الحضور | Track employee attendance | hr, hr_work_entry, barcodes, base_geolocalize |
| `hr_holidays` | الإجازات | Allocate time off and follow leave requests | hr_work_entry, hr_calendar, resource |
| `mrp` | التصنيع | Manufacturing Orders & BOMs | product, stock, resource |
| `point_of_sale` | نقطة البيع | إدارة عمليات البيع والدفع في المتاجر والمطاعم بكل سلاسة. | resource, product, account, barcodes_gs1_nomenclature, html_editor, digest, phone_validation, google_address_autocomplete, base_report_wkhtmltox, iot_webserial |
| `pos_hr` | POS - HR | Link module between Point of Sale and HR | point_of_sale, hr |
| `pos_loyalty` | Point of Sale - Coupons & Loyalty | Use Coupons, Gift Cards and Loyalty programs in Point of Sale | loyalty, point_of_sale |
| `pos_mrp` | pos_mrp | Link module between Point of Sale and Mrp | pos_stock, mrp |
| `pos_restaurant` | مطعم | Restaurant extensions for the Point of Sale | point_of_sale |
| `purchase` | الشراء | Purchase orders, tenders and agreements | account |
| `purchase_stock` | Purchase Stock | Purchase Orders, Receipts, Vendor Bills for Stock | stock_account, purchase |
| `stock` | المخزون | إدارة المخزون والعمليات اللوجستية | product, barcodes_gs1_nomenclature, digest |
| `stock_account` | المحاسبة لنظام إدارة المستودعات (WMS) | Inventory, Logistic, Valuation, Accounting | stock, account |
