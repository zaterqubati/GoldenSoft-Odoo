# الأخطاء والنواقص المكتشفة — Issues and Gaps


هذا الفصل يجمع ما اكتُشف أثناء التوثيق وأثناء التدقيق الشامل السابق (31 ديسمبر 2026).

## ما أُصلح

| الخطورة | الملاحظة | الإصلاح |
|---|---|---|
| متوسطة (مالية) | الخادم كان يقبل إرجاع أكثر من الكمية المباعة، وOdoo يمنعه على الشاشة فقط | `gs_restaurant/models/pos_order_line.py` يرفضه برسالة «لا يمكن إرجاع أكثر من الكمية المباعة» |

## ما لم يُصلح بعد ويحتاج قراراً

| الخطورة | الملاحظة | الحالة |
|---|---|---|
| عالية (محاسبية) | تقييم المخزون «دوري»: لا قيد تكلفة مبيعات مع كل بيع، فالأرباح في القيود لا تخصم تكلفة المقادير | جزئية: التكلفة والربح يظهران في تقرير «المبيعات حسب الصنف» لا في القيود. يحتاج قرار التحويل إلى «فوري» مع المحاسب |
| متوسطة | البيع ممكن حين تنفد المقادير، فيصبح الرصيد سالباً | سلوك Odoo الافتراضي. لا يوجد تنبيه نفاد للمشرف |
| منخفضة | «Your logo» في شاشة فتح الكاشير إذا لم يُرفع شعار الشركة | إعداد |
| منخفضة | 10 قوائم تقنية لمدير النظام فقط بأسماء إنجليزية جزئياً (IAP، RTC، ICE، GIF) | لا يراها الموظفون |
| منخفضة (واجهة) | في شاشة الكاشير يظهر صنفا «بطاقة الهدايا» و«زيادة رصيد المحفظة الإلكترونية» (من برامج الولاء في Odoo) بين الأطباق عند عرض كل المجموعات | يُخفيان بإلغاء «متاح في نقطة البيع» لهما إن لم تُستخدم بطاقات الهدايا |
| منخفضة (واجهة) | أزرار تحت الطلب في الكاشير بأسماء مقطوعة («العـ...»، «م...») لضيق المساحة | تحسين مقترح: تصغير الخط أو أيقونات |
| منخفضة (عربية) | نص مربع رقم الصنف يظهر مقلوب الترتيب: «Enter (3*12) رقم الصنف ثم» لاختلاط العربية بالإنجليزية | تحسين مقترح في `gs_pos_quick_code` |
| ملاحظة | شركة الاختبار بلا ضريبة قيمة مضافة، فاختُبرت الضريبة على صفر | يُعاد الفحص عند إضافة ضريبة |

## وظائف لم يمكن التحقق منها في نسخة الاختبار

- الطباعة على طابعاتك الحرارية الحقيقية. استُخدمت طابعات وهمية تستقبل الطباعة فعلاً، و«Microsoft Print to PDF» في ويندوز.
- أجهزة الدفع بالبطاقة.
- تطبيق توصيل حقيقي، إذ اختُبرت الواجهة البرمجية باختبارات الوحدات فقط.
- الضغط الكبير من عشرات الكاشيرات معاً.
- إقفال سنة مالية كامل، إذ اختُبر تاريخ الإقفال فقط.
- اعتماد الرواتب وترحيلها في جولة التوثيق، لأن التوثيق لا يعتمد ولا يرحّل. هذه الوظائف تغطيها اختبارات الوحدات.


## نصوص إنجليزية ما زالت ظاهرة في الشاشات

عناصر مرقمة في صور الشاشات نصها إنجليزي (ترجمة Odoo الناقصة غالباً). العمود الثاني يذكر الأنظمة التي ظهرت فيها.

| النص | الأنظمة |
|---|---|
| الرسم البياني View | الإجازات، الإنتاج، الحضور، الفوترة، المخزون، المشتريات، نقطة البيع |
| محور View | الإجازات، الإنتاج، الحضور، الفوترة، المخزون، المشتريات، نقطة البيع |
| القائمة View | الإجازات، الإنتاج، التقويم، الحضور، المخزون، نقطة البيع |
| التقويم View | الإجازات، التقويم، الحضور، نقطة البيع |
| تنزيل xlsx | الإجازات، الحضور، المخزون |
| Active | الصلاحيات، الموظفون |
| النشاط View | الإجازات، التقويم |
| رابط URL | الإعدادات، لوحات المتابعة |
| 0 ساعة في Dec | الموظفون |
| Check In/Out | الحضور |
| Create API Key | الإعدادات |
| Create Read-only API Key | الإعدادات |
| Cron | الإعدادات |
| FROM Filtering? | الإعدادات |
| File Name | الموظفون |
| Fixed | الإعدادات |
| Inactive تم التأكيد تمت دعوته | الإعدادات |
| Last Activity | الإعدادات |
| Light | الإعدادات |
| Logs | الحضور |
| New Request | الإجازات |
| Not defined Time Off | الموظفون |
| Path (or glob pattern) | الإعدادات |
| Reminded | الموظفون |
| SSL/TLS? | الإعدادات |
| Set الموقع | التقويم |
| Test | الإعدادات |
| URI | الإعدادات |
| ePoS | نقطة البيع |
| استخدم المتتابعات لكل date_range | الإعدادات |
| الاسم المستعار Catchall | الإعدادات |
| القيمة الافتراضية (تنسيق JSON) | الإعدادات |
| الوارد أولاً يخرج أولاً (FIFO) | المخزون |
| خادم IMAP | الإعدادات |
| خادم SMTP | الإعدادات |
| خادم SMTP? | الإعدادات |
| كانبان View | المخزون |
| معرف GIF من Tenor | الإعدادات |
| منفذ SMTP? | الإعدادات |
| نوع MIME | الإعدادات |
| نوع MIME الصورة | الإعدادات |

## نسبة التغطية

- الشاشات في القوائم: **339**، صُوّرت منها **311** (92%). والبقية (28) قوائم تفتح الشاشة نفسها المصوّرة في موضع آخر، فكل الشاشات المختلفة مصوّرة. وفي **30** قائمة فارغة لم يُفتح سجل (حقولها موثقة من تعريف الشاشة).
- الصور الفعلية: **519**، وعليها **5051** عنصراً مرقماً، شُرح منها **4746** (94%).
- الحقول الموثقة في جداول الشاشات: **10107**، منها **2753** لها نص مساعدة مكتوب في الكود (27%). لبقية الحقول شُرح النوع والإلزام والمصدر وطريقة الإدخال والمكان من الكود، دون مثال مكتوب لكل حقل.
- الأزرار الموثقة: **1729**. شُرح عمل **1440** منها بالعربية (83%)، و**175** منها معها ملاحظة المطور من الكود نفسه. والباقي مذكور باسمه والإجراء البرمجي الذي ينفذه.
- النماذج (الجداول) الموثقة: **263**، منها **45** من وحداتنا.
- حقول مخزنة في وحداتنا بلا نص مساعدة في الكود: **378** (قائمتها في الملحق أدناه).

### ملحق: حقول وحداتنا بلا نص مساعدة

`gs.account.report.report_type`، `gs.account.report.date_from`، `gs.account.report.date_to`، `gs.account.report.posted_only`، `gs.account.report.hide_zero`، `gs.account.report.partner_id`، `gs.account.report.account_kind`، `gs.account.report.statement_currency_id`، `gs.account.report.line.report_id`، `gs.account.report.line.line_type`، `gs.account.report.line.account_id`، `gs.account.report.line.code`، `gs.account.report.line.date`، `gs.account.report.line.move_line_id`، `gs.account.report.line.line_currency_id`، `gs.account.report.line.amount_currency`، `gs.account.report.line.opening`، `gs.account.report.line.debit`، `gs.account.report.line.credit`، `gs.account.report.line.closing`، `gs.account.report.line.amount`، `gs.approval.gs_uuid`، `gs.approval.res_model`، `gs.approval.res_id`، `gs.approval.document`، `gs.approval.record_name`، `gs.approval.step`، `gs.approval.requested_by_id`، `gs.approval.approved_by_id`، `gs.approval.approved_at`، `gs.approval.amount`، `gs.audit.log.gs_uuid`، `gs.audit.log.occurred_at`، `gs.audit.log.user_id`، `gs.audit.log.login`، `gs.audit.log.module`، `gs.audit.log.model`، `gs.audit.log.screen`، `gs.audit.log.res_id`، `gs.audit.log.record_name`، `gs.audit.log.action`، `gs.audit.log.old_values`، `gs.audit.log.new_values`، `gs.audit.log.detail`، `gs.audit.log.is_sensitive`، `gs.audit.log.source`، `gs.audit.log.ip`، `gs.audit.log.user_agent`، `gs.audit.log.session_hash`، `gs.audit.log.prev_hash`، `gs.audit.log.hash`، `gs.audit.rule.model_id`، `gs.audit.rule.model`، `gs.audit.rule.log_create`، `gs.audit.rule.log_write`، `gs.audit.rule.log_unlink`، `gs.audit.rule.is_sensitive`، `gs.delivery.settings.config_id`، `gs.delivery.settings.token`، `gs.dev.field.wizard.screen_id`، `gs.dev.field.wizard.label`، `gs.dev.field.wizard.ttype`، `gs.dev.field.wizard.relation_id`، `gs.dev.field.wizard.after_line_id`، `gs.dev.field.wizard.help_text`، `gs.dev.screen.model_id`، `gs.dev.screen.model`، `gs.dev.screen.view_type`، `gs.dev.screen.base_view_id`، `gs.dev.screen.custom_view_id`، `gs.dev.screen.line.screen_id`، `gs.dev.screen.line.field_name`، `gs.dev.screen.line.original_label`، `gs.dev.screen.line.label`، `gs.dev.screen.line.hidden`، `gs.dev.screen.line.required`، `gs.dev.screen.line.readonly`، `gs.dev.screen.line.added`، `gs.dev.screen.line.anchor_field`، `gs.effective.permission.user_id`، `gs.effective.permission.role_id`، `gs.effective.permission.permission_id`، `gs.effective.permission.unit`، `gs.effective.permission.operation`، `gs.effective.permission.scope`، `gs.effective.permission.valid_until`، `gs.hr.appraisal.employee_id`، `gs.hr.appraisal.department_id`، `gs.hr.appraisal.date`، `gs.hr.appraisal.period_from`، `gs.hr.appraisal.period_to`، `gs.hr.appraisal.evaluator_id`، `gs.hr.appraisal.total`، `gs.hr.appraisal.grade`، `gs.hr.appraisal.strengths`، `gs.hr.appraisal.improvements`، `gs.hr.appraisal.recommendation`، `gs.hr.appraisal.criterion.weight`، `gs.hr.appraisal.line.appraisal_id`، `gs.hr.appraisal.line.criterion_id`، `gs.hr.appraisal.line.weight`، `gs.hr.appraisal.line.score`، `gs.hr.custody.employee_id`، `gs.hr.custody.product_id`، `gs.hr.custody.serial`، `gs.hr.custody.quantity`، `gs.hr.custody.value`، `gs.hr.custody.date_delivered`، `gs.hr.custody.date_returned`، `gs.hr.custody.violation_id`، `gs.hr.document.employee_id`، `gs.hr.document.doc_type`، `gs.hr.document.number`، `gs.hr.document.issuer`، `gs.hr.document.date_issue`، `gs.hr.document.date_expiry`، `gs.hr.document.file`، `gs.hr.document.file_name`، `gs.hr.document.reminded`، `gs.hr.permission.employee_id`، `gs.hr.permission.department_id`، `gs.hr.permission.date`، `gs.hr.permission.kind`، `gs.hr.permission.hour_from`، `gs.hr.permission.hour_to`، `gs.hr.permission.hours`، `gs.hr.permission.reason`، `gs.hr.permission.approved_by`، `gs.hr.qualification.employee_id`، `gs.hr.qualification.kind`، `gs.hr.qualification.institution`، `gs.hr.qualification.specialty`، `gs.hr.qualification.grade`، `gs.hr.qualification.date_from`، `gs.hr.qualification.date_to`، `gs.hr.settlement.employee_id`، `gs.hr.settlement.department_id`، `gs.hr.settlement.hire_date`، `gs.hr.settlement.last_day`، `gs.hr.settlement.reason`، `gs.hr.settlement.notice_given`، `gs.hr.settlement.notice_days`، `gs.hr.settlement.wage_base`، `gs.hr.settlement.monthly_wage`، `gs.hr.settlement.daily_wage`، `gs.hr.settlement.service_days`، `gs.hr.settlement.service_years`، `gs.hr.settlement.service_text`، `gs.hr.settlement.insured`، `gs.hr.settlement.gratuity`، `gs.hr.settlement.leave_days`، `gs.hr.settlement.leave_pay`، `gs.hr.settlement.salary_days`، `gs.hr.settlement.salary_pay`، `gs.hr.settlement.notice_pay`، `gs.hr.settlement.other_due`، `gs.hr.settlement.advance_due`، `gs.hr.settlement.custody_due`، `gs.hr.settlement.penalty_due`، `gs.hr.settlement.notice_deduction`، `gs.hr.settlement.other_deduction`، `gs.hr.settlement.total_due`، `gs.hr.settlement.total_deduction`، `gs.hr.settlement.net`، `gs.hr.settlement.approved_by`، `gs.hr.settlement.move_id`، `gs.hr.settlement.payment_journal_id`، `gs.hr.settlement.payment_move_id`، `gs.hr.training.kind`، `gs.hr.training.trainer`، `gs.hr.training.place`، `gs.hr.training.date_from`، `gs.hr.training.date_to`، `gs.hr.training.hours`، `gs.hr.training.cost`، `gs.hr.training.topics`، `gs.hr.training.trainee_count`، `gs.hr.training.passed_count`، `gs.hr.training.line.training_id`، `gs.hr.training.line.employee_id`، `gs.hr.training.line.date_from`، `gs.hr.training.line.attendance`، `gs.hr.training.line.score`، `gs.hr.training.line.result`، `gs.hr.training.line.certificate`، `gs.hr.training.line.certificate_name`، `gs.hr.violation.employee_id`، `gs.hr.violation.date`، `gs.hr.violation.type_id`، `gs.hr.violation.description`، `gs.hr.violation.penalty_kind`، `gs.hr.violation.penalty_value`، `gs.hr.violation.amount`، `gs.hr.violation.payslip_id`، `gs.hr.violation.approved_by`، `gs.hr.violation.type.penalty_kind`، `gs.license.wizard.db_uuid`، `gs.license.wizard.company_name`، `gs.license.wizard.request_code`، `gs.license.wizard.key`، `gs.payslip.run_id`، `gs.payslip.employee_id`، `gs.payslip.date_from`، `gs.payslip.date_to`، `gs.payslip.basic`، `gs.payslip.allowances`، `gs.payslip.worked_days`، `gs.payslip.absence_days`، `gs.payslip.overtime_hours`، `gs.payslip.bonus`، `gs.payslip.penalty`، `gs.payslip.absence_deduction`، `gs.payslip.overtime_amount`، `gs.payslip.gross`، `gs.payslip.si_base`، `gs.payslip.si_employee`، `gs.payslip.si_employer`، `gs.payslip.taxable`، `gs.payslip.tax`، `gs.payslip.advance_deduction`، `gs.payslip.total_deductions`، `gs.payslip.net`، `gs.payslip.move_id`، `gs.payslip.advance.payslip_id`، `gs.payslip.advance.advance_id`، `gs.payslip.advance.amount`، `gs.payslip.run.date_from`، `gs.payslip.run.date_to`، `gs.payslip.run.payment_journal_id`، `gs.payslip.run.payment_move_id`، `gs.permission.gs_uuid`، `gs.permission.code`، `gs.permission.unit`، `gs.permission.model_id`، `gs.permission.model`، `gs.permission.operation`، `gs.permission.is_sensitive`، `gs.permission.description`، `gs.pos.authorization.session_id`، `gs.pos.authorization.order_uuid`، `gs.pos.authorization.action`، `gs.pos.authorization.value`، `gs.pos.authorization.supervisor_id`، `gs.pos.authorization.expires_at`، `gs.pos.authorization.used_at`، `gs.pos.event.gs_uuid`، `gs.pos.event.session_id`، `gs.pos.event.config_id`، `gs.pos.event.order_uuid`، `gs.pos.event.order_ref`، `gs.pos.event.action`، `gs.pos.event.employee_id`، `gs.pos.event.supervisor_id`، `gs.pos.event.user_id`، `gs.pos.event.product_id`، `gs.pos.event.value_before`، `gs.pos.event.value_after`، `gs.pos.event.detail`، `gs.pos.session.cash.count.session_id`، `gs.pos.session.cash.count.currency_id`، `gs.pos.session.cash.count.expected_amount`، `gs.pos.session.cash.count.counted_amount`، `gs.pos.session.cash.count.difference`، `gs.pos.session.cash.count.counted_in_company_currency`، `gs.receipt.design.paper`، `gs.receipt.design.size`، `gs.receipt.design.language`، `gs.receipt.design.logo_size`، `gs.receipt.design.top_text`، `gs.receipt.design.price_note`، `gs.receipt.design.footer_text`، `gs.receipt.design.show_logo`، `gs.receipt.design.show_company`، `gs.receipt.design.show_phone`، `gs.receipt.design.show_vat`، `gs.receipt.design.show_type`، `gs.receipt.design.show_payment`، `gs.receipt.design.show_number`، `gs.receipt.design.show_number_bottom`، `gs.receipt.design.show_queue`، `gs.receipt.design.show_date`، `gs.receipt.design.show_table`، `gs.receipt.design.show_guests`، `gs.receipt.design.show_note`، `gs.receipt.design.show_unit`، `gs.receipt.design.show_price`، `gs.receipt.design.show_taxes`، `gs.receipt.design.show_count`، `gs.receipt.design.show_discount`، `gs.receipt.design.show_service`، `gs.receipt.design.show_paid`، `gs.receipt.design.show_waiter`، `gs.receipt.design.show_cashier`، `gs.receipt.design.show_customer`، `gs.receipt.design.show_zero`، `gs.receipt.design.show_borders`، `gs.report.report_type`، `gs.report.date_from`، `gs.report.date_to`، `gs.report.account_id`، `gs.report.account_kind`، `gs.report.warehouse_id`، `gs.report.categ_id`، `gs.report.product_id`، `gs.report.pos_config_id`، `gs.report.partner_id`، `gs.report.department_id`، `gs.report.posted_only`، `gs.report.hide_zero`، `gs.report.line.report_id`، `gs.report.line.line_type`، `gs.report.line.date`، `gs.report.line.code`، `gs.report.line.ref`، `gs.report.line.group_name`، `gs.report.line.partner_name`، `gs.report.line.uom`، `gs.report.line.count`، `gs.report.line.qty_in`، `gs.report.line.qty_out`، `gs.report.line.qty`، `gs.report.line.price`، `gs.report.line.percent`، `gs.report.line.amt1`، `gs.report.line.amt2`، `gs.report.line.amt3`، `gs.report.line.amt4`، `gs.report.line.amt5`، `gs.report.line.res_model`، `gs.report.line.res_id`، `gs.role.gs_uuid`، `gs.role.code`، `gs.role.description`، `gs.role.copied_from_id`، `gs.role.default_scope`، `gs.role.group_id`، `gs.role.access_ids`، `gs.role.pos_max_discount`، `gs.role.pos_can_change_price`، `gs.role.pos_can_cancel_sent`، `gs.role.pos_can_remove_sent`، `gs.role.permission.role_id`، `gs.role.permission.permission_id`، `gs.salary.advance.employee_id`، `gs.salary.advance.date`، `gs.salary.advance.amount`، `gs.salary.advance.installments`، `gs.salary.advance.installment`، `gs.salary.advance.deducted`، `gs.salary.advance.remaining`، `gs.salary.advance.payment_journal_id`، `gs.salary.advance.move_id`، `gs.sod.policy.gs_uuid`، `gs.sod.policy.document`، `gs.sod.policy.rule`، `gs.table.reservation.phone`، `gs.table.reservation.partner_id`، `gs.table.reservation.date_start`، `gs.table.reservation.duration`، `gs.table.reservation.date_end`، `gs.table.reservation.guests`، `gs.table.reservation.floor_id`، `gs.table.reservation.table_id`، `gs.user.role.gs_uuid`، `gs.user.role.user_id`، `gs.user.role.role_id`، `gs.user.role.valid_from`، `gs.user.role.valid_until`، `gs.user.role.granted_by_id`، `gs.user.role.granted_at`، `gs.uuid.mixin.gs_uuid`، `gs.waiter.device.config_id`، `gs.waiter.device.user_id`، `gs.waiter.device.pair_code`، `gs.waiter.device.pair_until`، `gs.waiter.device.token_hash`، `gs.waiter.device.paired_at`، `gs.waiter.device.last_seen`
