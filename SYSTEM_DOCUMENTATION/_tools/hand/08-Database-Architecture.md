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
