# الموارد البشرية والرواتب — Human Resources and Payroll

الموارد البشرية مبنية على `hr` و`hr_attendance` و`hr_holidays` في Odoo، ويضيف إليها `gs_hr` ملف الموظف وشؤونه، و`gs_payroll` الرواتب اليمنية، و`gs_access_payroll` صلاحيات الرواتب.

## ملف الموظف (`gs_hr`)

- **البيانات الأساسية:** رقم الموظف، والاسم الرباعي، وتاريخ التعيين، والدرجة، والحالة الوظيفية، والكفيل.
- **المؤهلات والوثائق:** المؤهلات، والوثائق بتاريخ انتهاء. يعدّ ملف الموظف الوثائق المنتهية أو القريبة من الانتهاء، وتُنشئ عملية مجدولة نشاط تذكير قبل حلول تاريخ الانتهاء.
- **بيانات الراتب:** الأساسي والبدلات، والقسم والوظيفة.
- **الكاشير:** الرقم السري، ونوع البيع الافتراضي (`gs_pos_flow`)، ودوره في الكاشير (`gs_access_pos`).

## السجلات اليومية

| السجل | الحالات | الأثر |
|---|---|---|
| الإجازات (أنواع يمنية) | من `hr_holidays`: طلب ← اعتماد | تُخصم من الرصيد وتظهر في ملخص الموظف |
| الأذونات (خروج أو تأخير) | مسودة ← بانتظار الاعتماد ← معتمد أو مرفوض | ساعات الأذونات في ملخص الموظف |
| العهد | لدى الموظف ← مستلمة، أو مفقودة أو تالفة | تظهر في المخالصة قبل نهاية الخدمة |
| المخالفات والجزاءات | مسودة ← بانتظار الاعتماد ← معتمد ← خُصم في الراتب | الجزاء المعتمد يُخصم في الراتب |
| الحضور والانصراف | من `hr_attendance` | أيام الحضور والإضافي تُسحب إلى قسيمة الراتب |

## الرواتب (`gs_payroll`)

**قسيمة الراتب** لكل موظف شهرياً:
- **المستحق:** الأساسي، والبدلات، والإضافي، والمكافآت.
- **الاستقطاعات:** الغياب، وأقساط السلف، والجزاءات، والتأمينات الاجتماعية (حصة الموظف)، وضريبة الدخل على الرواتب بالشرائح اليمنية.
- **وعاء الضريبة:** يُحسب بعد خصم التأمينات.

**دورة كشف الرواتب الشهري (المسير):**

1. «إنشاء القسائم» (`action_generate`): قسيمة لكل موظف نشط له راتب، غير موجودة في الكشف.
2. «سحب الحضور» (`action_fetch_attendance`): أيام الحضور وساعات الإضافي من تطبيق الحضور للفترة.
3. المراجعة والتعديل في القسائم.
4. **الاعتماد:** الكشف يُعتمد من معتمدَين غير المُعِدّ (سياسة «كشوف الرواتب الشهرية» الافتراضية في `gs_access`). ولا يُحذف الكشف بعد اعتماده.
5. **الترحيل** (`action_post`): قيد محاسبي بالمصروف مقابل صافي الرواتب والضريبة والتأمينات والسلف والجزاءات.
6. **الصرف** (`action_pay`): مدين الرواتب المستحقة، دائن الصندوق أو البنك.
7. **الطباعة:** قسائم الرواتب وكشف الرواتب.

**السلف:**
- **الحالات:** مسودة ← مصروفة ← مسددة.
- **الصرف:** يُنشئ قيداً (مدين سلف الموظفين، دائن النقدية).
- **السداد:** القسط الشهري يُخصم من الراتب، ولا يزيد على المتبقي.

## نهاية الخدمة والتدريب والتقييم

- **المخالصة ونهاية الخدمة** وفق قانون العمل اليمني 5/1995:
  - **الحالات:** مسودة ← معتمدة ← مرحّلة ← مصروفة، أو ملغاة.
  - **المستحق:**
    - مكافأة نهاية الخدمة: راتب شهر على الأقل عن كل سنة على آخر أجر، وجزء السنة بنسبته. تُحسب لغير المؤمَّن عليه (م 120)، أما المؤمَّن عليه فيأخذها من التأمينات ما لم تمنحها الشركة أيضاً.
    - بدل الإنذار: 30 يوماً للأجر الشهري (م 38)، ويدفعه الطرف الذي أنهى العقد دون إنذار.
    - تعويض الفصل التعسفي: حتى ستة أشهر (م 39).
    - الإجازة السنوية غير المستخدمة، وأيام الشهر الأخير غير المدفوعة.
  - **الخصم:** السلف المتبقية، والعهد غير المستلمة، والجزاءات المعتمدة غير المخصومة.
- **الدورات التدريبية:** مخططة ← قيد التنفيذ ← منتهية، أو ملغاة. ولها حضور وشهادات.
- **تقييم الأداء:** ببنود تقييم. الحالات: مسودة ← معتمد.


## الشاشات (60)


## الإجازات / الإدارة

<a id="s389"></a>

### 5.1 الإجازات — Time Off

- **المسار:** الإجازات / الإدارة / الإجازات
- **Path:** Time Off / Management / Time Off
- **البيانات:** الإجازات (`hr.leave`، الجدول `hr_leave`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,kanban,form,calendar,activity
- **الهدف (من نص المساعدة في الشاشة):** إليكم لوحة بيانات الإجازات.                                طريقة رائعة لمتابعة إجازات الموظف السنوية والإجازات المرضية وحالة الموافقة.
- **تعرض فقط:** السجلات التي تحقق الشرط `[('employee_id.company_id', 'in', allowed_company_ids)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / الموظف (ع)؛ الإجازات / الموظف (تإ)؛ الإجازات / الموظف (ح)؛ الإجازات / المسؤول: إدارة كافة الطلبات (عتإح)؛ مسؤول الإجازات (ع)؛ مسؤول الإجازات (تإ)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids)]` فقط
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الموظفون / شؤون الموظفين

> لا توجد سجلات في هذه القائمة في نسخة الاختبار (يعرض Odoo بيانات مثال غير قابلة للفتح)، فلم تُلتقط صورة لسجل. حقول السجل موثقة أدناه من تعريف الشاشة.

![الإجازات: قائمة السجلات](images/m389_1.jpg)

*الصورة: الإجازات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | إجازة جماعية جديدة | زر |  |
| 3 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 4 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 5 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 6 | نوع الوقت | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نوع الوقت» (hr.work.entry.type) |
| 7 | تاريخ البدء | عمود | تاريخ ووقت؛ يُحسب آلياً (_compute_date_from_to) ويُحفظ |
| 8 | تاريخ الانتهاء | عمود | تاريخ ووقت؛ يُحسب آلياً (_compute_date_from_to) ويُحفظ |
| 9 | المدة | عمود | نص قصير؛ يُحسب آلياً (_compute_duration_display) ولا يُحفظ |
| 10 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: بانتظار الموافقة، تم الرفض، الموافقة الثانية، تمت الموافقة، تم الإلغاء |
| 11 | Activity Exception Decoration | عمود | قائمة اختيارات ثابتة؛ يُحسب آلياً (_compute_activity_exception_type) ولا يُحفظ؛ الخيارات: Alert، Error؛ نوع النشاط المستثنى في السجل. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| User | User | `user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users)؛ منقول آلياً من employee_id.user_id | لا يُدخل (للعرض فقط) |  يظهر بشرط | اسم المستخدم المرتبط بالمورد لإدارة وصوله. |
| Status | Status | `state` | قائمة اختيارات ثابتة | اختياري | بانتظار الموافقة | الخيارات: بانتظار الموافقة، تم الرفض، الموافقة الثانية، تمت الموافقة، تم الإلغاء | يُختار من القائمة المنسدلة |  يظهر بشرط |  |
| Dashboard Warning Message | Dashboard Warning Message | `dashboard_warning_message` | نص قصير | اختياري |  | يُحسب آلياً (_compute_dashboard_warning_message) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Work Entry Type Increases Duration | Work Entry Type Increases Duration | `work_entry_type_increases_duration` | نص قصير | اختياري |  | يُحسب آلياً (_compute_work_entry_type_increases_duration) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| Time Type | Time Type | `work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | إجازة مرضية | من «نوع الوقت» (hr.work.entry.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| Request Start Date | Request Start Date | `request_date_from` | تاريخ | إلزامي بشرط | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| Request End Date | Request End Date | `request_date_to` | تاريخ | اختياري | 2026-12-31 |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Request Date Hour From | Request Date Hour From | `request_date_hour_from` | تاريخ ووقت | إلزامي |  | يُحسب آلياً (_compute_request_date_hour_from) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Request Date Hour To | Request Date Hour To | `request_date_hour_to` | تاريخ ووقت | اختياري |  | يُحسب آلياً (_compute_request_date_hour_to) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Hour from | Hour from | `request_hour_from` | رقم عشري | اختياري |  |  | يُكتب رقماً |  يظهر بشرط |  |
| Hour to | Hour to | `request_hour_to` | رقم عشري | اختياري |  |  | يُكتب رقماً |  يظهر بشرط |  |
| Date Period Start | Date Period Start | `request_date_from_period` | قائمة اختيارات ثابتة | إلزامي بشرط | صباحاً | الخيارات: صباحاً، بعد الظهر | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Date Period End | Date Period End | `request_date_to_period` | قائمة اختيارات ثابتة | إلزامي بشرط | بعد الظهر | الخيارات: صباحاً، بعد الظهر | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Trimmed by Time Rule | Trimmed by Time Rule | `is_time_rule_trimmed` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط | Set when a time rule trims this leave's end to sub-day precision. Prevents _compute_date_from_to from snapping the end back to the schedule boundary. |
| Time Rule Time Range | Time Rule Time Range | `time_rule_time_range` | نص قصير | اختياري |  | يُحسب آلياً (_compute_time_rule_time_range) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | HH:MM → HH:MM label shown on rule-split and trimmed leaves. |
| Duration (Hours) | Duration (Hours) | `number_of_hours` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_duration) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |  يظهر بشرط | عدد ساعات طلب الإجازة. تستخدم في الحساب. |
| Duration (Days) | Duration (Days) | `number_of_days` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_duration) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | عدد أيام طلب الإجازة. تستخدم في الحساب. |
| Duration Type | Duration Type | `work_entry_type_request_unit` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من work_entry_type_id.request_unit؛ الخيارات: Full Day، نصف يوم، Custom Hours | لا يُدخل (للعرض فقط) |  يظهر بشرط | Define the minimum time off duration in which an employee can take when requesting a leave |
| All day | All day | `last_several_days` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_last_several_days) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Allowed Request Durations | Allowed Request Durations | `allowed_request_durations` | بيانات JSON | اختياري |  | يُحسب آلياً (_compute_allowed_request_durations) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Duration | Duration | `request_duration` | قائمة اختيارات ثابتة | إلزامي | Full Day | الخيارات: Full Day، صباحاً، بعد الظهر، Specific | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   |  |
| Allocation Display Warning | Allocation Display Warning | `allocation_display_warning` | نص قصير | اختياري |  | يُحسب آلياً (_compute_allocation_warning) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Description | Description | `name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_description) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Can Approve | Can Approve | `can_approve` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_approve) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Validate | Can Validate | `can_validate` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_validate) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Back To Approve | Can Back To Approve | `can_back_to_approve` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_back_to_approve) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Refuse | Can Refuse | `can_refuse` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_refuse) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Cancel | Can Cancel | `can_cancel` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_cancel) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Validation Type | Validation Type | `validation_type` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من work_entry_type_id.leave_validation_type؛ الخيارات: None، By HR Responsible، By Time Off Approver، By HR Responsible and Time Off Approver | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Supporting Document Expected | Supporting Document Expected | `work_entry_type_support_document` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من work_entry_type_id.support_document | لا يُدخل (للعرض فقط) |  يظهر بشرط | When enabled, employees will see a notice that this leave type requires a supporting document. |
| Allowed Work Entry Type | Allowed Work Entry Type | `allowed_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_allowed_work_entry_type_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| End Date | End Date | `date_to` | تاريخ ووقت | اختياري |  | يُحسب آلياً (_compute_date_from_to) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Start Date | Start Date | `date_from` | تاريخ ووقت | اختياري |  | يُحسب آلياً (_compute_date_from_to) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| موافقة | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | زر «موافقة»: يعتمد السجل. | Approve the requests.  A request goes to ``'validate'`` (see :meth:`_action_validate`) when the user can validate it, otherwise to ``'validate1'`` (first approval of a type validated twice) when the user can approve it. Time off officers can validate in one step.  :param bool check_state: ``False``  (`hr_holidays/models/hr_leave.py`) |
| اعتماد | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | زر «اعتماد»: يعتمد السجل. | Approve the requests.  A request goes to ``'validate'`` (see :meth:`_action_validate`) when the user can validate it, otherwise to ``'validate1'`` (first approval of a type validated twice) when the user can approve it. Time off officers can validate in one step.  :param bool check_state: ``False``  (`hr_holidays/models/hr_leave.py`) |
| العودة إلى الموافقة | إجراء برمجي `action_back_to_approval` | بحسب حالة السجل | لا | زر «العودة إلى الموافقة»: ينفذ الإجراء `action_back_to_approval` على «الإجازات». | Reset to ``'confirm'`` the requests the user may reset; others are ignored. (`hr_holidays/models/hr_leave.py`) |
| رفض | إجراء برمجي `action_refuse` | بحسب حالة السجل | لا | زر «رفض»: يرفض الطلب. | Refuse requests to approve or approved: the resource leaves and meetings are removed.  :raise UserError: when a request is not ``'confirm'``, ``'validate1'`` or ``'validate'`` (`hr_holidays/models/hr_leave.py`) |
| إلغاء | إجراء برمجي `action_cancel` | بحسب حالة السجل | لا | زر «إلغاء»: يلغي السجل. |  (`hr_holidays/models/hr_leave.py`) |
| calendar_today | إجراء برمجي `action_open_employee_calendar` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`hr_holidays/models/hr_leave.py`) |

#### حالات السجل

بانتظار الموافقة ← تم الرفض ← الموافقة الثانية ← تمت الموافقة ← تم الإلغاء

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** Employee، Time Type، Description، أنشطة، نوع النشاط، الحالة
- **فلاتر جاهزة:** بانتظاري، Missing Document، الحالة، الموافقة الأولى، الموافقة الثانية، بانتظار الموافقة، تمت الموافقة، تم الإلغاء، تم الرفض، Overtime Entries، Source Leaves، أيام إجازتي، فريقي، قسمي، In Contract، تاريخ البدء، أنشطتي، الأنشطة المتأخرة، أنشطة اليوم، الأنشطة المستقبلية، الموظف، النوع، التاريخ
- **تجميع حسب:** الموظف، النوع، الحالة، التاريخ

#### التحققات ورسائل الخطأ المحتملة

- Forbid a time off over several versions with different working schedules.  A time off can still end up across such versions when the versions are changed after its creation (``hr.version`` then splits it, see ``hr_holidays``'s ``hr.version``). Skipped with the context key ``skip_leave_version_check` (`_check_contracts`)
- تحقق برمجي `_check_date` في `hr_holidays/models/hr_leave.py`
- تحقق برمجي `_check_date_state` في `hr_holidays/models/hr_leave.py`
- تحقق برمجي `_check_executive_employee_type` في `hr_holidays/models/hr_leave.py`
- تحقق برمجي `_check_max_absence_per_day` في `hr_holidays/models/hr_leave.py`
- قاعدة في قاعدة البيانات `hr_leave_date_check2`: The start date must be before or equal to the end date.
- قاعدة في قاعدة البيانات `hr_leave_date_check3`: The request start date must be before or equal to the request end date.
- قاعدة في قاعدة البيانات `hr_leave_duration_check`: If you want to change the number of days you should use the 'period' mode
- قاعدة في قاعدة البيانات `hr_leave_date_to_date_from_index`: 

<a id="s390"></a>

### 5.2 المخصصات — Allocations

- **المسار:** الإجازات / الإدارة / المخصصات
- **Path:** Time Off / Management / Allocations
- **البيانات:** مخصص الإجازات (`hr.leave.allocation`، الجدول `hr_leave_allocation`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** kanban,list,form,activity
- **الهدف (من نص المساعدة في الشاشة):** إنشاء طلب مخصصات جديد                                يمكنك إنشاء تخصيص جديد أو متابعة حالة الموافقة على التخصيصات الحالية.
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / الموظف (ع)؛ الإجازات / الموظف (تإ)؛ الإجازات / الموظف (ح)؛ الإجازات / المسؤول: إدارة كافة الطلبات (ع)؛ الإجازات / المسؤول: إدارة كافة الطلبات (عتإح)؛ الإجازات / المدير (عتإح)؛ مسؤول الإجازات (تإ)؛ قيد على كل المستخدمين: السجلات التي تحقق `[             '\|',                 ('employee_id', '=', False),                 ('employe` فقط
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإجازات / التهيئة / خطط الاستحقاق؛ الموظفون / شؤون الموظفين

> لا توجد سجلات في هذه القائمة في نسخة الاختبار (يعرض Odoo بيانات مثال غير قابلة للفتح)، فلم تُلتقط صورة لسجل. حقول السجل موثقة أدناه من تعريف الشاشة.

![المخصصات: قائمة السجلات](images/m390_1.jpg)

*الصورة: المخصصات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر |  |
| 2 | تخصيص مجموعة جديدة | زر |  |
| 3 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 4 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 5 | بطاقة سجل | بطاقة | بطاقة سجل: الضغط عليها يفتح السجل. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Can Approve | Can Approve | `can_approve` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_approve) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Validation Type | Validation Type | `validation_type` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من work_entry_type_id.allocation_validation_type؛ الخيارات: None، By HR Responsible، By Time Off Approver، By HR Responsible and Time Off Approver | لا يُدخل (للعرض فقط) |  يظهر بشرط | قم بتحديد مستوى الموافقة المطلوب في حال الطلب من قِبَل الموظف             #     - لا حاجة للتصديق: تتم الموافقة على طلب الموظف تلقائياً.             #     - تتم الموافقة من قِبَل مدير الإجازات: يجب أن تتم الموافقة على طلب الموظف يدوياً             #       من ق |
| Date of the last executed accrual event (accrual, carryover date, expiring carriedover days, ...) | Date of the last executed accrual event (accrual, carryover date, expiring carriedover days, ...) | `lastcall` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Date of the last accrual allocation | Date of the last accrual allocation | `last_accrual` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Date of the closest next accrual event (accrual, carryover date, expiring carriedover days, ...) | Date of the closest next accrual event (accrual, carryover date, expiring carriedover days, ...) | `nextcall` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Number of accrued days since the last carryover | Number of accrued days since the last carryover | `yearly_accrued_days` | رقم عشري | اختياري |  |  | يُكتب رقماً |  يظهر بشرط |  |
| The number of days on previous carryover date | The number of days on previous carryover date | `previous_carryover_number_of_days` | رقم عشري | اختياري |  |  | يُكتب رقماً |  يظهر بشرط |  |
| Carried over days expiration date | Carried over days expiration date | `carried_over_days_expiration_date` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Status | Status | `state` | قائمة اختيارات ثابتة | اختياري | بانتظار الموافقة | الخيارات: بانتظار الموافقة، تم الرفض، الموافقة الثانية، تمت الموافقة | يُختار من القائمة المنسدلة |  يظهر بشرط | تكون الحالة إلى 'بانتظار الموافقة'، عندما يتم إنشاء طلب مخصصات. تكون الحالة 'تم الرفض'، عندما يتم رفض طلب المخصصات من قِبَل المدير. تكون الحالة 'تمت الموافقة'، عندما تتم الموافقة على طلب المخصصات من قِبَل المدير. |
| Description | Description | `name` | نص قصير | إلزامي |  | يُحسب آلياً (_compute_description) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |   |  |
| Is Name Custom | Is Name Custom | `is_name_custom` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_name_custom) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Type Request Unit | Type Request Unit | `type_request_unit` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_type_request_unit) ولا يُحفظ؛ الخيارات: ساعات، نصف يوم، اليوم | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Start Date | Start Date | `date_from` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| End Date | End Date | `date_to` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |   |  |
| Time Type | Time Type | `work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_work_entry_type_id) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |   |  |
| Accrual Plan | Accrual Plan | `accrual_plan_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «خطة الاستحقاق» (hr.leave.accrual.plan) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Number of Days | Number of Days | `number_of_days` | رقم عشري | اختياري | 1.0 |  | يُكتب رقماً |  يظهر بشرط | المدة بالأيام. حقل مرجعي يُستخدم عند الحاجة. |
| Duration (days) | Duration (days) | `number_of_days_display` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_number_of_days_display) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | بالنسبة لتخصيص الاستحقاق، يحتوي هذا الحقل على مقدار الوقت النظري الممنوح للموظف، بسبب تاريخ بدء سابق، في التشغيل الأول للخطة. يمكن تعديل هذا يدويًا. |
| Duration (hours) | Duration (hours) | `number_of_hours` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_number_of_hours) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |  يظهر بشرط | بالنسبة لتخصيص الاستحقاق، يحتوي هذا الحقل على مقدار الوقت النظري الممنوح للموظف، بسبب تاريخ بدء سابق، في التشغيل الأول للخطة. يمكن تعديل هذا يدويًا. |
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| Reasons | Reasons | `notes` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر)، وللقراءة فقط في بعض الحالات |   |  |
| Can Validate | Can Validate | `can_validate` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_validate) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Refuse | Can Refuse | `can_refuse` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_refuse) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Is Officer | Is Officer | `is_officer` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_officer) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Allowed Work Entry Type | Allowed Work Entry Type | `allowed_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_allowed_work_entry_type_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Hide Accrual Plan | Hide Accrual Plan | `hide_accrual_plan_id` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_hide_accrual_plan_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| موافقة | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | زر «موافقة»: يعتمد السجل. | Approve the allocations: validate them, or give the first approval (``'validate1'``).  :raise UserError: when the user can neither validate nor approve an allocation (`hr_holidays/models/hr_leave_allocation.py`) |
| اعتماد | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | زر «اعتماد»: يعتمد السجل. | Approve the allocations: validate them, or give the first approval (``'validate1'``).  :raise UserError: when the user can neither validate nor approve an allocation (`hr_holidays/models/hr_leave_allocation.py`) |
| رفض | إجراء برمجي `action_refuse` | بحسب حالة السجل | لا | زر «رفض»: يرفض الطلب. | Refuse the allocations.  :raise UserError: when an allocation is not ``'confirm'``, ``'validate1'`` or     ``'validate'`` (`hr_holidays/models/hr_leave_allocation.py`) |

#### حالات السجل

بانتظار الموافقة ← تم الرفض ← الموافقة الثانية ← تمت الموافقة

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** الموظف، العنوان، Department، Time Type، Accrual Plan، أنشطة، نوع النشاط، الحالة، القسم
- **فلاتر جاهزة:** بانتظاري، الموافقة الأولى، الموافقة الثانية، تمت الموافقة، تم الرفض، صالح حالياً، فريقي، قسمي، رصيد إجازاتي، بدء الصلاحية، أنشطتي، الأنشطة المتأخرة، أنشطة اليوم، الأنشطة المستقبلية، المخصصات التي قد تمت الموافقة عليها أو بانتظار الموافقة، الموظفون على رأس العمل، Archived Employees، الموظف، النوع، الحالة
- **تجميع حسب:** الموظف، النوع، الحالة

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_accrual_plan_id` في `hr_holidays/models/hr_leave_allocation.py`
- تحقق برمجي `_check_accrual_plan_work_entry_type` في `hr_holidays/models/hr_leave_allocation.py`
- تحقق برمجي `_check_date_from_date_to` في `hr_holidays/models/hr_leave_allocation.py`
- Allow negative allocations only for types allowing a negative balance, within their cap.  The negative allocations of the employee and type overlapping the validity period may not exceed ``max_allowed_negative`` in total. (`_check_negative_allocation`)


## الإجازات / التقارير

<a id="s394"></a>

### 5.3 الرصيد — Balance

- **المسار:** الإجازات / التقارير / الرصيد
- **Path:** Time Off / Reporting / Balance
- **نوع الشاشة:** إجراء يُنفذ عند الضغط على القائمة

![الرصيد: الشاشة](images/m394_1.jpg)

*الصورة: الرصيد — الشاشة*

<a id="s392"></a>

### 5.4 حسب الموظف — by Employee

- **المسار:** الإجازات / التقارير / حسب الموظف
- **Path:** Time Off / Reporting / by Employee
- **البيانات:** Time Off Per Employee Summary / Report (`hr.leave.employee.report`، الجدول `hr_leave_employee_report`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** pivot,graph
- **الهدف (من نص المساعدة في الشاشة):** لا توجد بيانات لعرضها
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): مسؤول الإجازات (عتإح)

![حسب الموظف: الشاشة](images/m392_1.jpg)

*الصورة: حسب الموظف — الشاشة*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | بحث... | زر |  |
| 4 | إزالة | زر |  |
| 5 | إزالة | زر |  |
| 6 | محور View | زر |  |
| 7 | الرسم البياني View | زر |  |
| 8 | المقاييس | زر |  |
| 9 | عكس المحاور | زر |  |
| 10 | إظهار الكل | زر |  |
| 11 | تنزيل xlsx | زر |  |

#### حالات السجل

بانتظار الموافقة ← تم الرفض ← الموافقة الثانية ← تمت الموافقة ← تم الإلغاء

#### البحث والفلاتر

- **يُبحث في:** Employee، Time Type، Description، الحالة
- **فلاتر جاهزة:** بانتظاري، الموافقة الأولى، الموافقة الثانية، تمت الموافقة، تم الرفض، أيام إجازتي، فريقي، قسمي، تاريخ البدء، الموظف، النوع، الحالة، التاريخ
- **تجميع حسب:** الموظف، النوع، الحالة، التاريخ

<a id="s393"></a>

### 5.5 حسب النوع — by Type

- **المسار:** الإجازات / التقارير / حسب النوع
- **Path:** Time Off / Reporting / by Type
- **البيانات:** ملخص/تقرير الإجازة (`hr.leave.report`، الجدول `hr_leave_report`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** graph,list,pivot
- **الهدف (من نص المساعدة في الشاشة):** لا توجد إجازات بعد!                                             تحقق مرة أخرى لاحقاً لاستعراض كافة طلبات الإجازات
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / الموظف (ع)؛ الإجازات / المسؤول: إدارة كافة الطلبات (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط

![حسب النوع: الشاشة](images/m393_1.jpg)

*الصورة: حسب النوع — الشاشة*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | بحث... | زر |  |
| 4 | إزالة | زر |  |
| 5 | إزالة | زر |  |
| 6 | الرسم البياني View | زر |  |
| 7 | القائمة View | زر |  |
| 8 | محور View | زر |  |
| 9 | المدة (بالأيام) | زر |  |
| 10 | تنازلي | زر |  |
| 11 | تصاعدي | زر |  |
| 12 | مخطط شريطي | زر |  |

#### أعمدة القائمة

| العمود | Column | الاسم التقني | النوع | مصدر البيانات | الوظيفة |
|---|---|---|---|---|---|
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | من «الموظف» (hr.employee) |  |
| عدد الأيام | Number of Days | `number_of_days` | رقم عشري |  |  |
| عدد الساعات | Number of Hours | `number_of_hours` | رقم عشري |  |  |
| Request Type | Request Type | `leave_type` | قائمة اختيارات ثابتة | الخيارات: التخصيص، الإجازات |  |
| Start Date | Start Date | `date_from` | تاريخ ووقت |  |  |
| End Date | End Date | `date_to` | تاريخ ووقت |  |  |
| Status | Status | `state` | قائمة اختيارات ثابتة | الخيارات: تم الإلغاء، بانتظار الموافقة، تم الرفض، الموافقة الثانية، تمت الموافقة |  |
| Description | Description | `name` | نص قصير |  |  |

#### حالات السجل

تم الإلغاء ← بانتظار الموافقة ← تم الرفض ← الموافقة الثانية ← تمت الموافقة

#### البحث والفلاتر

- **يُبحث في:** Employee، Description، Department، Time Type
- **فلاتر جاهزة:** بانتظار الموافقة، الطلبات المقبولة، الإجازات، المخصصات، قسمي، تاريخ البدء، طلباتي، الموظف، النوع
- **تجميع حسب:** الموظف، النوع، تاريخ البدء


## الإجازات / التهيئة

<a id="s400"></a>

### 5.6 أنواع الأنشطة — Activity Types

- **المسار:** الإجازات / التهيئة / أنواع الأنشطة
- **Path:** Time Off / Configuration / Activity Types
- **البيانات:** نوع النشاط (`mail.activity.type`، الجدول `mail_activity_type`)
- **عدد السجلات في نسخة الاختبار:** 10
- **طرق العرض:** list,kanban,form
- **الهدف (من نص المساعدة في الشاشة):** لا توجد بيانات لعرضها                                             جرب إضافة بعض السجلات، أو تأكد من أنه لا يوجد عامل تصفية نشط في شريط البحث.
- **تعرض فقط:** السجلات التي تحقق الشرط `['\|', ('res_model', '=', False), ('res_model', 'in', ['hr.leave', 'hr.leave.allocation'])]`
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / المدير (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الأنشطة؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / البريد الإلكتروني / قوالب البريد الإلكتروني؛ المحادثات / التهيئة / الأدوار

![أنواع الأنشطة: قائمة السجلات](images/m400_1.jpg)

*الصورة: أنواع الأنشطة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | الاسم | عمود | نص قصير |
| 6 | الملخص الافتراضي | عمود | نص قصير |
| 7 | مخطط في | عمود | نص قصير؛ يُحسب آلياً (_compute_delay_label) ولا يُحفظ |
| 8 | النوع | عمود | قائمة اختيارات ثابتة؛ الخيارات: بعد تاريخ إكمال النشاط السابق، بعد الموعد النهائي للنشاط السابق؛ نوع التأخير |
| 9 | المستخدم الافتراضي | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Action | Action | `category` | قائمة اختيارات ثابتة | اختياري | لا شيء | الخيارات: لا شيء، رفع المستند، مكالمة هاتفية، الاجتماع | يُختار من القائمة المنسدلة |   | قد تؤدي الإجراءات إلى سلوك معين مثل فتح طريقة عرض التقويم أو وضع علامة "تم" تلقائياً عند تحميل مستند |
| Default User | Default User | `default_user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Role | Role | `default_role_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «يُمثّل الدور في النظام الذي يُستخدم لتصنيف المستخدمين. لكل دور اسم فريد ويمكن ربطه بعدة مستخدمين. يمكن ذكر الأدوار في الرسائل لإعلام كافة المستخدمين المرتبط | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Model | Model | `res_model` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: Mixin لاحتساب الوقت الذي يستغرقه السجل في كل قيمة يمكن لحقل من نوع متعدد إلى واحد أن يحتويها، Thread with suggested subject، أمر التحضير، أمر التفكيك، | يُختار من القائمة المنسدلة |  يظهر بشرط | حدد نموذجًا إذا كان النشاط يجب أن يكون محددًا لنموذج وغير متاح عند إدارة الأنشطة الخاصة بنماذج أخرى. |
| الملخص | Default Summary | `summary` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Icon | Icon | `icon` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط | Material Symbols icon e.g. checklist |
| Decoration Type | Decoration Type | `decoration_type` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: التنبيه، خطأ | يُختار من القائمة المنسدلة |  يظهر بشرط | قم بتغيير لون الخلفية للأنشطة ذات الصلة من هذا النوع. |
| Schedule | Schedule | `delay_count` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   | عدد الأيام / الأسابيع / الشهور قبل تنفيذ الإجراء. يسمح لك معرفته بالتخطيط للموعد النهائي للإجراء. |
| Delay units | Delay units | `delay_unit` | قائمة اختيارات ثابتة | إلزامي | أيام | الخيارات: أيام، أسابيع، شهور | يُختار من القائمة المنسدلة |   | وحدة التأخير |
| Delay Type | Delay Type | `delay_from` | قائمة اختيارات ثابتة | إلزامي | بعد الموعد النهائي للنشاط السابق | الخيارات: بعد تاريخ إكمال النشاط السابق، بعد الموعد النهائي للنشاط السابق | يُختار من القائمة المنسدلة |   | نوع التأخير |
| KPI Provider Visibility | KPI Provider Visibility | `kpi_provider_visibility` | قائمة اختيارات ثابتة | اختياري | Own Activities | الخيارات: لا شيء، Own Activities، All Activities | يُختار من القائمة المنسدلة |  يظهر بشرط | Whether this type of activity should be displayed in the KPI Provider API. None: never display this type of activity Own Activities: the synchronization user will only count their own activities of this type All Activities: the synchronization user will count  |
| Next activity | Suggest Next Activity | `suggested_next_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع النشاط» (mail.activity.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط | Suggest this activity once the current one is marked as done. |
| Email templates | Email templates | `mail_template_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «قالب البريد الإلكتروني» (mail.template) | يُختار واحد أو أكثر من القائمة |  يظهر بشرط |  |
| Default Note | Default Note | `default_note` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name
- **فلاتر جاهزة:** مؤرشف

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_activity_type_res_model` في `mail/models/mail_activity_type.py`

<a id="s396"></a>

### 5.7 أنواع الوقت — Time Types

- **المسار:** الإجازات / التهيئة / أنواع الوقت
- **Path:** Time Off / Configuration / Time Types
- **البيانات:** نوع الوقت (`hr.work.entry.type`، الجدول `hr_work_entry_type`)
- **عدد السجلات في نسخة الاختبار:** 18
- **طرق العرض:** list,kanban,form
- **الهدف:** عرض وإدارة سجلات «نوع الوقت».
- **من يرى الشاشة في القائمة:** الإجازات / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (ع)؛ الموظفون / المدير (عتإح)؛ الإجازات / الموظف (ع)؛ الإجازات / المدير (عتإح)؛ المستخدم: يمكنه قراءة سجلات حضوره (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('country_id', 'in', user.env.companies.mapped('country_id').ids + [False])]` فقط

![أنواع الوقت: قائمة السجلات](images/m396_1.jpg)

*الصورة: أنواع الوقت — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | الاسم | عمود | نص قصير؛ يمكن تغيير هذا الرمز، فهو لغرض العرض فقط (3 أحرف كحد أقصى) |
| 6 | الرمز | عمود | نص قصير؛ يُستخدم الرمز كمرجع في قواعد الرواتب. انتبه، قد يؤدي تغيير رمز حالي إلى نتائج غير مرغوب فيها. |
| 7 | الوصف | عمود | نص طويل |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Allocations | Allocations | `allocation_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_allocation_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Group Time Off | Group Time Off | `group_days_leave` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_group_days_leave) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط | إذا تم تعيين الحقل النشط إلى خطأ، فسيتيح لك ذلك إخفاء نوع الوقت دون إزالته. |
| الرمز | Payroll Code | `code` | نص قصير | إلزامي |  |  | يُكتب باليد |   | يُستخدم الرمز كمرجع في قواعد الرواتب. انتبه، قد يؤدي تغيير رمز حالي إلى نتائج غير مرغوب فيها. |
| يعتبر | Count As | `count_as` | قائمة اختيارات ثابتة | إلزامي | وقت العمل | الخيارات: وقت العمل، الغياب | يُختار من القائمة المنسدلة |   | يحدد ما إذا كان القيد يُحتسب كوقت عمل أم غياب. |
| Unit | Unit | `unit_of_measure` | قائمة اختيارات ثابتة | إلزامي | ساعات | الخيارات: ساعات، الأيام | يُختار من القائمة المنسدلة |   | Define if the time type will be allocated/accrued in hours or days |
| Duration Type | Duration Type | `request_unit` | قائمة اختيارات ثابتة | إلزامي | Full Day | الخيارات: Full Day، نصف يوم، Custom Hours | يُختار من القائمة المنسدلة |   | Define the minimum time off duration in which an employee can take when requesting a leave |
| Selectable in Time Off | Selectable in Time Off | `time_off_selectable` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Selectable in Working Schedule | Selectable in Working Schedule | `resource_calendar_selectable` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_resource_calendar_selectable) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Country | Country | `country_id` | اختيار سجل واحد من شاشة أخرى | اختياري | اليمن | من «res.country» (res.country) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Display Code | Display Code | `display_code` | نص قصير | اختياري |  |  | يُكتب باليد |   | يمكن تغيير هذا الرمز، فهو لغرض العرض فقط (3 أحرف كحد أقصى) |
| Color | Color | `color` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   | The color selected here will be used in every screen with the time type. |
| الموافقة | Time Off Validation | `leave_validation_type` | قائمة اختيارات ثابتة | اختياري | By HR Responsible | الخيارات: None، By HR Responsible، By Time Off Approver، By HR Responsible and Time Off Approver | يُختار من القائمة المنسدلة | الإجازات / طلبات الإجازات  |  |
| Requires Allocation | Requires Allocation | `requires_allocation` | نعم / لا (مربع اختيار) | إلزامي | True |  | ضغطة على المربع | الإجازات / التخصيص  |  |
| Allow Employee Requests | Allow Employee Requests | `employee_requests` | نعم / لا (مربع اختيار) | إلزامي |  |  | ضغطة على المربع | الإجازات / التخصيص يظهر بشرط | طلبات الأيام الإضافية المسموح بها: يمكنك طلب أيام مخصصة لنفسك.          غير مسموح بها: لا يمكن للمستخدم طلب أيام مخصصة. |
| الموافقة | Approval | `allocation_validation_type` | قائمة اختيارات ثابتة | اختياري | By HR Responsible | الخيارات: None، By HR Responsible، By Time Off Approver، By HR Responsible and Time Off Approver | يُختار من القائمة المنسدلة | الإجازات / التخصيص يظهر بشرط | قم بتحديد مستوى الموافقة المطلوب في حال الطلب من قِبَل الموظف             #     - لا حاجة للتصديق: تتم الموافقة على طلب الموظف تلقائياً.             #     - تتم الموافقة من قِبَل مدير الإجازات: يجب أن تتم الموافقة على طلب الموظف يدوياً             #       من ق |
| Allow Negative | Allow Negative | `allows_negative` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | إذا تم تحديده، يمكن أن يتجاوز طلب المستخدمين الأيام المخصصة ويمكن أن يصبح الرصيد سلبيًا. |
| Maximum Excess Amount | Maximum Excess Amount | `max_allowed_negative` | رقم صحيح | اختياري |  |  | يُكتب رقماً | الإجازات / التهيئة  | حدد الحد الأقصى لمستوى الأيام السلبية التي يمكن أن يصل إليها هذا النوع من الإجازة. يجب أن تكون القيمة 1 على الأقل. |
| Count Days as | Count Days as | `count_days_as` | قائمة اختيارات ثابتة | اختياري | Working Days | الخيارات: Working Days، Calendar Days | يُختار من القائمة المنسدلة | الإجازات / التهيئة  | If you take a leave on the whole week, worked days will result in a various number based on the working hours of the employee, calendar days will result in 7 in every case. |
| Ignore Public Holidays | Ignore Public Holidays | `include_public_holidays_in_duration` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | يجب أن يتم حساب الإجازات الرسمية ضمن مدة الإجازة عند التقدم بطلب إجازة |
| Hide On Dashboard | Hide On Dashboard | `hide_on_dashboard` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | لا يزال من الممكن تحديد المخصصات غير المرئية عند أخذ إجازة، ولكن لن يتم عرضها ببساطة على لوحة معلومات الإجازة. |
| Supporting Document Expected | Supporting Document Expected | `support_document` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | When enabled, employees will see a notice that this leave type requires a supporting document. |
| Eligible for Accrual Rate | Eligible for Accrual Rate | `elligible_for_accrual_rate` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_eligible_for_accrual_rate) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | الإجازات / التهيئة  | If checked, this time type will be taken into account for accruals computation. |
| Allow Request on Top | Allow Request on Top | `allow_request_on_top` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة يظهر بشرط | إذا تم تحديد هذه الخانة، يمكن للمستخدمين طلب إجازة أخرى بالإضافة إلى الإجازات من هذا النوع. |
| Display Time Off in Calendar | Display Time Off in Calendar | `create_calendar_meeting` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | الإجازات / التهيئة  | If this field is checked, every leave request of this type will have a corresponding entry in the calendar application. There will be no entry if this stays unchecked. |
| Rate | Rate | `amount_rate` | رقم عشري | اختياري | 1.0 |  | يُكتب رقماً | الرواتب / احتساب  | النسبة المئوية للأجور المدفوعة. للإجازة مدفوعة الأجر القياسية عيّنها إلى 100%، وللإجازة غير مدفوعة الأجر إلى 0%، أو للأجر المضاعف إلى 200%. |
| خارجي | External Code | `external_code` | نص قصير | اختياري |  |  | يُكتب باليد | الرواتب / رمز الصادرات  | استخدم هذا الكود لتصدير بياناتك إلى طرف خارجي |
| Description | Description | `description` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الرواتب  |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| calendar_today | إجراء برمجي `action_see_days_allocated` | بحسب حالة السجل | لا | ينفذ `action_see_days_allocated`. |  (`hr_holidays/models/hr_work_entry_type.py`) |
| calendar_today | إجراء برمجي `action_see_group_leaves` | بحسب حالة السجل | لا | ينفذ `action_see_group_leaves`. |  (`hr_holidays/models/hr_work_entry_type.py`) |

#### البحث والفلاتر

- **يُبحث في:** نوع الوقت
- **فلاتر جاهزة:** وقت العمل، وقت الغياب، مؤرشف، الدولة، يعتبر
- **تجميع حسب:** الدولة، يعتبر

#### التحققات ورسائل الخطأ المحتملة

- Forbid requests on top of absences. (`_check_allow_request_on_top`)
- There should be maximum one work entry type per code, per country. (`_check_code_unicity`)
- تحقق برمجي `_check_country_id` في `hr_work_entry/models/hr_work_entry_type.py`
- Working time types always count for the accruals. (`_check_elligible_for_accrual_rate`)
- Forbid changing ``count_days_as`` once requests of the type exist. (`_check_leaves_for_count_days_as`)
- Forbid changing whether public holidays count when this year's requests overlap one. (`_check_overlapping_public_holidays`)
- Forbid changing ``requires_allocation`` once requests of the type exist. (`check_allocation_requirement_edit_validity`)
- قاعدة في قاعدة البيانات `hr_work_entry_type_check_negative`: The maximum excess amount should be greater than 0. If you want to set 0, disable the negative cap instead.

<a id="s399"></a>

### 5.8 أيام إلزامية — Mandatory Days

- **المسار:** الإجازات / التهيئة / أيام إلزامية
- **Path:** Time Off / Configuration / Mandatory Days
- **البيانات:** يوم إلزامي (`hr.leave.mandatory.day`، الجدول `hr_leave_mandatory_day`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** لا توجد أيام إلزامية بعد!                                                                   قم بتعيين الأيام الإلزامية لمنع الموظفين                                                         من أخذ الإجازات خلال تلك الأيام الحرجة.                                                               مثال: فعالية للشركة
- **من يرى الشاشة في القائمة:** الإجازات / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / الموظف (ع)؛ الإجازات / المدير (عتإح)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط

![أيام إلزامية: قائمة السجلات](images/m399_1.jpg)

*الصورة: أيام إلزامية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | تاريخ البدء | عمود | تاريخ |
| 6 | تاريخ الانتهاء | عمود | تاريخ |
| 7 | اللون | عمود | رقم صحيح |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| التواريخ | Start Date | `start_date` | تاريخ | إلزامي |  |  | من التقويم أو يُكتب |   |  |
| End Date | End Date | `end_date` | تاريخ | إلزامي |  |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Color | Color | `color` | رقم صحيح | اختياري | 4 |  | يُكتب رقماً |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name، Start Date، End Date
- **فلاتر جاهزة:** الفترة، القسم، الوظيفة
- **تجميع حسب:** القسم، الوظيفة

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `hr_leave_mandatory_day_date_from_after_day_to`: The start date must be anterior than the end date.

<a id="s398"></a>

### 5.9 العطلات الرسمية — Company Holidays

- **المسار:** الإجازات / التهيئة / العطلات الرسمية
- **Path:** Time Off / Configuration / Company Holidays
- **البيانات:** تفاصيل إجازة المَورد (`resource.calendar.leaves`، الجدول `resource_calendar_leaves`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** No Company Holidays yet!                                             Company Holidays are non-working days that don't impact employees' balances
- **تعرض فقط:** السجلات التي تحقق الشرط `[('resource_id', '=', False)]`
- **من يرى الشاشة في القائمة:** الإجازات / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإنتاج / المستخدم (ع)؛ الإنتاج / المستخدم (تإح)؛ الإجازات / المسؤول: إدارة كافة الطلبات (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ الدور / مستخدم بصلاحيات محدودة (تإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ صلاحيات الوصول (تإح)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإجازات / وقتي / أيام الإجازة؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / تقني / المورد / الموارد؛ الإعدادات / تقني / المورد / جداول الدوام

![العطلات الرسمية: قائمة السجلات](images/m398_1.jpg)

*الصورة: العطلات الرسمية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | تحميل العطلات الرسمية | زر |  |
| 3 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 4 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 5 | الاسم | عمود | نص قصير |
| 6 | الفترة | عمود | تاريخ ووقت |
| 7 | نوع الوقت | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_work_entry_type_id) ويُحفظ |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | اختياري | مطعم الريف اليمني | من «الشركة» (res.company)؛ يُحسب آلياً (_compute_company_id) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| السبب | Reason | `name` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Time Off Request | Time Off Request | `holiday_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الإجازات» (hr.leave) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Working Hours | Working Hours | `calendar_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «فترة عمل المَورِد» (resource.calendar)؛ يُحسب آلياً (_compute_calendar_id) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Resource | Resource | `resource_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المورد» (resource.resource) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   | إذا كان فارغاً، هذا يعني أنه هناك أيام إجازة عامة للشركة. إذا كان هناك مَورِد معين، تكون الإجازة للمَورِد فقط |
| Time Type | Time Type | `work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_work_entry_type_id) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Start Date | Start Date | `date_from` | تاريخ ووقت | إلزامي |  |  | من التقويم والساعة |   |  |
| End Date | End Date | `date_to` | تاريخ ووقت | إلزامي |  | يُحسب آلياً (_compute_date_to) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Allowed Work Entry Type | Allowed Work Entry Type | `allowed_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_allowed_work_entry_type_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Reason، Resource، Working Hours، Time Type
- **فلاتر جاهزة:** الفترة، المورد، نوع الوقت، التاريخ
- **تجميع حسب:** المورد، نوع الوقت، التاريخ

#### التحققات ورسائل الخطأ المحتملة

- Forbid overlapping public holidays in the same company and calendar. (`_check_compare_dates`)
- تحقق برمجي `check_dates` في `resource/models/resource_calendar_leaves.py`

<a id="s401"></a>

### 5.10 القواعد التلقائية — Automatic Rules

- **المسار:** الإجازات / التهيئة / القواعد التلقائية
- **Path:** Time Off / Configuration / Automatic Rules
- **البيانات:** قاعدة الوقت (`hr.time.rule`، الجدول `hr_time_rule`)
- **عدد السجلات في نسخة الاختبار:** 1
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «قاعدة الوقت».
- **من يرى الشاشة في القائمة:** الإجازات / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / المسؤول: إدارة كافة الطلبات (ع)؛ الإجازات / المدير (عتإح)؛ الحضور / المسؤول: إدارة جميع حالات الحضور  (عتإح)؛ قيد على كل المستخدمين: السجلات التي تحقق `['\|', '&', ('company_id', '!=', False), ('company_id', 'in', company_ids), '&', ('company` فقط
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / تقني / المورد / جداول الدوام

![القواعد التلقائية: قائمة السجلات](images/m401_1.jpg)

*الصورة: القواعد التلقائية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | الاسم | عمود | نص قصير |
| 6 | الشرط | عمود | نص قصير؛ يُحسب آلياً (_compute_condition_label) ولا يُحفظ |
| 7 | الموظفون | عمود | نص قصير؛ ستنطبق القاعدة تلقائيًا على جميع قيود الوقت للموظفين المطابقين. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Country | Country | `country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country)؛ يُحسب آلياً (_compute_country_id) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |   |  |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Employees | Employees | `employee_domain` | نص قصير | اختياري | [] |  | يُكتب باليد | التفاصيل / الشروط  | ستنطبق القاعدة تلقائيًا على جميع قيود الوقت للموظفين المطابقين. |
| Time Type | Time Type | `condition_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | إلزامي |  | من «نوع الوقت» (hr.work.entry.type) | يُختار واحد أو أكثر من القائمة | التفاصيل / الشروط  | في حال تعيينه، ستأخذ هذه القاعدة في الاعتبار الأنواع المحددة فقط. |
| Threshold Operator | Threshold Operator | `threshold_operator` | قائمة اختيارات ثابتة | إلزامي | يتجاوز | الخيارات: يتجاوز، أقل من | يُختار من القائمة المنسدلة | التفاصيل / الشروط يظهر بشرط |  |
| Usual work hours | Usual work hours | `expected_hours` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_expected_hours) ويُحفظ | لا يُدخل (للعرض فقط) | التفاصيل / الشروط يظهر بشرط |  |
| Working Hours Mode | Working Hours Mode | `working_hours_mode` | قائمة اختيارات ثابتة | إلزامي | الجدول الزمني اليومي | الخيارات: الجدول الزمني اليومي، الجدول الزمني الأسبوعي، في اليوم، في الأسبوع | يُختار من القائمة المنسدلة | التفاصيل / الشروط  | تحديد شرط بناءً على كمية العمل التي أنجزها الموظف خلال فترة زمنية محددة. |
| Employer Tolerance | Employer Tolerance | `employer_tolerance` | رقم عشري | اختياري |  |  | يُكتب رقماً | التفاصيل / الشروط يظهر بشرط |  |
| Employee Tolerance | Employee Tolerance | `employee_tolerance` | رقم عشري | اختياري |  |  | يُكتب رقماً | التفاصيل / الشروط يظهر بشرط |  |
| Calendar Source | Calendar Source | `calendar_source` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_calendar_source) ويُحفظ؛ الخيارات: الجدول الزمني للموظف، الجدول الزمني المرجعي | لا يُدخل (للعرض فقط) | التفاصيل / الشروط يظهر بشرط | الجدول الزمني المراد استخدامه كأساس مرجعي للساعات المتوقعة. |
| Schedule | Schedule | `resource_calendar_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «فترة عمل المَورِد» (resource.calendar) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | التفاصيل / الشروط يظهر بشرط |  |
| Week Starts On | Week Starts On | `week_start` | قائمة اختيارات ثابتة | اختياري | الاثنين | الخيارات: الاثنين، الثلاثاء، الأربعاء، الخميس، الجمعة، السبت، الأحد | يُختار من القائمة المنسدلة | التفاصيل / الشروط  |  |
| Apply Monday | Apply Monday | `apply_monday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  | تحديد شرط بناءً على توقيت قيد الوقت. |
| Apply Tuesday | Apply Tuesday | `apply_tuesday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply Wednesday | Apply Wednesday | `apply_wednesday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply Thursday | Apply Thursday | `apply_thursday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply Friday | Apply Friday | `apply_friday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply Saturday | Apply Saturday | `apply_saturday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply Sunday | Apply Sunday | `apply_sunday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply On Public Holidays | Apply On Public Holidays | `apply_on_public_holidays` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| From | From | `timing_start` | رقم عشري | اختياري |  |  | يُكتب رقماً | التفاصيل / الشروط  |  |
| To | To | `timing_stop` | رقم عشري | اختياري | 24.0 |  | يُكتب رقماً | التفاصيل / الشروط  |  |
| Set Excess to | Set Excess to | `work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع الوقت» (hr.work.entry.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | التفاصيل  | تحديد نوع وقت سيتم إنشاؤه لاحتساب مقدار الوقت الفائض أو الناقص. |
| Country Work Entry Type | Country Work Entry Type | `country_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_country_work_entry_type_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) | التفاصيل يظهر بشرط |  |
| Allocate % | Allocate % | `leave_compensation_rate` | رقم عشري | اختياري |  |  | يُكتب رقماً | التفاصيل  | Leave allocated or taken at this rate of the excess or deficit. 100% = 1:1. |
| Allocate to | Allocate to | `allocation_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع الوقت» (hr.work.entry.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | التفاصيل يظهر بشرط |  |
| Quantity Period | Quantity Period | `quantity_period` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_quantity_period) ويُحفظ؛ الخيارات: يوم، أسبوع | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name
- **فلاتر جاهزة:** منح راتب، Give Time، معدل الراتب، Holiday Rate، الدولة
- **تجميع حسب:** معدل الراتب، Holiday Rate، الدولة

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_employee_domain` في `hr_work_entry/models/hr_time_rule.py`
- قاعدة في قاعدة البيانات `hr_time_rule_timing_start_is_hour`: Timing Start is an hour of the day
- قاعدة في قاعدة البيانات `hr_time_rule_timing_stop_is_hour`: Timing Stop is an hour of the day
- قاعدة في قاعدة البيانات `hr_time_rule_timing_start_less_than_timing_stop`: Timing Start < Timing Stop
- قاعدة في قاعدة البيانات `hr_time_rule_at_least_one_day`: A time rule must apply on at least one day or on public holidays.

<a id="s397"></a>

### 5.11 خطط الاستحقاق — Accrual Plans

- **المسار:** الإجازات / التهيئة / خطط الاستحقاق
- **Path:** Time Off / Configuration / Accrual Plans
- **البيانات:** خطة الاستحقاق (`hr.leave.accrual.plan`، الجدول `hr_leave_accrual_plan`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** إنشاء خطة استحقاق                                             استخدم خطط الاستحقاق لمنح قدر محدد من الوقت وفقًا للقواعد التي تحددها
- **من يرى الشاشة في القائمة:** الإجازات / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / المسؤول: إدارة كافة الطلبات (ع)؛ الإجازات / المدير (عتإح)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت

> لا توجد سجلات في هذه القائمة في نسخة الاختبار (يعرض Odoo بيانات مثال غير قابلة للفتح)، فلم تُلتقط صورة لسجل. حقول السجل موثقة أدناه من تعريف الشاشة.

![خطط الاستحقاق: قائمة السجلات](images/m397_1.jpg)

*الصورة: خطط الاستحقاق — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | المستويات | عمود | رقم صحيح؛ يُحسب آلياً (_compute_level_count) ولا يُحفظ |
| 6 | الموظفون | عمود | رقم صحيح؛ يُحسب آلياً (_compute_employee_count) ولا يُحفظ |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Show Transition Mode | Show Transition Mode | `show_transition_mode` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_show_transition_mode) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Employees | Employees | `employees_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_employee_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Name | Name | `name` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد |   |  |
| Time Type | Time Type | `work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع الوقت» (hr.work.entry.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   | Time type to be accrued |
| Accrued Gain Time | Accrued Gain Time | `accrued_gain_time` | قائمة اختيارات ثابتة | إلزامي | في نهاية فترة الاستحقاق | الخيارات: في بداية فترة الاستحقاق، في نهاية فترة الاستحقاق | يُختار من القائمة المنسدلة | التهيئة  |  |
| Is Based On Worked Time | Is Based On Worked Time | `is_based_on_worked_time` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_based_on_worked_time) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | التهيئة  | Only excludes requests where the time type is set as unpaid kind of. |
| Can Be Carryover | Can Be Carryover | `can_be_carryover` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | التهيئة  |  |
| Carry-Over Time | Carry-Over Time | `carryover_date` | قائمة اختيارات ثابتة | إلزامي | في بداية العام | الخيارات: في بداية العام، في تاريخ التخصيص، تاريخ مخصص | يُختار من القائمة المنسدلة | التهيئة  |  |
| Carryover Day | Carryover Day | `carryover_day` | قائمة اختيارات ثابتة | إلزامي بشرط | 1 | يُحسب آلياً (_compute_carryover_day) ويُحفظ؛ الخيارات: 1، 2، 3، 4، 5، 6، 7، 8، 9، 10، 11، 12 … | لا يُدخل (للعرض فقط) | التهيئة  |  |
| Carryover Month | Carryover Month | `carryover_month` | قائمة اختيارات ثابتة | إلزامي بشرط | ديسمبر | الخيارات: يناير، فبراير، مارس، أبريل، مايو، يونيو، يوليو، أغسطس، سبتمبر، أكتوبر، نوفمبر، ديسمبر | يُختار من القائمة المنسدلة | التهيئة  |  |
| Transition Mode | Transition Mode | `transition_mode` | قائمة اختيارات ثابتة | إلزامي | فورًا | الخيارات: فورًا، بعد فترة المستحق هذه | يُختار من القائمة المنسدلة | التهيئة  |  |
| Milestones | Milestones | `level_ids` | جدول أسطر تابعة | اختياري |  | من «مستوى خطة الاستحقاق» (hr.leave.accrual.level) | «إضافة سطر» داخل الجدول |  يظهر بشرط |  |
| Allowed Work Entry Type | Allowed Work Entry Type | `allowed_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_allowed_work_entry_type_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| group | إجراء برمجي `action_open_accrual_plan_employees` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`hr_holidays/models/hr_leave_accrual_plan.py`) |
| إنشاء مؤشر تقدم | إجراء برمجي `action_create_accrual_plan_level` | دائماً | لا | زر «إنشاء مؤشر تقدم»: ينشئ سجلاً. |  (`hr_holidays/models/hr_leave_accrual_plan.py`) |

#### البحث والفلاتر

- **يُبحث في:** Name
- **فلاتر جاهزة:** مؤرشف


## الإجازات / نظرة عامة

<a id="s387"></a>

### 5.12 نظرة عامة — Overview

- **المسار:** الإجازات / نظرة عامة
- **Path:** Time Off / Overview
- **البيانات:** تقويم الإجازات (`hr.leave.report.calendar`، الجدول `hr_leave_report_calendar`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** calendar
- **الهدف (من نص المساعدة في الشاشة):** لا أحد هنا؟ جميع الأشخاص الذين تبحث عنهم سيكونون يعملون في ذلك الوقت.
- **تعرض فقط:** السجلات التي تحقق الشرط `[('employee_id.active','=',True), ("state", "!=", "refuse")]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / الموظف (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط

![نظرة عامة: الشاشة](images/m387_1.jpg)

*الصورة: نظرة عامة — الشاشة*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | بحث... | زر |  |
| 4 | السابق | زر |  |
| 5 | التالي | زر |  |
| 6 | الشهر | زر |  |
| 7 | اليوم | زر |  |
| 8 | إظهار / إخفاء اللوحة الجانبية | زر |  |
| 9 |  | زر |  |
| 10 |  | زر |  |
| 11 | ديسمبر 2026 | زر |  |

#### حالات السجل

تم الإلغاء ← بانتظار الموافقة ← تم الرفض ← الموافقة الثانية ← تمت الموافقة

#### البحث والفلاتر

- **يُبحث في:** Employee، Department، Job
- **فلاتر جاهزة:** فريقي، قسمي، في إجازة اليوم، تمت الموافقة، تم الرفض، Exclude Refused، بانتظار الموافقة، الموظف، المنصب الوظيفي، نوع الوقت
- **تجميع حسب:** الموظف، المنصب الوظيفي، نوع الوقت


## الإجازات / وقتي

<a id="s385"></a>

### 5.13 أيام الإجازة — Days Off

- **المسار:** الإجازات / وقتي / أيام الإجازة
- **Path:** Time Off / My Time / Days Off
- **البيانات:** الإجازات (`hr.leave`، الجدول `hr_leave`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** calendar,list,form,activity
- **الهدف (من نص المساعدة في الشاشة):** تمكن من متابعة طلباتك.                                طريقة رائعة لمتابعة طلبات الإجازة والإجازات المرضية وحالة الموافقة.
- **تعرض فقط:** السجلات التي تحقق الشرط `[('user_id', '=', uid), ('employee_id.company_id', 'in', allowed_company_ids)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / الموظف (ع)؛ الإجازات / الموظف (تإ)؛ الإجازات / الموظف (ح)؛ الإجازات / المسؤول: إدارة كافة الطلبات (عتإح)؛ مسؤول الإجازات (ع)؛ مسؤول الإجازات (تإ)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids)]` فقط
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الموظفون / شؤون الموظفين

![أيام الإجازة: الشاشة](images/m385_1.jpg)

*الصورة: أيام الإجازة — الشاشة*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر |  |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | بحث... | زر |  |
| 5 | التقويم View | زر |  |
| 6 | القائمة View | زر |  |
| 7 | النشاط View | زر |  |
| 8 | السابق | زر |  |
| 9 | التالي | زر |  |
| 10 | السنة | زر |  |
| 11 | اليوم | زر |  |
| 12 | إظهار / إخفاء اللوحة الجانبية | زر |  |
| 13 | New Request | زر |  |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| User | User | `user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users)؛ منقول آلياً من employee_id.user_id | لا يُدخل (للعرض فقط) |  يظهر بشرط | اسم المستخدم المرتبط بالمورد لإدارة وصوله. |
| Status | Status | `state` | قائمة اختيارات ثابتة | اختياري | بانتظار الموافقة | الخيارات: بانتظار الموافقة، تم الرفض، الموافقة الثانية، تمت الموافقة، تم الإلغاء | يُختار من القائمة المنسدلة |  يظهر بشرط |  |
| Dashboard Warning Message | Dashboard Warning Message | `dashboard_warning_message` | نص قصير | اختياري |  | يُحسب آلياً (_compute_dashboard_warning_message) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Work Entry Type Increases Duration | Work Entry Type Increases Duration | `work_entry_type_increases_duration` | نص قصير | اختياري |  | يُحسب آلياً (_compute_work_entry_type_increases_duration) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Time Type | Time Type | `work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | إجازة مرضية | من «نوع الوقت» (hr.work.entry.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| Request Start Date | Request Start Date | `request_date_from` | تاريخ | إلزامي بشرط | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| Request End Date | Request End Date | `request_date_to` | تاريخ | اختياري | 2026-12-31 |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Request Date Hour From | Request Date Hour From | `request_date_hour_from` | تاريخ ووقت | إلزامي |  | يُحسب آلياً (_compute_request_date_hour_from) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Request Date Hour To | Request Date Hour To | `request_date_hour_to` | تاريخ ووقت | اختياري |  | يُحسب آلياً (_compute_request_date_hour_to) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Hour from | Hour from | `request_hour_from` | رقم عشري | اختياري |  |  | يُكتب رقماً |  يظهر بشرط |  |
| Hour to | Hour to | `request_hour_to` | رقم عشري | اختياري |  |  | يُكتب رقماً |  يظهر بشرط |  |
| Date Period Start | Date Period Start | `request_date_from_period` | قائمة اختيارات ثابتة | إلزامي بشرط | صباحاً | الخيارات: صباحاً، بعد الظهر | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Date Period End | Date Period End | `request_date_to_period` | قائمة اختيارات ثابتة | إلزامي بشرط | بعد الظهر | الخيارات: صباحاً، بعد الظهر | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Trimmed by Time Rule | Trimmed by Time Rule | `is_time_rule_trimmed` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط | Set when a time rule trims this leave's end to sub-day precision. Prevents _compute_date_from_to from snapping the end back to the schedule boundary. |
| Time Rule Time Range | Time Rule Time Range | `time_rule_time_range` | نص قصير | اختياري |  | يُحسب آلياً (_compute_time_rule_time_range) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | HH:MM → HH:MM label shown on rule-split and trimmed leaves. |
| Duration (Hours) | Duration (Hours) | `number_of_hours` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_duration) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |  يظهر بشرط | عدد ساعات طلب الإجازة. تستخدم في الحساب. |
| Duration (Days) | Duration (Days) | `number_of_days` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_duration) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | عدد أيام طلب الإجازة. تستخدم في الحساب. |
| Duration Type | Duration Type | `work_entry_type_request_unit` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من work_entry_type_id.request_unit؛ الخيارات: Full Day، نصف يوم، Custom Hours | لا يُدخل (للعرض فقط) |  يظهر بشرط | Define the minimum time off duration in which an employee can take when requesting a leave |
| All day | All day | `last_several_days` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_last_several_days) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Allowed Request Durations | Allowed Request Durations | `allowed_request_durations` | بيانات JSON | اختياري |  | يُحسب آلياً (_compute_allowed_request_durations) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Duration | Duration | `request_duration` | قائمة اختيارات ثابتة | إلزامي | Full Day | الخيارات: Full Day، صباحاً، بعد الظهر، Specific | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   |  |
| Allocation Display Warning | Allocation Display Warning | `allocation_display_warning` | نص قصير | اختياري |  | يُحسب آلياً (_compute_allocation_warning) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Description | Description | `name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_description) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Can Approve | Can Approve | `can_approve` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_approve) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Validate | Can Validate | `can_validate` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_validate) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Back To Approve | Can Back To Approve | `can_back_to_approve` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_back_to_approve) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Refuse | Can Refuse | `can_refuse` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_refuse) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Cancel | Can Cancel | `can_cancel` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_cancel) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Validation Type | Validation Type | `validation_type` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من work_entry_type_id.leave_validation_type؛ الخيارات: None، By HR Responsible، By Time Off Approver، By HR Responsible and Time Off Approver | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Supporting Document Expected | Supporting Document Expected | `work_entry_type_support_document` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من work_entry_type_id.support_document | لا يُدخل (للعرض فقط) |  يظهر بشرط | When enabled, employees will see a notice that this leave type requires a supporting document. |
| Allowed Work Entry Type | Allowed Work Entry Type | `allowed_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_allowed_work_entry_type_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| End Date | End Date | `date_to` | تاريخ ووقت | اختياري |  | يُحسب آلياً (_compute_date_from_to) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Start Date | Start Date | `date_from` | تاريخ ووقت | اختياري |  | يُحسب آلياً (_compute_date_from_to) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| موافقة | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | زر «موافقة»: يعتمد السجل. | Approve the requests.  A request goes to ``'validate'`` (see :meth:`_action_validate`) when the user can validate it, otherwise to ``'validate1'`` (first approval of a type validated twice) when the user can approve it. Time off officers can validate in one step.  :param bool check_state: ``False``  (`hr_holidays/models/hr_leave.py`) |
| اعتماد | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | زر «اعتماد»: يعتمد السجل. | Approve the requests.  A request goes to ``'validate'`` (see :meth:`_action_validate`) when the user can validate it, otherwise to ``'validate1'`` (first approval of a type validated twice) when the user can approve it. Time off officers can validate in one step.  :param bool check_state: ``False``  (`hr_holidays/models/hr_leave.py`) |
| العودة إلى الموافقة | إجراء برمجي `action_back_to_approval` | بحسب حالة السجل | لا | زر «العودة إلى الموافقة»: ينفذ الإجراء `action_back_to_approval` على «الإجازات». | Reset to ``'confirm'`` the requests the user may reset; others are ignored. (`hr_holidays/models/hr_leave.py`) |
| رفض | إجراء برمجي `action_refuse` | بحسب حالة السجل | لا | زر «رفض»: يرفض الطلب. | Refuse requests to approve or approved: the resource leaves and meetings are removed.  :raise UserError: when a request is not ``'confirm'``, ``'validate1'`` or ``'validate'`` (`hr_holidays/models/hr_leave.py`) |
| إلغاء | إجراء برمجي `action_cancel` | بحسب حالة السجل | لا | زر «إلغاء»: يلغي السجل. |  (`hr_holidays/models/hr_leave.py`) |
| calendar_today | إجراء برمجي `action_open_employee_calendar` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`hr_holidays/models/hr_leave.py`) |

#### حالات السجل

بانتظار الموافقة ← تم الرفض ← الموافقة الثانية ← تمت الموافقة ← تم الإلغاء

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** Employee، Time Type، Description، أنشطة، نوع النشاط
- **فلاتر جاهزة:** بانتظاري، Missing Document، الحالة، الموافقة الأولى، الموافقة الثانية، بانتظار الموافقة، تمت الموافقة، تم الإلغاء، تم الرفض، Overtime Entries، Source Leaves، أيام إجازتي، فريقي، قسمي، In Contract، تاريخ البدء، أنشطتي، الأنشطة المتأخرة، أنشطة اليوم، الأنشطة المستقبلية، الموظف، النوع، التاريخ
- **تجميع حسب:** الموظف، النوع، الحالة، التاريخ

#### التحققات ورسائل الخطأ المحتملة

- Forbid a time off over several versions with different working schedules.  A time off can still end up across such versions when the versions are changed after its creation (``hr.version`` then splits it, see ``hr_holidays``'s ``hr.version``). Skipped with the context key ``skip_leave_version_check` (`_check_contracts`)
- تحقق برمجي `_check_date` في `hr_holidays/models/hr_leave.py`
- تحقق برمجي `_check_date_state` في `hr_holidays/models/hr_leave.py`
- تحقق برمجي `_check_executive_employee_type` في `hr_holidays/models/hr_leave.py`
- تحقق برمجي `_check_max_absence_per_day` في `hr_holidays/models/hr_leave.py`
- قاعدة في قاعدة البيانات `hr_leave_date_check2`: The start date must be before or equal to the end date.
- قاعدة في قاعدة البيانات `hr_leave_date_check3`: The request start date must be before or equal to the request end date.
- قاعدة في قاعدة البيانات `hr_leave_duration_check`: If you want to change the number of days you should use the 'period' mode
- قاعدة في قاعدة البيانات `hr_leave_date_to_date_from_index`: 

<a id="s386"></a>

### 5.14 الطلبات — Requests

- **المسار:** الإجازات / وقتي / الطلبات
- **Path:** Time Off / My Time / Requests
- **البيانات:** مخصص الإجازات (`hr.leave.allocation`، الجدول `hr_leave_allocation`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,kanban,form,activity
- **الهدف (من نص المساعدة في الشاشة):** إنشاء طلب مخصصات جديد                                يمكنك إنشاء تخصيص جديد أو متابعة حالة الموافقة على التخصيصات الحالية.
- **تعرض فقط:** السجلات التي تحقق الشرط `[('employee_id.user_id', '=', uid)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / الموظف (ع)؛ الإجازات / الموظف (تإ)؛ الإجازات / الموظف (ح)؛ الإجازات / المسؤول: إدارة كافة الطلبات (ع)؛ الإجازات / المسؤول: إدارة كافة الطلبات (عتإح)؛ الإجازات / المدير (عتإح)؛ مسؤول الإجازات (تإ)؛ قيد على كل المستخدمين: السجلات التي تحقق `[             '\|',                 ('employee_id', '=', False),                 ('employe` فقط
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإجازات / التهيئة / خطط الاستحقاق؛ الموظفون / شؤون الموظفين

> لا توجد سجلات في هذه القائمة في نسخة الاختبار (يعرض Odoo بيانات مثال غير قابلة للفتح)، فلم تُلتقط صورة لسجل. حقول السجل موثقة أدناه من تعريف الشاشة.

![الطلبات: قائمة السجلات](images/m386_1.jpg)

*الصورة: الطلبات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | نوع الوقت | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_work_entry_type_id) ويُحفظ |
| 5 | المبلغ | عمود | نص قصير؛ يُحسب آلياً (_compute_duration_display) ولا يُحفظ؛ حقل يتيح لك رؤية مدة المخصصات بالأيام أو الساعات بناءً على type_request_unit |
| 6 | خطة الاستحقاق | عمود | اختيار سجل واحد من شاشة أخرى؛ من «خطة الاستحقاق» (hr.leave.accrual.plan) |
| 7 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: بانتظار الموافقة، تم الرفض، الموافقة الثانية، تمت الموافقة؛ تكون الحالة إلى 'بانتظار الموافقة'، عندما يتم إنشاء طلب مخصصات. تكون الحالة 'تم الرفض'، عندما يتم رفض طلب المخصصات من قِبَل المدير. تكون الحالة 'تمت الموافقة'، عندما تتم الموافقة ع |
| 8 | Activity Exception Decoration | عمود | قائمة اختيارات ثابتة؛ يُحسب آلياً (_compute_activity_exception_type) ولا يُحفظ؛ الخيارات: Alert، Error؛ نوع النشاط المستثنى في السجل. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Can Approve | Can Approve | `can_approve` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_approve) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Validation Type | Validation Type | `validation_type` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من work_entry_type_id.allocation_validation_type؛ الخيارات: None، By HR Responsible، By Time Off Approver، By HR Responsible and Time Off Approver | لا يُدخل (للعرض فقط) |  يظهر بشرط | قم بتحديد مستوى الموافقة المطلوب في حال الطلب من قِبَل الموظف             #     - لا حاجة للتصديق: تتم الموافقة على طلب الموظف تلقائياً.             #     - تتم الموافقة من قِبَل مدير الإجازات: يجب أن تتم الموافقة على طلب الموظف يدوياً             #       من ق |
| Date of the last executed accrual event (accrual, carryover date, expiring carriedover days, ...) | Date of the last executed accrual event (accrual, carryover date, expiring carriedover days, ...) | `lastcall` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Date of the last accrual allocation | Date of the last accrual allocation | `last_accrual` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Date of the closest next accrual event (accrual, carryover date, expiring carriedover days, ...) | Date of the closest next accrual event (accrual, carryover date, expiring carriedover days, ...) | `nextcall` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Number of accrued days since the last carryover | Number of accrued days since the last carryover | `yearly_accrued_days` | رقم عشري | اختياري |  |  | يُكتب رقماً |  يظهر بشرط |  |
| The number of days on previous carryover date | The number of days on previous carryover date | `previous_carryover_number_of_days` | رقم عشري | اختياري |  |  | يُكتب رقماً |  يظهر بشرط |  |
| Carried over days expiration date | Carried over days expiration date | `carried_over_days_expiration_date` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Status | Status | `state` | قائمة اختيارات ثابتة | اختياري | بانتظار الموافقة | الخيارات: بانتظار الموافقة، تم الرفض، الموافقة الثانية، تمت الموافقة | يُختار من القائمة المنسدلة |  يظهر بشرط | تكون الحالة إلى 'بانتظار الموافقة'، عندما يتم إنشاء طلب مخصصات. تكون الحالة 'تم الرفض'، عندما يتم رفض طلب المخصصات من قِبَل المدير. تكون الحالة 'تمت الموافقة'، عندما تتم الموافقة على طلب المخصصات من قِبَل المدير. |
| Description | Description | `name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_description) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Description with validity | Description with validity | `name_validity` | نص قصير | اختياري |  | يُحسب آلياً (_compute_description_validity) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Is Name Custom | Is Name Custom | `is_name_custom` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_name_custom) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Type Request Unit | Type Request Unit | `type_request_unit` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_type_request_unit) ولا يُحفظ؛ الخيارات: ساعات، نصف يوم، اليوم | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Start Date | Start Date | `date_from` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| End Date | End Date | `date_to` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| Time Type | Time Type | `work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_work_entry_type_id) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |   |  |
| Accrual Plan | Accrual Plan | `accrual_plan_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «خطة الاستحقاق» (hr.leave.accrual.plan) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Number of Days | Number of Days | `number_of_days` | رقم عشري | اختياري | 1.0 |  | يُكتب رقماً |  يظهر بشرط | المدة بالأيام. حقل مرجعي يُستخدم عند الحاجة. |
| Duration (days) | Duration (days) | `number_of_days_display` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_number_of_days_display) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | بالنسبة لتخصيص الاستحقاق، يحتوي هذا الحقل على مقدار الوقت النظري الممنوح للموظف، بسبب تاريخ بدء سابق، في التشغيل الأول للخطة. يمكن تعديل هذا يدويًا. |
| Duration (hours) | Duration (hours) | `number_of_hours` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_number_of_hours) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |  يظهر بشرط | بالنسبة لتخصيص الاستحقاق، يحتوي هذا الحقل على مقدار الوقت النظري الممنوح للموظف، بسبب تاريخ بدء سابق، في التشغيل الأول للخطة. يمكن تعديل هذا يدويًا. |
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Reasons | Reasons | `notes` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر)، وللقراءة فقط في بعض الحالات |   |  |
| Can Validate | Can Validate | `can_validate` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_validate) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Refuse | Can Refuse | `can_refuse` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_refuse) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Is Officer | Is Officer | `is_officer` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_officer) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Allowed Work Entry Type | Allowed Work Entry Type | `allowed_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_allowed_work_entry_type_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Hide Accrual Plan | Hide Accrual Plan | `hide_accrual_plan_id` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_hide_accrual_plan_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| موافقة | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | زر «موافقة»: يعتمد السجل. | Approve the allocations: validate them, or give the first approval (``'validate1'``).  :raise UserError: when the user can neither validate nor approve an allocation (`hr_holidays/models/hr_leave_allocation.py`) |
| اعتماد | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | زر «اعتماد»: يعتمد السجل. | Approve the allocations: validate them, or give the first approval (``'validate1'``).  :raise UserError: when the user can neither validate nor approve an allocation (`hr_holidays/models/hr_leave_allocation.py`) |
| رفض | إجراء برمجي `action_refuse` | بحسب حالة السجل | لا | زر «رفض»: يرفض الطلب. | Refuse the allocations.  :raise UserError: when an allocation is not ``'confirm'``, ``'validate1'`` or     ``'validate'`` (`hr_holidays/models/hr_leave_allocation.py`) |

#### حالات السجل

بانتظار الموافقة ← تم الرفض ← الموافقة الثانية ← تمت الموافقة

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** الموظف، العنوان، Department، Time Type، Accrual Plan، أنشطة، نوع النشاط
- **فلاتر جاهزة:** بانتظاري، الموافقة الأولى، الموافقة الثانية، تمت الموافقة، تم الرفض، صالح حالياً، فريقي، قسمي، رصيد إجازاتي، بدء الصلاحية، أنشطتي، الأنشطة المتأخرة، أنشطة اليوم، الأنشطة المستقبلية، المخصصات التي قد تمت الموافقة عليها أو بانتظار الموافقة، الموظفون على رأس العمل، Archived Employees، الموظف، النوع، الحالة
- **تجميع حسب:** الموظف، النوع، الحالة

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_accrual_plan_id` في `hr_holidays/models/hr_leave_allocation.py`
- تحقق برمجي `_check_accrual_plan_work_entry_type` في `hr_holidays/models/hr_leave_allocation.py`
- تحقق برمجي `_check_date_from_date_to` في `hr_holidays/models/hr_leave_allocation.py`
- Allow negative allocations only for types allowing a negative balance, within their cap.  The negative allocations of the employee and type overlapping the validity period may not exceed ``max_allowed_negative`` in total. (`_check_negative_allocation`)


## التقويم / التهيئة

<a id="s283"></a>

### 5.15 مواقع العمل — Work Locations

- **المسار:** التقويم / التهيئة / مواقع العمل
- **Path:** Calendar / Configuration / Work Locations
- **البيانات:** مكان العمل (`hr.work.location`، الجدول `hr_work_location`)
- **عدد السجلات في نسخة الاختبار:** 3
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** أنشئ موقع عمل جديد
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المدير (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ المشتريات / الطلبات / الموردون

> هذه القائمة تفتح الشاشة نفسها الموثقة في موضع آخر من هذه الوثيقة.

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Work Location | Work Location | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Work Address | Work Address | `address_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط | مطعم الريف اليمني | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Location Type | Location Type | `location_type` | قائمة اختيارات ثابتة | إلزامي | المكتب | الخيارات: المنزل، المكتب، غير ذلك | يُختار من القائمة المنسدلة |   |  |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | مطعم الريف اليمني | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Work Location


## الحضور / التقارير

<a id="s372"></a>

### 5.16 الحضور — Attendances

- **المسار:** الحضور / التقارير / الحضور
- **Path:** Attendances / Reporting / Attendances
- **البيانات:** الحضور (`hr.attendance`، الجدول `hr_attendance`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** pivot,graph
- **الهدف (من نص المساعدة في الشاشة):** تعذّر إيجاد سجلات حضور                                سوف يتم عرض تقارير حضور موظفيك هنا.
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الحضور / تعديل الحضور الذاتي (تإ)؛ الحضور / المسؤول: إدارة جميع حالات الحضور  (عتإح)؛ المسؤول: إدارة الحضور (عتإح)؛ المستخدم: يمكنه قراءة سجلات حضوره (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `['\|',('employee_id.company_id','=',False),('employee_id.company_id', 'in', company_ids)]` فقط

![الحضور: الشاشة](images/m372_1.jpg)

*الصورة: الحضور — الشاشة*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | بحث... | زر |  |
| 4 | إزالة | زر |  |
| 5 | إزالة | زر |  |
| 6 | إزالة | زر |  |
| 7 | محور View | زر |  |
| 8 | الرسم البياني View | زر |  |
| 9 | المقاييس | زر |  |
| 10 | عكس المحاور | زر |  |
| 11 | إظهار الكل | زر |  |
| 12 | تنزيل xlsx | زر |  |

#### حالات السجل

مسودة ← معتمد ← تم الرفض

#### البحث والفلاتر

- **يُبحث في:** Employee، Department، Check In، Day، Working Schedule
- **فلاتر جاهزة:** حضوري، فريقي، مسودة، معتمد، تم الرفض، في العمل، الأخطاء، تم تسجيل الخروج تلقائياً، Overtime Entries، Source Attendances، التاريخ، الموظفون على رأس العمل، الموظفون المؤرشفون، آخر 3 أشهر، الموظف، القسم، المدير، الطريقة
- **تجميع حسب:** الموظف، القسم، المدير، الطريقة، التاريخ

#### التحققات ورسائل الخطأ المحتملة

- Check that ``break_duration`` is positive, only set on closed attendances and not longer than the attendance.  :raise ValidationError: if one of these conditions is not met (`_check_break_duration`)
- Check the attendance against the other attendances of the employee.  An employee has at most one open attendance (without ``check_out``) and no overlapping attendances. Skipped when the context has ``skip_time_rules``, i.e. for the writes of the time rule pipeline, the refusal and the automatic chec (`_check_validity`)
- Check that ``check_out`` is not earlier than ``check_in``.  :raise ValidationError: if it is (`_check_validity_check_in_check_out`)

<a id="s422"></a>

### 5.17 سجل الإجازات — Time Off Ledger

- **المسار:** الحضور / التقارير / سجل الإجازات
- **Path:** Attendances / Reporting / Time Off Ledger
- **البيانات:** تقرير تحليل الحضور والإجازات (`hr.leave.attendance.report`، الجدول `hr_leave_attendance_report`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,pivot,form
- **الهدف:** عرض وإدارة سجلات «تقرير تحليل الحضور والإجازات».
- **تعرض فقط:** السجلات التي تحقق الشرط `[('employee_id.company_id', 'in', allowed_company_ids)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الحضور / المدير (ع)
- **شاشات مرتبطة:** الإجازات / وقتي / أيام الإجازة؛ الإعدادات / تقني / المورد / جداول الدوام؛ الحضور / المتابعة / لوحة المتابعة؛ الموظفون / شؤون الموظفين

![سجل الإجازات: قائمة السجلات](images/m422_1.jpg)

*الصورة: سجل الإجازات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 4 | التاريخ | عمود | تاريخ |
| 5 | الساعات المتوقعة | عمود | رقم عشري |
| 6 | ساعات العمل المقضية | عمود | رقم عشري |
| 7 | الإجازات التي تمت الموافقة عليها | عمود | رقم عشري |
| 8 | الفرق | عمود | رقم عشري؛ Worked Hours - Expected Hours + Approved Time Off |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Date | Date | `date` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |   |  |
| Worked Hours | Worked Hours | `worked_hours` | رقم عشري | اختياري |  |  | يُكتب رقماً |   |  |
| Approved Time Off | Approved Time Off | `leave_hours` | رقم عشري | اختياري |  |  | يُكتب رقماً |   |  |
| Working Schedule | Working Schedule | `schedule_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «فترة عمل المَورِد» (resource.calendar) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Expected Hours | Expected Hours | `expected_hours` | رقم عشري | اختياري |  |  | يُكتب رقماً |   |  |
| Difference | Difference | `difference_hours` | رقم عشري | اختياري |  |  | يُكتب رقماً |   | Worked Hours - Expected Hours + Approved Time Off |
| Attendances | Attendances | `attendance_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «الحضور» (hr.attendance)؛ يُحسب آلياً (_compute_leave_attendance_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) | سجلات الحضور  |  |
| Time Offs | Time Offs | `leave_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «الإجازات» (hr.leave)؛ يُحسب آلياً (_compute_leave_attendance_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) | الإجازات التي تمت الموافقة عليها  |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** الموظف، التاريخ، جدول العمل
- **فلاتر جاهزة:** ساعات العمل الناقصة، التاريخ، الشهران الماضيان، الموظفون المؤرشفون، الموظفون، القسم، المنصب الوظيفي، جدول العمل
- **تجميع حسب:** التاريخ، الموظفون، القسم، المنصب الوظيفي، جدول العمل


## الحضور / التهيئة

<a id="s379"></a>

### 5.18 أنواع الدوام — Time Types

- **المسار:** الحضور / التهيئة / أنواع الدوام
- **Path:** Attendances / Configuration / Time Types
- **البيانات:** نوع الوقت (`hr.work.entry.type`، الجدول `hr_work_entry_type`)
- **عدد السجلات في نسخة الاختبار:** 18
- **طرق العرض:** list,kanban,form
- **الهدف (من نص المساعدة في الشاشة):** إنشاء نوع وقت جديد
- **من يرى الشاشة في القائمة:** الحضور / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (ع)؛ الموظفون / المدير (عتإح)؛ الإجازات / الموظف (ع)؛ الإجازات / المدير (عتإح)؛ المستخدم: يمكنه قراءة سجلات حضوره (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('country_id', 'in', user.env.companies.mapped('country_id').ids + [False])]` فقط

![أنواع الدوام: قائمة السجلات](images/m379_1.jpg)

*الصورة: أنواع الدوام — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | الاسم | عمود | نص قصير؛ يمكن تغيير هذا الرمز، فهو لغرض العرض فقط (3 أحرف كحد أقصى) |
| 6 | الرمز | عمود | نص قصير؛ يُستخدم الرمز كمرجع في قواعد الرواتب. انتبه، قد يؤدي تغيير رمز حالي إلى نتائج غير مرغوب فيها. |
| 7 | الوصف | عمود | نص طويل |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Allocations | Allocations | `allocation_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_allocation_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Group Time Off | Group Time Off | `group_days_leave` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_group_days_leave) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط | إذا تم تعيين الحقل النشط إلى خطأ، فسيتيح لك ذلك إخفاء نوع الوقت دون إزالته. |
| الرمز | Payroll Code | `code` | نص قصير | إلزامي |  |  | يُكتب باليد |   | يُستخدم الرمز كمرجع في قواعد الرواتب. انتبه، قد يؤدي تغيير رمز حالي إلى نتائج غير مرغوب فيها. |
| يعتبر | Count As | `count_as` | قائمة اختيارات ثابتة | إلزامي | وقت العمل | الخيارات: وقت العمل، الغياب | يُختار من القائمة المنسدلة |   | يحدد ما إذا كان القيد يُحتسب كوقت عمل أم غياب. |
| Unit | Unit | `unit_of_measure` | قائمة اختيارات ثابتة | إلزامي | ساعات | الخيارات: ساعات، الأيام | يُختار من القائمة المنسدلة |   | Define if the time type will be allocated/accrued in hours or days |
| Duration Type | Duration Type | `request_unit` | قائمة اختيارات ثابتة | إلزامي | Full Day | الخيارات: Full Day، نصف يوم، Custom Hours | يُختار من القائمة المنسدلة |   | Define the minimum time off duration in which an employee can take when requesting a leave |
| Selectable in Time Off | Selectable in Time Off | `time_off_selectable` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Selectable in Working Schedule | Selectable in Working Schedule | `resource_calendar_selectable` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_resource_calendar_selectable) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Country | Country | `country_id` | اختيار سجل واحد من شاشة أخرى | اختياري | اليمن | من «res.country» (res.country) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Display Code | Display Code | `display_code` | نص قصير | اختياري |  |  | يُكتب باليد |   | يمكن تغيير هذا الرمز، فهو لغرض العرض فقط (3 أحرف كحد أقصى) |
| Color | Color | `color` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   | The color selected here will be used in every screen with the time type. |
| الموافقة | Time Off Validation | `leave_validation_type` | قائمة اختيارات ثابتة | اختياري | By HR Responsible | الخيارات: None، By HR Responsible، By Time Off Approver، By HR Responsible and Time Off Approver | يُختار من القائمة المنسدلة | الإجازات / طلبات الإجازات  |  |
| Requires Allocation | Requires Allocation | `requires_allocation` | نعم / لا (مربع اختيار) | إلزامي | True |  | ضغطة على المربع | الإجازات / التخصيص  |  |
| Allow Employee Requests | Allow Employee Requests | `employee_requests` | نعم / لا (مربع اختيار) | إلزامي |  |  | ضغطة على المربع | الإجازات / التخصيص يظهر بشرط | طلبات الأيام الإضافية المسموح بها: يمكنك طلب أيام مخصصة لنفسك.          غير مسموح بها: لا يمكن للمستخدم طلب أيام مخصصة. |
| الموافقة | Approval | `allocation_validation_type` | قائمة اختيارات ثابتة | اختياري | By HR Responsible | الخيارات: None، By HR Responsible، By Time Off Approver، By HR Responsible and Time Off Approver | يُختار من القائمة المنسدلة | الإجازات / التخصيص يظهر بشرط | قم بتحديد مستوى الموافقة المطلوب في حال الطلب من قِبَل الموظف             #     - لا حاجة للتصديق: تتم الموافقة على طلب الموظف تلقائياً.             #     - تتم الموافقة من قِبَل مدير الإجازات: يجب أن تتم الموافقة على طلب الموظف يدوياً             #       من ق |
| Allow Negative | Allow Negative | `allows_negative` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | إذا تم تحديده، يمكن أن يتجاوز طلب المستخدمين الأيام المخصصة ويمكن أن يصبح الرصيد سلبيًا. |
| Maximum Excess Amount | Maximum Excess Amount | `max_allowed_negative` | رقم صحيح | اختياري |  |  | يُكتب رقماً | الإجازات / التهيئة  | حدد الحد الأقصى لمستوى الأيام السلبية التي يمكن أن يصل إليها هذا النوع من الإجازة. يجب أن تكون القيمة 1 على الأقل. |
| Count Days as | Count Days as | `count_days_as` | قائمة اختيارات ثابتة | اختياري | Working Days | الخيارات: Working Days، Calendar Days | يُختار من القائمة المنسدلة | الإجازات / التهيئة  | If you take a leave on the whole week, worked days will result in a various number based on the working hours of the employee, calendar days will result in 7 in every case. |
| Ignore Public Holidays | Ignore Public Holidays | `include_public_holidays_in_duration` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | يجب أن يتم حساب الإجازات الرسمية ضمن مدة الإجازة عند التقدم بطلب إجازة |
| Hide On Dashboard | Hide On Dashboard | `hide_on_dashboard` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | لا يزال من الممكن تحديد المخصصات غير المرئية عند أخذ إجازة، ولكن لن يتم عرضها ببساطة على لوحة معلومات الإجازة. |
| Supporting Document Expected | Supporting Document Expected | `support_document` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | When enabled, employees will see a notice that this leave type requires a supporting document. |
| Eligible for Accrual Rate | Eligible for Accrual Rate | `elligible_for_accrual_rate` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_eligible_for_accrual_rate) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | الإجازات / التهيئة  | If checked, this time type will be taken into account for accruals computation. |
| Allow Request on Top | Allow Request on Top | `allow_request_on_top` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة يظهر بشرط | إذا تم تحديد هذه الخانة، يمكن للمستخدمين طلب إجازة أخرى بالإضافة إلى الإجازات من هذا النوع. |
| Display Time Off in Calendar | Display Time Off in Calendar | `create_calendar_meeting` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | الإجازات / التهيئة  | If this field is checked, every leave request of this type will have a corresponding entry in the calendar application. There will be no entry if this stays unchecked. |
| Rate | Rate | `amount_rate` | رقم عشري | اختياري | 1.0 |  | يُكتب رقماً | الرواتب / احتساب  | النسبة المئوية للأجور المدفوعة. للإجازة مدفوعة الأجر القياسية عيّنها إلى 100%، وللإجازة غير مدفوعة الأجر إلى 0%، أو للأجر المضاعف إلى 200%. |
| خارجي | External Code | `external_code` | نص قصير | اختياري |  |  | يُكتب باليد | الرواتب / رمز الصادرات  | استخدم هذا الكود لتصدير بياناتك إلى طرف خارجي |
| Description | Description | `description` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الرواتب  |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| calendar_today | إجراء برمجي `action_see_days_allocated` | بحسب حالة السجل | لا | ينفذ `action_see_days_allocated`. |  (`hr_holidays/models/hr_work_entry_type.py`) |
| calendar_today | إجراء برمجي `action_see_group_leaves` | بحسب حالة السجل | لا | ينفذ `action_see_group_leaves`. |  (`hr_holidays/models/hr_work_entry_type.py`) |

#### البحث والفلاتر

- **يُبحث في:** نوع الوقت
- **فلاتر جاهزة:** وقت العمل، وقت الغياب، مؤرشف، الدولة، يعتبر
- **تجميع حسب:** الدولة، يعتبر

#### التحققات ورسائل الخطأ المحتملة

- Forbid requests on top of absences. (`_check_allow_request_on_top`)
- There should be maximum one work entry type per code, per country. (`_check_code_unicity`)
- تحقق برمجي `_check_country_id` في `hr_work_entry/models/hr_work_entry_type.py`
- Working time types always count for the accruals. (`_check_elligible_for_accrual_rate`)
- Forbid changing ``count_days_as`` once requests of the type exist. (`_check_leaves_for_count_days_as`)
- Forbid changing whether public holidays count when this year's requests overlap one. (`_check_overlapping_public_holidays`)
- Forbid changing ``requires_allocation`` once requests of the type exist. (`check_allocation_requirement_edit_validity`)
- قاعدة في قاعدة البيانات `hr_work_entry_type_check_negative`: The maximum excess amount should be greater than 0. If you want to set 0, disable the negative cap instead.

<a id="s382"></a>

### 5.19 الإعدادات — Settings

- **المسار:** الحضور / التهيئة / الإعدادات
- **Path:** Attendances / Configuration / Settings
- **البيانات:** تهيئة الإعدادات (`res.config.settings`، الجدول `res_config_settings`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «تهيئة الإعدادات».
- **من يرى الشاشة في القائمة:** الحضور / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإ)
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإعدادات / الترجمات / اللغات؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / البريد الإلكتروني / رسائل البريد الإلكتروني الموجزة؛ الإعدادات / تقني / البريد الإلكتروني / نطاقات الألقاب؛ الإعدادات / تقني / المورد / جداول الدوام؛ الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / قوالب الرسائل النصية القصيرة؛ الإعدادات / تقني / هيكل قاعدة البيانات / المرفقات؛ الإعدادات / تقني / واجهة المستخدم / أدوات العرض

![الإعدادات: السجل](images/m382_1.jpg)

*الصورة: الإعدادات — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | حفظ | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Is Root Company | Is Root Company | `is_root_company` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_root_company) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Number of Active Users | Number of Active Users | `active_user_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_active_user_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Number of Languages | Number of Languages | `language_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_language_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | مطعم الريف اليمني | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Company Name | Company Name | `company_name` | نص قصير | اختياري |  | منقول آلياً من company_id.display_name | لا يُدخل (للعرض فقط) |   |  |
| Company Informations | Company Informations | `company_informations` | نص طويل | اختياري |  | يُحسب آلياً (_compute_company_informations) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Number of Companies | Number of Companies | `company_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_company_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Document Template | Document Template | `external_report_layout_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «أداة العرض» (ir.ui.view)؛ منقول آلياً من company_id.external_report_layout_id | لا يُدخل (للعرض فقط) |   |  |
| Email Button Text | Email Button Text | `email_primary_color` | نص قصير | اختياري |  | منقول آلياً من company_id.email_primary_color | لا يُدخل (للعرض فقط) |   |  |
| Email Button Color | Email Button Color | `email_secondary_color` | نص قصير | اختياري |  | منقول آلياً من company_id.email_secondary_color | لا يُدخل (للعرض فقط) |   |  |
| Weight unit of measure | Weight unit of measure | `product_weight_in_lbs` | قائمة اختيارات ثابتة | اختياري | كيلوجرام (كجم) | الخيارات: كيلوجرام (كجم)، رطل (lb) | يُختار من القائمة المنسدلة |   |  |
| Volume unit of measure | Volume unit of measure | `product_volume_volume_in_cubic_feet` | قائمة اختيارات ثابتة | اختياري | متر مكعب (m³) | الخيارات: متر مكعب (m³)، قدم مكعب (ft³) | يُختار من القائمة المنسدلة |   |  |
| Use Custom Email Servers | Use Custom Email Servers | `external_email_server_default` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Alias Domain | Alias Domain | `alias_domain_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نطاق البريد الإلكتروني» (mail.alias.domain)؛ منقول آلياً من company_id.alias_domain_id | لا يُدخل (للعرض فقط) |   | إذا قمت بإعداد نطاق البريد الإلكتروني catch-all المعاد توجيهه إلى خادم النظام، فأدخل اسم النطاق هنا. |
| Support Gmail Authentication | Support Gmail Authentication | `module_google_gmail` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Gmail Client Id | Gmail Client Id | `google_gmail_client_identifier` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Gmail Client Secret | Gmail Client Secret | `google_gmail_client_secret` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Support Outlook Authentication | Support Outlook Authentication | `module_microsoft_outlook` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Outlook Client Id | Outlook Client Id | `microsoft_outlook_client_identifier` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Outlook Client Secret | Outlook Client Secret | `microsoft_outlook_client_secret` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Digest Emails | Digest Emails | `digest_emails` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Digest Email | Digest Email | `digest_id` | اختيار سجل واحد من شاشة أخرى | اختياري | موجزك الدوري من النظام | من «الموجز» (digest.digest) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Restrict Template Rendering | Restrict Template Rendering | `restrict_template_rendering` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   | سيظل بوسع المستخدمين تكوين القوالب.  ولكن، وحدها أدوات تعديل قوالب البريد الإلكتروني ستكون قادرة على إنشاء قوالب جديدة ديناميكية أو تعديل القوالب الموجودة. |
| Use Klipy API | Use Klipy API | `use_tenor_api` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | If you want to use Klipy API to share GIFs in conversations. |
| Klipy API key | Klipy API key | `tenor_api_key` | نص قصير | إلزامي |  |  | يُكتب باليد |  يظهر بشرط | Add a Klipy GIF API key to enable GIFs support. https://docs.klipy.com/getting-started |
| Use Google Translate API | Use Google Translate API | `use_google_translate_api` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | If you want to use Google Translate API to enable message translation. |
| Message Translation API Key | Message Translation API Key | `google_translate_api_key` | نص قصير | إلزامي |  |  | يُكتب باليد |  يظهر بشرط | يتطلب مفتاح Google API صالح لتمكين ترجمة الرسائل.  https://cloud.google.com/translate/docs/setup |
| Use Call Server | Use Call Server | `use_call_server` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | If you want to use your own SFU or ICE servers for video calls. |
| Use SFU server | Use SFU server | `use_sfu_server` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | إذا كنت ترغب في إعداد خادم SFU لإجراء مكالمات جماعية كبيرة. |
| SFU Server URL | SFU Server URL | `sfu_server_url` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| SFU Server key | SFU Server key | `sfu_server_key` | نص قصير | اختياري |  |  | يُكتب باليد |   | مفتاح Base64 مشفر |
| Use Custom SFU Bundle | Use Custom SFU Bundle | `use_custom_sfu_client` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Use Twilio ICE servers | Use Twilio ICE servers | `use_twilio_rtc_servers` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | إذا أردت استخدام twilio كمزود خادم TURN/STUN |
| SID | Account SID | `twilio_account_sid` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Token | Account Auth Token | `twilio_account_token` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| SMS | SMS | `module_sms` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Partner Autocomplete | Partner Autocomplete | `module_partner_autocomplete` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Customer Account | Customer Account | `auth_signup_uninvited` | قائمة اختيارات ثابتة | إلزامي | تسجيل مجاني | الخيارات: بدعوة، تسجيل مجاني | يُختار من القائمة المنسدلة |   |  |
| Enable password reset from Login page | Enable password reset from Login page | `auth_signup_reset_password` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Customer API Keys | Customer API Keys | `portal_allow_api_keys` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Enforce two-factor authentication | Enforce two-factor authentication | `auth_totp_enforce` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Two-factor authentication enforcing policy | Two-factor authentication enforcing policy | `auth_totp_policy` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: الموظفين فقط، كافة المستخدمين | يُختار من القائمة المنسدلة |   |  |
| Allow users to import data from CSV/XLS/XLSX/ODS files | Allow users to import data from CSV/XLS/XLSX/ODS files | `module_base_import` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Show Effect | Show Effect | `show_effect` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Web App Name | Web App Name | `web_app_name` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Use external authentication providers (OAuth) | Use external authentication providers (OAuth) | `module_auth_oauth` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Barcode Database | Barcode Database | `module_product_barcodelookup` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| LDAP Authentication | LDAP Authentication | `module_auth_ldap` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Unsplash Image Library | Unsplash Image Library | `module_web_unsplash` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Access Key | Access Key | `unsplash_access_key` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Application ID | Application ID | `unsplash_app_id` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| GeoLocalize | GeoLocalize | `module_base_geolocalize` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| API | API | `geoloc_provider_id` | اختيار سجل واحد من شاشة أخرى | اختياري | Open Street Map | من «base.geo_provider» (base.geo_provider) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Technical Name | Technical Name | `geoloc_provider_techname` | نص قصير | اختياري |  | منقول آلياً من geoloc_provider_id.tech_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Google Map API Key | Google Map API Key | `geoloc_provider_googlemap_key` | نص قصير | اختياري |  |  | يُكتب باليد |   | قم بزيارة https://developers.google.com/maps/documentation/geocoding/get-api-key للمزيد من المعلومات. |
| reCAPTCHA | reCAPTCHA | `module_google_recaptcha` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Cloudflare Turnstile | Cloudflare Turnstile | `module_website_cf_turnstile` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Google Address Autocomplete | Google Address Autocomplete | `module_google_address_autocomplete` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Google Places API Key | Google Places API Key | `google_places_api_key` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Profiling enabled until | Profiling enabled until | `profiling_enabled_until` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |   |  |
| Allow the users to synchronize their calendar with Outlook Calendar | Allow the users to synchronize their calendar with Outlook Calendar | `module_microsoft_calendar` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Allow the users to synchronize their calendar  with Google Calendar | Allow the users to synchronize their calendar  with Google Calendar | `module_google_calendar` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Levels of Approvals * | Levels of Approvals * | `po_double_validation` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.po_double_validation؛ الخيارات: تأكيد أوامر الشراء في خطوة واحدة، احصل على مستويين من الموافقة لتأكيد أمر شراء | لا يُدخل (للعرض فقط) |  يظهر بشرط | قم بتوفير آلية التصديق المزدوج للمشتريات |
| Company Currency | Company Currency | `company_currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Purchase Order Modification * | Purchase Order Modification * | `po_lock` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.po_lock؛ الخيارات: السماح بتعديل أوامر الشراء، أوامر الشراء المؤكّدة غير قابلة للتحرير | لا يُدخل (للعرض فقط) |  يظهر بشرط | تعديل أمر الشراء المستخدم عندما ترغب في جعل أمر الشراء قابلاً للتحرير بعد تأكيده |
| Purchase Order Approval | Purchase Order Approval | `po_order_approval` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Minimum Amount | Minimum Amount | `po_double_validation_amount` | مبلغ مالي | اختياري |  | منقول آلياً من company_id.po_double_validation_amount | لا يُدخل (للعرض فقط) |   | المبلغ الأدنى الذي يتطلب التصديق المزدوج |
| Lock Confirmed Orders | Lock Confirmed Orders | `lock_confirmed_po` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Purchase Warnings | Purchase Warnings | `group_warning_purchase` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Purchase Agreements | Purchase Agreements | `module_purchase_requisition` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Receipt Reminder | Receipt Reminder | `group_send_reminder` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   | السماح بإرسال رسائل البريد الإلكتروني تلقائياً لتذكير مورّدك بتاريخ الإيصال |
| Purchase Alternative | Purchase Alternative | `module_purchase_alternative` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| المطابقة الثلاثية | 3-way matching: purchases, receptions and bills | `module_account_3way_match` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Variants | Variants | `group_product_variant` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Purchase Grid Entry | Purchase Grid Entry | `module_purchase_product_matrix` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Units of Measure & Packagings | Units of Measure & Packagings | `group_uom` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Is the Sale Module Installed | Is the Sale Module Installed | `is_installed_sale` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط |  |
| Dropshipping | Dropshipping | `module_stock_dropshipping` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Replenish on Order (MTO) | Replenish on Order (MTO) | `replenish_on_order` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_replenish_on_order) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Packages | Packages | `group_stock_tracking_lot` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Batch, Wave & Cluster Transfers | Batch, Wave & Cluster Transfers | `group_stock_picking_batch` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Warnings for Stock | Warnings for Stock | `group_warning_stock` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| سياسة الشحن | Picking Policy | `picking_policy` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من company_id.picking_policy؛ الخيارات: في أقرب وقت ممكن، مع الطلبات المتأخرة، عندما تكون كافة الأصناف جاهزة | لا يُدخل (للعرض فقط) |   |  |
| Quality | Quality | `module_quality_control` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Quality Worksheet | Quality Worksheet | `module_quality_control_worksheet` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Day of the month | Day of the month | `annual_inventory_day` | رقم صحيح | اختياري |  | منقول آلياً من company_id.annual_inventory_day | لا يُدخل (للعرض فقط) |   | اليوم من الشهر الذي يجب أن يحدث فيه المخزون السنوي. إذا كانت القيمة صفر أو سالبة، سيتم اختيار اليوم الأول من الشهر.          إذا كانت القيمة أكبر من آخر يوم في الشهر، سيتم اختيار آخر يوم من الشهر. |
| Annual Inventory Month | Annual Inventory Month | `annual_inventory_month` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.annual_inventory_month؛ الخيارات: يناير، فبراير، مارس، أبريل، مايو، يونيو، يوليو، أغسطس، سبتمبر، أكتوبر، نوفمبر، ديسمبر | لا يُدخل (للعرض فقط) |   | شهر المخزون السنوي للأصناف التي ليست في موقع مع تاريخ مخزون دوري. قم بتعيين بلا شهر إذا لم يمن هناك مخزون سنوي. |
| Barcode Scanner | Barcode Scanner | `module_stock_barcode` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Stock Barcode Database | Stock Barcode Database | `module_stock_barcode_barcodelookup` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Delivery Methods | Delivery Methods | `module_delivery` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Transport Management | Transport Management | `module_stock_fleet` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Email Confirmation picking | Email Confirmation picking | `stock_move_email_validation` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.stock_move_email_validation | لا يُدخل (للعرض فقط) |   |  |
| Stock Text Validation with stock move | Stock Text Validation with stock move | `stock_text_confirmation` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.stock_text_confirmation | لا يُدخل (للعرض فقط) |   |  |
| SMS Confirmation | SMS Confirmation | `module_stock_sms` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Stock Text Validation type | Stock Text Validation type | `stock_confirmation_type` | قائمة اختيارات ثابتة | إلزامي بشرط |  | منقول آلياً من company_id.stock_confirmation_type؛ الخيارات: الرسائل النصية القصيرة | لا يُدخل (للعرض فقط) |   |  |
| SMS Template | SMS Template | `stock_sms_confirmation_template_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «قوالب الرسائل النصية القصيرة» (sms.template)؛ منقول آلياً من company_id.stock_sms_confirmation_template_id | لا يُدخل (للعرض فقط) |   | رسالة نصية قصيرة يتم إرسالها إلى العميل بمجرد أن قد تم توصيل الطلب. |
| Signature | Signature | `group_stock_sign_delivery` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Lots & Serial Numbers | Lots & Serial Numbers | `group_stock_production_lot` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Print GS1 Barcodes for Lots & Serial Numbers | Print GS1 Barcodes for Lots & Serial Numbers | `group_stock_lot_print_gs1` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Separator | Separator | `barcode_separator` | نص قصير | اختياري | , |  | يُكتب باليد |   | الحرف (الأحرف) المستخدمة لفصل البيانات الموجودة داخل باركود مجمع (أي باركود يحتوي على ترميزات باركود متعددة) |
| Expiration Dates | Expiration Dates | `module_product_expiry` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | قم بتتبع التواريخ التالية في أرقام الدفعات والأرقام التسلسلية: يُفضل الاستخدام قبل، تاريخ الإزالة، تاريخ انتهاء الحياة، التنبيه. يتم تعيين التواريخ المماثلة لهذه تلقائياً عند إنشاء رقم الدفعة/الرقم التسلسلي بناءً على القيم المحددة في الصنف (بالأيام). |
| Display Lots & Serial Numbers on Delivery Slips | Display Lots & Serial Numbers on Delivery Slips | `group_lot_on_delivery_slip` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Consignment | Consignment | `group_stock_tracking_owner` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Landed Costs | Landed Costs | `module_stock_landed_costs` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | قم بتطبيق التكاليف المُضافة على عمليات الاستلام وقسمها بين الأصناف لتحديث سعر تكلفتها. |
| Display Lots & Serial Numbers on Invoices | Display Lots & Serial Numbers on Invoices | `group_lot_on_invoice` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Storage Locations | Storage Locations | `group_stock_multi_locations` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | حفظ الأصناف في أماكن محددة في مخزنك (كالصناديق، الأرفف) ولتتمكن من تتبع المخزون بناء عليه. |
| Multi-Step Routes | Multi-Step Routes | `group_stock_adv_location` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | قم بإضافة وتخصيص عمليات المسارات لمعالجة حركات الصنف في مخزنك (مخازنك): مثال: تفريغ > مراقبة الجودة > مخزون الأصناف القادمة، استلام > تغليف > الشحن للأصناف الصادرة.   بإمكانك أيضا تعيين استراتيجيات تخزين في مواقع المخازن حتى تتمكن من إرسال الأصناف الصادرة إلى  |
| Replenishment Horizon | Replenishment Horizon | `horizon_days` | رقم صحيح | اختياري |  | منقول آلياً من company_id.horizon_days | لا يُدخل (للعرض فقط) |   | اضبط الأفق الزمني لتفعيل قواعد إعادة الطلب مبكرًا للحصول على                                 وقت كافٍ لإعادة التزويد وتجنّب التأخير، أو فعّلها في الوقت المحدد تمامًا                                 ('0 يوم') لتجنّب تكدّس المخزون. |
| Days to Purchase | Days to Purchase | `days_to_purchase` | رقم صحيح | اختياري |  | منقول آلياً من company_id.days_to_purchase | لا يُدخل (للعرض فقط) |   | الأيام المطلوبة لتأكيد أمر شراء. قم بتحديد متى يجب تصديق أمر الشراء |
| MRP Work Orders | MRP Work Orders | `group_mrp_routings` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Subcontracting | Subcontracting | `module_mrp_subcontracting` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Unlock Manufacturing Orders | Unlock Manufacturing Orders | `group_unlocked_by_default` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| By-Products | By-Products | `group_mrp_byproducts` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Master Production Schedule | Master Production Schedule | `module_mrp_mps` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Country Code | Country Code | `country_code` | نص قصير | اختياري |  | منقول آلياً من company_id.account_fiscal_country_id.code | لا يُدخل (للعرض فقط) |  يظهر بشرط | كود الدولة حسب المعيار الدولي أيزو المكون من حرفين. يمكنك استخدام هذا الحقل لإجراء بحث سريع. |
| Company has a chart of accounts | Company has a chart of accounts | `has_chart_of_accounts` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_has_chart_of_accounts) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Has Accounting Entries | Has Accounting Entries | `has_accounting_entries` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_has_chart_of_accounts) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Chart Template | Chart Template | `chart_template` | قائمة اختيارات ثابتة | إلزامي بشرط | دليل الحسابات العامة (أساسية) | الخيارات: دليل الحسابات العامة (أساسية)، 🇦🇪 الإمارات العربية المتحدة، 🇦🇷 الأرجنتين - Argentine Generic Chart of Accounts for Registered Accountants، 🇦🇷 الأرجنتي | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   |  |
| PEPPOL Invoicing | PEPPOL Invoicing | `module_account_peppol` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Not Subject to VAT | Not Subject to VAT | `vat_disabled` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.vat_disabled | لا يُدخل (للعرض فقط) |   |  |
| Default Sale Tax | Default Sale Tax | `sale_tax_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الضريبة» (account.tax)؛ منقول آلياً من company_id.account_sale_tax_id | لا يُدخل (للعرض فقط) |   |  |
| Default Purchase Tax | Default Purchase Tax | `purchase_tax_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الضريبة» (account.tax)؛ منقول آلياً من company_id.account_purchase_tax_id | لا يُدخل (للعرض فقط) |   |  |
| Default Sales Price Include | Default Sales Price Include | `account_price_include` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من company_id.account_price_include؛ الخيارات: شامل الضريبة، غير شامل الضريبة | لا يُدخل (للعرض فقط) |   | خطأ في ما إذا كان سعر البيع المستخدم في الصنف والفواتير مع هذه الشركة يشمل ضرائبها. |
| Tax calculation rounding method | Tax calculation rounding method | `tax_calculation_rounding_method` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.tax_calculation_rounding_method؛ الخيارات: التقريب حسب الضريبة، التقريب لكل بند | لا يُدخل (للعرض فقط) |   |  |
| AvaTax | AvaTax | `module_account_avatax` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Verify VAT Numbers | Verify VAT Numbers | `vat_check_vies` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.vat_check_vies | لا يُدخل (للعرض فقط) |   |  |
| Cash Basis | Cash Basis | `tax_exigibility` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.tax_exigibility | لا يُدخل (للعرض فقط) |   |  |
| Tax Cash Basis Journal | Tax Cash Basis Journal | `tax_cash_basis_journal_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «دفتر اليومية» (account.journal)؛ منقول آلياً من company_id.tax_cash_basis_journal_id | لا يُدخل (للعرض فقط) |   |  |
| Base Tax Received Account | Base Tax Received Account | `account_cash_basis_base_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_cash_basis_base_account_id | لا يُدخل (للعرض فقط) |   | الحساب الذي سيُضبط حسب البنود المذكورة في قيد يومية حركة النقد ويُستخدم لتتبع الضريبة المفروضة على المبلغ الأساسي. |
| Fiscal Country Code | Fiscal Country Code | `account_fiscal_country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country)؛ منقول آلياً من company_id.account_fiscal_country_id | لا يُدخل (للعرض فقط) |   | الدولة التي تُستخدَم التقارير الضريبية منها لهذه الشركة |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) |   | العملة الرئيسية للشركة. |
| Multi-Currencies | Multi-Currencies | `group_multi_currency` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط | يتيح لك العمل في بيئة متعددة العملات |
| Automatic Currency Rates | Automatic Currency Rates | `module_currency_rate_live` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Snailmail | Snailmail | `module_snailmail_account` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Customer Addresses | Customer Addresses | `group_sale_delivery_address` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Total Rounding | Total Rounding | `group_cash_rounding` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Intrastat | Intrastat | `module_account_intrastat` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Default incoterm | Default incoterm | `incoterm_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الشروط التجارية» (account.incoterms)؛ منقول آلياً من company_id.incoterm_id | لا يُدخل (للعرض فقط) |   | الشروط التجارية الدولية هي مجموعة من الشروط والأحكام مسبقة الإعداد، وتستخدم عادة في المعاملات الدولية. |
| Sale Receipt | Sale Receipt | `show_sale_receipts` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Default Terms & Conditions | Default Terms & Conditions | `use_invoice_terms` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Terms & Conditions format | Terms & Conditions format | `terms_type` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.terms_type؛ الخيارات: إضافة ملاحظة، أضف رابطاً لصفحة ويب | لا يُدخل (للعرض فقط) |   |  |
| Terms & Conditions | Terms & Conditions | `invoice_terms` | نص منسق | اختياري |  | منقول آلياً من company_id.invoice_terms | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Display preview button | Display preview button | `preview_ready` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_terms_preview) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Sales Credit Limit | Sales Credit Limit | `account_use_credit_limit` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.account_use_credit_limit | لا يُدخل (للعرض فقط) |   | تمكين الحد الائتماني للشركاء. |
| Default Credit Limit | Default Credit Limit | `account_default_credit_limit` | رقم عشري | اختياري |  | منقول آلياً من company_id.account_credit_limit | لا يُدخل (للعرض فقط) |   | هذا هو الحد الائتماني الافتراضي الذي سيتم استخدامه للشركاء الذين لا يملكون حداً محدداً. |
| Total amount of invoice in words | Total amount of invoice in words | `display_invoice_amount_total_words` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.display_invoice_amount_total_words | لا يُدخل (للعرض فقط) |   |  |
| Taxes in company currency | Taxes in company currency | `display_invoice_tax_company_currency` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.display_invoice_tax_company_currency | لا يُدخل (للعرض فقط) |   |  |
| سداد الفاتورة إلكترونياً | Pay Invoices Online | `pay_invoices_online` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| أضف رابط رمز QR إلى ملف PDF | Display Link QR-code | `link_qr_code` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.link_qr_code | لا يُدخل (للعرض فقط) |   |  |
| Use batch payments | Use batch payments | `module_account_batch_payment` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | يتيح لك ذلك تجميع الدفعات في دفعة واحدة لتسهيل عملية التسوية. - سوف يقوم بتثبيت التطبيق account_batch_payment. |
| Use SEPA Direct Debit | Use SEPA Direct Debit | `module_account_sepa_direct_debit` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Display SEPA QR-code | Display SEPA QR-code | `qr_code` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.qr_code | لا يُدخل (للعرض فقط) |   |  |
| Auto-validate bills | Auto-validate bills | `autopost_bills` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.autopost_bills | لا يُدخل (للعرض فقط) |   |  |
| Allow check printing and deposits | Allow check printing and deposits | `module_account_check_printing` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| SEPA Credit Transfer / ISO20022 | SEPA Credit Transfer / ISO20022 | `module_account_iso20022` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Document Digitization | Document Digitization | `module_account_extract` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Currency Exchange Journal | Currency Exchange Journal | `currency_exchange_journal_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «دفتر اليومية» (account.journal)؛ منقول آلياً من company_id.currency_exchange_journal_id | لا يُدخل (للعرض فقط) |   | دفتر اليومية المحاسبي حيث تُسجل فروق أسعار الصرف التلقائية |
| Gain Exchange Rate Account | Gain Exchange Rate Account | `income_currency_exchange_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.income_currency_exchange_account_id | لا يُدخل (للعرض فقط) |   |  |
| Loss Exchange Rate Account | Loss Exchange Rate Account | `expense_currency_exchange_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.expense_currency_exchange_account_id | لا يُدخل (للعرض فقط) |   |  |
| Bank Suspense | Bank Suspense | `account_journal_suspense_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_journal_suspense_account_id | لا يُدخل (للعرض فقط) |   | يتم ترحيل الحركات المصرفية تلقائياً بمجرد الاستيراد أو المزامنة. الطرف المقابل لهذه الحركات هو حساب المتعلقات المصرفية. تستبدل عملية المطابقة حساب المتعلقات بالحساب النهائي. |
| Internal Transfer | Internal Transfer | `transfer_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.transfer_account_id | لا يُدخل (للعرض فقط) |   | يُستخدم الحساب الوسيط عند الانتقال من حساب سيولة إلى آخر. |
| Customer Invoices Discounts Account | Customer Invoices Discounts Account | `account_discount_expense_allocation_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_discount_expense_allocation_id | لا يُدخل (للعرض فقط) |   |  |
| Vendor Bills Discounts Account | Vendor Bills Discounts Account | `account_discount_income_allocation_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_discount_income_allocation_id | لا يُدخل (للعرض فقط) |   |  |
| Early Discount Gain | Early Discount Gain | `account_journal_early_pay_discount_gain_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_journal_early_pay_discount_gain_account_id | لا يُدخل (للعرض فقط) |   | حساب لفرق المبلغ بعد منح تخفيض الدخل |
| Early Discount Loss | Early Discount Loss | `account_journal_early_pay_discount_loss_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_journal_early_pay_discount_loss_account_id | لا يُدخل (للعرض فقط) |   | حساب لفرق المبلغ بعد منح تخفيض المصروفات |
| Income Account | Income Account | `income_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.income_account_id | لا يُدخل (للعرض فقط) |   | سوف يتم استخدام هذا الحساب عند اعتماد فاتورة عميل. |
| Expense Account | Expense Account | `expense_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.expense_account_id | لا يُدخل (للعرض فقط) |   | يتم احتساب المصروفات عند اعتماد فاتورة مورّد، إلا عند استخدام نظام المحاسبة الأنجلو-ساكسونية مع التقييم الدائم للمخزون، في هذه الحالة، تُحتسب المصروفات (حساب تكلفة السلع المباعة) عند اعتماد فاتورة العميل. |
| Import .qif files | Import .qif files | `module_account_bank_statement_import_qif` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Analytic Accounting | Analytic Accounting | `group_analytic_accounting` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Budget Management | Budget Management | `module_account_budget` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Allow Product Margin | Allow Product Margin | `module_product_margin` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Restricted Audit Trail | Restricted Audit Trail | `restrictive_audit_trail` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.restrictive_audit_trail | لا يُدخل (للعرض فقط) |   | قم بتمكين هذا الخيار لمنع حذف السجلات المتعلقة بحركة القيد |
| PEPPOL eligible | PEPPOL eligible | `is_account_peppol_eligible` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_account_peppol_eligible) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Storno accounting | Storno accounting | `account_storno` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.account_storno | لا يُدخل (للعرض فقط) |   |  |
| Quick encoding | Quick encoding | `quick_edit_mode_enabled` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.quick_edit_mode_enabled | لا يُدخل (للعرض فقط) |   |  |
| Quick Edit Mode | Quick Edit Mode | `quick_edit_mode` | قائمة اختيارات ثابتة | إلزامي بشرط |  | منقول آلياً من company_id.quick_edit_mode؛ الخيارات: فواتير العملاء، فواتير المشتريات، فواتير العملاء والموردين | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Document's sequence editable | Document's sequence editable | `document_sequence_editable` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.document_sequence_editable | لا يُدخل (للعرض فقط) |   |  |
| Review data | Review data | `set_to_review_documents` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.set_to_review_documents | لا يُدخل (للعرض فقط) |   |  |
| Company Working Hours | Company Working Hours | `resource_calendar_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «فترة عمل المَورِد» (resource.calendar)؛ منقول آلياً من company_id.resource_calendar_id | لا يُدخل (للعرض فقط) |   |  |
| Company Timezone | Company Timezone | `company_tz` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من company_id.tz؛ الخيارات: Africa/Abidjan، Africa/Accra، Africa/Addis_Ababa، Africa/Algiers، Africa/Asmara، Africa/Bamako، Africa/Bangui، Africa/Ba | لا يُدخل (للعرض فقط) |   |  |
| Based on attendances | Based on attendances | `hr_presence_control_attendance` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.hr_presence_control_attendance | لا يُدخل (للعرض فقط) |   |  |
| Based on user status in system | Based on user status in system | `hr_presence_control_login` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.hr_presence_control_login | لا يُدخل (للعرض فقط) |   |  |
| Advanced Presence Control | Advanced Presence Control | `module_hr_presence` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Based on number of emails sent | Based on number of emails sent | `hr_presence_control_email` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.hr_presence_control_email | لا يُدخل (للعرض فقط) |   |  |
| Based on IP Address | Based on IP Address | `hr_presence_control_ip` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.hr_presence_control_ip | لا يُدخل (للعرض فقط) |   |  |
| # emails to send | # emails to send | `hr_presence_control_email_amount` | رقم صحيح | اختياري |  | منقول آلياً من company_id.hr_presence_control_email_amount | لا يُدخل (للعرض فقط) |   |  |
| Valid IP addresses | Valid IP addresses | `hr_presence_control_ip_list` | نص قصير | اختياري |  | منقول آلياً من company_id.hr_presence_control_ip_list | لا يُدخل (للعرض فقط) |   |  |
| Skills Management | Skills Management | `module_hr_skills` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Contract Expiry Notice Period | Contract Expiry Notice Period | `contract_expiration_notice_period` | رقم صحيح | اختياري |  | منقول آلياً من company_id.contract_expiration_notice_period | لا يُدخل (للعرض فقط) |   |  |
| Work Permit Expiry Notice Period | Work Permit Expiry Notice Period | `work_permit_expiration_notice_period` | رقم صحيح | اختياري |  | منقول آلياً من company_id.work_permit_expiration_notice_period | لا يُدخل (للعرض فقط) |   |  |
| Attendance Validation | Attendance Validation | `attendance_validation` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.attendance_validation؛ الخيارات: أيام العمل تُعتمد تلقائياً، أيام العمل تحتاج اعتماداً يدوياً، أيام العمل تحتاج اعتماداً إذا خرجت عن ه | لا يُدخل (للعرض فقط) |   |  |
| Validation Tolerance (Hours) | Validation Tolerance (Hours) | `attendance_validation_tolerance` | رقم عشري | اختياري |  | منقول آلياً من company_id.attendance_validation_tolerance | لا يُدخل (للعرض فقط) |   |  |
| Automatic Check Out | Automatic Check Out | `auto_check_out` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.auto_check_out | لا يُدخل (للعرض فقط) |   |  |
| Auto Check Out Mode | Auto Check Out Mode | `auto_check_out_mode` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.auto_check_out_mode؛ الخيارات: هامش السماح، وقت محدد | لا يُدخل (للعرض فقط) |   |  |
| Auto Check Out Tolerance | Auto Check Out Tolerance | `auto_check_out_tolerance` | رقم عشري | اختياري |  | منقول آلياً من company_id.auto_check_out_tolerance | لا يُدخل (للعرض فقط) |   |  |
| Auto Check Out Specific Time | Auto Check Out Specific Time | `auto_check_out_specific_time` | رقم عشري | اختياري |  | منقول آلياً من company_id.auto_check_out_specific_time | لا يُدخل (للعرض فقط) |   |  |
| Single Check-In Attendance System | Single Check-In Attendance System | `single_check_in` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.single_check_in | لا يُدخل (للعرض فقط) |   |  |
| Absence Management | Absence Management | `absence_management` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.absence_management | لا يُدخل (للعرض فقط) |   |  |
| Attendance From Systray | Attendance From Systray | `attendance_from_systray` | نعم / لا (مربع اختيار) | إلزامي |  | منقول آلياً من company_id.attendance_from_systray | لا يُدخل (للعرض فقط) |   |  |
| Device & Location Tracking | Device & Location Tracking | `attendance_device_tracking` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.attendance_device_tracking | لا يُدخل (للعرض فقط) |   |  |
| Take Pictures on Check-In | Take Pictures on Check-In | `attendance_capture_check_in` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.attendance_capture_check_in | لا يُدخل (للعرض فقط) |   |  |
| Break Management on Checkout | Break Management on Checkout | `attendance_break_management` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.attendance_break_management | لا يُدخل (للعرض فقط) |   | عند التفعيل يستطيع الموظفون تسجيل إجمالي مدة استراحتهم بعد الانصراف. |
| Attendance Time Type | Attendance Time Type | `attendance_work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ منقول آلياً من company_id.attendance_work_entry_type_id | لا يُدخل (للعرض فقط) |   | Work entry type assigned to attendances and read by the time rule engine. |
| Attendance Mode | Attendance Mode | `attendance_kiosk_mode` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.attendance_kiosk_mode؛ الخيارات: الباركود / RFID، الباركود / رقاقات RFID والتحديد التلقائي، اختيار يدوي | لا يُدخل (للعرض فقط) |   |  |
| Attendance Kiosk Delay | Attendance Kiosk Delay | `attendance_kiosk_delay` | رقم صحيح | إلزامي |  | منقول آلياً من company_id.attendance_kiosk_delay | لا يُدخل (للعرض فقط) |   |  |
| Barcode Source | Barcode Source | `attendance_barcode_source` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من company_id.attendance_barcode_source؛ الخيارات: الماسح الضوئي، الكاميرا الأمامية، الكاميرا الخلفية | لا يُدخل (للعرض فقط) |   |  |
| Attendance Kiosk Url | Attendance Kiosk Url | `attendance_kiosk_url` | نص قصير | اختياري |  | منقول آلياً من company_id.attendance_kiosk_url | لا يُدخل (للعرض فقط) |   |  |
| Employee PIN Identification | Employee PIN Identification | `attendance_kiosk_use_pin` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.attendance_kiosk_use_pin | لا يُدخل (للعرض فقط) |   |  |
| Is Kiosk Mode | Is Kiosk Mode | `use_kiosk_mode` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط |  |
| Pos Selectable Categ | Pos Selectable Categ | `pos_selectable_categ_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعة الأصناف» (pos.category)؛ يُحسب آلياً (_compute_pos_selectable_categ_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Has Active Session | Has Active Session | `pos_has_active_session` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.has_active_session | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Pos Allowed Pricelist | Pos Allowed Pricelist | `pos_allowed_pricelist_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «قائمة الأسعار» (product.pricelist)؛ يُحسب آلياً (_compute_pos_allowed_pricelist_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Advanced Cash Control | Advanced Cash Control | `pos_cash_control` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.cash_control | لا يُدخل (للعرض فقط) |  يظهر بشرط | تحقق من المبلغ الموجود في الصندوق عند الفتح و الإغلاق. |
| Company has chart of accounts | Company has chart of accounts | `pos_company_has_template` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.company_has_template | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Point of Sale | Point of Sale | `pos_config_id` | اختيار سجل واحد من شاشة أخرى | اختياري | كاشير المطعم | من «تهيئة نقطة البيع» (pos.config) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Is a Bar/Restaurant | Is a Bar/Restaurant | `pos_module_pos_restaurant` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_restaurant | لا يُدخل (للعرض فقط) |   |  |
| Use Presets | Use Presets | `pos_use_presets` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_presets | لا يُدخل (للعرض فقط) |   |  |
| Available Presets | Available Presets | `pos_available_preset_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «تمكن من تحميل مجموعة من خيارات التهيئة بسهولة» (pos.preset)؛ منقول آلياً من pos_config_id.available_preset_ids | لا يُدخل (للعرض فقط) |   |  |
| Default Preset | Default Preset | `pos_default_preset_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «تمكن من تحميل مجموعة من خيارات التهيئة بسهولة» (pos.preset)؛ منقول آلياً من pos_config_id.default_preset_id | لا يُدخل (للعرض فقط) |   |  |
| Restaurant Floors | Restaurant Floors | `pos_floor_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «صالة المطعم» (restaurant.floor)؛ منقول آلياً من pos_config_id.floor_ids | لا يُدخل (للعرض فقط) |   | صالات المطعم المتاحة في نقطة البيع هذه. |
| Self Ordering Mode | Self Ordering Mode | `pos_self_ordering_mode` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من pos_config_id.self_ordering_mode؛ الخيارات: تعطيل، قائمة QR، قائمة QR + الطلب، كشك | لا يُدخل (للعرض فقط) |  يظهر بشرط | اختر وضع الطلب الذاتي |
| Self Ordering Service Mode | Self Ordering Service Mode | `pos_self_ordering_service_mode` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من pos_config_id.self_ordering_service_mode؛ الخيارات: منطقة الاستلام، طاولة، Dynamic QR | لا يُدخل (للعرض فقط) |   | اختر وضع الكشك |
| Default User | Default User | `pos_self_ordering_default_user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users)؛ منقول آلياً من pos_config_id.self_ordering_default_user_id | لا يُدخل (للعرض فقط) |   | سيتم استخدام صلاحيات وصول هذا المستخدم عند زيارة الموقع الإلكتروني للطلب الذاتي، عندما لا تكون هناك جلسة مفتوحة. |
| Pay After: | Pay After: | `pos_self_ordering_pay_after` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من pos_config_id.self_ordering_pay_after؛ الخيارات: وجبة، كل طلب (يتطلب إصدار أودو للمؤسسات) | لا يُدخل (للعرض فقط) |   | اختر متى يقوم العميل بالدفع |
| Self Online Payment | Self Online Payment | `pos_self_order_online_payment_method_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «طريقة دفع نقطة البيع» (pos.payment.method)؛ منقول آلياً من pos_config_id.self_order_online_payment_method_id | لا يُدخل (للعرض فقط) |   | طريقة الدفع عبر الإنترنت ليتم استخدامها عندما يقوم العميل بالدفع ذاتياً عبر الإنترنت. |
| Add Media | Add Media | `pos_self_ordering_image_home_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مرفق» (ir.attachment)؛ منقول آلياً من pos_config_id.self_ordering_image_home_ids | لا يُدخل (للعرض فقط) |   | Media items to display on the self order screen |
| Default Language | Default Language | `pos_self_ordering_default_language_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «اللغة» (res.lang)؛ منقول آلياً من pos_config_id.self_ordering_default_language_id | لا يُدخل (للعرض فقط) |   | اللغة الافتراضية لوضع الكشك |
| Available Languages | Available Languages | `pos_self_ordering_available_language_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «اللغة» (res.lang)؛ منقول آلياً من pos_config_id.self_ordering_available_language_ids | لا يُدخل (للعرض فقط) |   | اللغات المتاحة في وضع الكشك |
| Set background image | Set background image | `pos_self_ordering_image_background_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مرفق» (ir.attachment)؛ منقول آلياً من pos_config_id.self_ordering_image_background_ids | لا يُدخل (للعرض فقط) |   | الصورة التي سيتم عرضها في الخلفية |
| Color | Color | `pos_self_ordering_primary_color` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.self_ordering_primary_color | لا يُدخل (للعرض فقط) |   |  |
| Payment Methods | Payment Methods | `pos_payment_method_ids` | اختيار عدة سجلات (وسوم) | إلزامي بشرط |  | من «طريقة دفع نقطة البيع» (pos.payment.method)؛ منقول آلياً من pos_config_id.payment_method_ids | لا يُدخل (للعرض فقط) |   |  |
| Automatically validates orders paid with an electronic payment (terminals, qr codes, ...). | Automatically validates orders paid with an electronic payment (terminals, qr codes, ...). | `pos_auto_validate_electronic_payment` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.auto_validate_electronic_payment | لا يُدخل (للعرض فقط) |   | اعتماد الطلبات المدفوعة إلكترونيًا تلقائيًا (عبر أجهزة الدفع، أو رموز QR، وغيرها). |
| Total Rounding (PoS) | Total Rounding (PoS) | `pos_cash_rounding` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.cash_rounding | لا يُدخل (للعرض فقط) |   |  |
| Rounding Method | Rounding Method | `pos_rounding_method` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «تقريب القيم المالية في الحساب» (account.cash.rounding)؛ منقول آلياً من pos_config_id.rounding_method | لا يُدخل (للعرض فقط) |   |  |
| Only apply rounding on cash | Only apply rounding on cash | `pos_only_round_cash_method` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.only_round_cash_method | لا يُدخل (للعرض فقط) |   |  |
| الدفع بنقرة واحدة | Fast Payment Validation | `pos_use_fast_payment` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_fast_payment | لا يُدخل (للعرض فقط) |   | قم بتمكين طرق الدفع السريعة للتحقق من صحة الطلبات على شاشة الصنف. |
| طرق الدفع | Fast Payment Methods | `pos_fast_payment_method_ids` | اختيار عدة سجلات (وسوم) | إلزامي بشرط |  | من «طريقة دفع نقطة البيع» (pos.payment.method)؛ منقول آلياً من pos_config_id.fast_payment_method_ids | لا يُدخل (للعرض فقط) |   | ستكون طرق الدفع هذه متاحة للدفع السريع |
| Set Maximum Difference | Set Maximum Difference | `pos_set_maximum_difference` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.set_maximum_difference | لا يُدخل (للعرض فقط) |   | قم بتحديد الفرق الأقصى المسموح به بين المبلغ المتوقع والمبلغ الفعلي عند إغلاق وردية الصندوق. |
| Amount Authorized Difference | Amount Authorized Difference | `pos_amount_authorized_diff` | رقم عشري | اختياري |  | منقول آلياً من pos_config_id.amount_authorized_diff | لا يُدخل (للعرض فقط) |   | يعبر هذا الحقل عن الفارق الأقصى المسموح به بين الرصيد الختامي والقيمة النظرية عند إغلاق وردية الصندوق، لمستخدمي نقطة البيع من غير المدراء. إذا وصل المستخدم إلى هذا الحد الأقصى، ستظهر له رسالة خطأ عند إغلاق وردية الصندوق لإخباره بأنه عليه التواصل مع مديره. |
| Mixed Currencies per Order | Mixed Currencies per Order | `pos_gs_mixed_currency` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.gs_mixed_currency | لا يُدخل (للعرض فقط) |   | Allow one order to be paid with several currencies, for example part in SAR and the rest in YER. |
| Change in Base Currency | Change in Base Currency | `pos_gs_change_in_base_currency` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.gs_change_in_base_currency | لا يُدخل (للعرض فقط) |   | Always give the change in the company currency, whatever currency the customer paid with. |
| Product tips | Product tips | `pos_iface_tipproduct` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.iface_tipproduct | لا يُدخل (للعرض فقط) |   |  |
| Tip Product | Tip Product | `pos_tip_product_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «متغير الصنف» (product.product)؛ منقول آلياً من pos_config_id.tip_product_id | لا يُدخل (للعرض فقط) |   | يستخدم هذا الصنف كمرجع في فواتير العميل. |
| Set Tip After Payment | Set Tip After Payment | `pos_set_tip_after_payment` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.set_tip_after_payment | لا يُدخل (للعرض فقط) |   | تعديل المبلغ المعتمد عبر أجهزة الدفع لإضافة إكرامية بعد مغادرة العملاء أو في نهاية اليوم. |
| Tip Percentage 1 | Tip Percentage 1 | `pos_tip_percentage_1` | رقم صحيح | اختياري |  | منقول آلياً من pos_config_id.tip_percentage_1 | لا يُدخل (للعرض فقط) |   |  |
| Tip Percentage 2 | Tip Percentage 2 | `pos_tip_percentage_2` | رقم صحيح | اختياري |  | منقول آلياً من pos_config_id.tip_percentage_2 | لا يُدخل (للعرض فقط) |   |  |
| Tip Percentage 3 | Tip Percentage 3 | `pos_tip_percentage_3` | رقم صحيح | اختياري |  | منقول آلياً من pos_config_id.tip_percentage_3 | لا يُدخل (للعرض فقط) |   |  |
| Module Pos Hr | Module Pos Hr | `pos_module_pos_hr` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_hr | لا يُدخل (للعرض فقط) |   | إظهار شاشة تسجيل دخول الموظفين |
| Employees with manager level access | Employees with manager level access | `pos_manager_employee_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «الموظف» (hr.employee)؛ منقول آلياً من pos_config_id.manager_employee_ids | لا يُدخل (للعرض فقط) |   | صلاحيات كاملة، منها التقارير وإدارة النقد وإغلاق وردية الصندوق. |
| Employees with cashier level access | Employees with cashier level access | `pos_cashier_employee_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «الموظف» (hr.employee)؛ منقول آلياً من pos_config_id.cashier_employee_ids | لا يُدخل (للعرض فقط) |   | صلاحيات الكاشير كاملة: البيع والخصومات والمرتجعات وإتمام الدفع. |
| Employees with restrictive level access | Employees with restrictive level access | `pos_restrictive_employee_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «الموظف» (hr.employee)؛ منقول آلياً من pos_config_id.restrictive_employee_ids | لا يُدخل (للعرض فقط) |   | يبيع ويُتم الدفع، لكن لا يطبّق خصومات ولا مرتجعات ولا يلغي طلبات. |
| Employees with supervised level access | Employees with supervised level access | `pos_supervised_employee_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «الموظف» (hr.employee)؛ منقول آلياً من pos_config_id.supervised_employee_ids | لا يُدخل (للعرض فقط) |   | يبيع، لكن يلزم اعتماد مستوى أعلى قبل إتمام الدفع. |
| Large Scrollbars | Large Scrollbars | `pos_iface_big_scrollbars` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.iface_big_scrollbars | لا يُدخل (للعرض فقط) |   | لشاشات اللمس غير الدقيقة. |
| Trusted Point of Sale Configurations | Trusted Point of Sale Configurations | `pos_trusted_config_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «تهيئة نقطة البيع» (pos.config)؛ منقول آلياً من pos_config_id.trusted_config_ids | لا يُدخل (للعرض فقط) |   |  |
| Show Product Images | Show Product Images | `pos_show_product_images` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.show_product_images | لا يُدخل (للعرض فقط) |   | إظهار صور الأصناف في واجهة نقطة البيع. |
| Show Category Images | Show Category Images | `pos_show_category_images` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.show_category_images | لا يُدخل (للعرض فقط) |   | إظهار صور الفئات في واجهة نقطة البيع. |
| الحجز | Online Booking | `pos_module_pos_appointment` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_appointment | لا يُدخل (للعرض فقط) |   |  |
| Group products by categories | Group products by categories | `pos_iface_group_by_categ` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.iface_group_by_categ | لا يُدخل (للعرض فقط) |   | عرض الأصناف مجمعة حسب الفئات. |
| Default Screen | Default Screen | `pos_default_screen` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من pos_config_id.default_screen؛ الخيارات: الطاولات، الكاشير | لا يُدخل (للعرض فقط) |   |  |
| Restrict Categories | Restrict Categories | `pos_limit_categories` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.limit_categories | لا يُدخل (للعرض فقط) |   |  |
| Available PoS Product Categories | Available PoS Product Categories | `pos_iface_available_categ_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعة الأصناف» (pos.category)؛ يُحسب آلياً (_compute_pos_iface_available_categ_ids) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Margins & Costs | Margins & Costs | `pos_is_margins_costs_accessible_to_every_user` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.is_margins_costs_accessible_to_every_user | لا يُدخل (للعرض فقط) |   | عندما لا يكون مفعلاً، وحده مدير نقطة البيع بوسعه عرض هامش وتكاليف الصنف ضمن معلومات الصنف. |
| Nomenclature | Nomenclature | `barcode_nomenclature_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نظام ترقيم الباركود» (barcode.nomenclature)؛ منقول آلياً من company_id.nomenclature_id | لا يُدخل (للعرض فقط) |   |  |
| Fallback Nomenclature | Fallback Nomenclature | `pos_fallback_nomenclature_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نظام ترقيم الباركود» (barcode.nomenclature)؛ منقول آلياً من pos_config_id.fallback_nomenclature_id | لا يُدخل (للعرض فقط) |   |  |
| Closing Mode | Closing Mode | `pos_session_closing_mode` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من pos_config_id.session_closing_mode؛ الخيارات: يوميًا، عند إغلاق الجلسة | لا يُدخل (للعرض فقط) |   |  |
| Daily Closing Hour | Daily Closing Hour | `pos_session_closing_daily_hour` | رقم عشري | اختياري |  | منقول آلياً من pos_config_id.session_closing_daily_hour | لا يُدخل (للعرض فقط) |  يظهر بشرط | الساعة التي تُغلق فيها وردية الصندوق تلقائيًا عندما يكون وضع الإغلاق مضبوطًا على "يوميًا". |
| Default Customer | Default Customer | `pos_default_partner_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner)؛ منقول آلياً من pos_config_id.default_partner_id | لا يُدخل (للعرض فقط) |   | العميل الافتراضي المُستخدم عند إغلاق وردية الصندوق |
| Tax Regime Selection value | Tax Regime Selection value | `pos_tax_regime_selection` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.tax_regime_selection | لا يُدخل (للعرض فقط) |   |  |
| Default Fiscal Position | Default Fiscal Position | `pos_default_fiscal_position_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «التصنيف الضريبي» (account.fiscal.position)؛ يُحسب آلياً (_compute_pos_fiscal_positions) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Fiscal Positions | Fiscal Positions | `pos_fiscal_position_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «التصنيف الضريبي» (account.fiscal.position)؛ يُحسب آلياً (_compute_pos_fiscal_positions) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Point of Sale Journal | Point of Sale Journal | `pos_journal_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «دفتر اليومية» (account.journal)؛ منقول آلياً من pos_config_id.journal_id | لا يُدخل (للعرض فقط) |   | دفتر اليومية المستخدم لفواتير العملاء وإشعارات المرتجعات الدائنة. |
| Closing Journal | Closing Journal | `pos_closing_journal_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «دفتر اليومية» (account.journal)؛ منقول آلياً من pos_config_id.closing_journal_id | لا يُدخل (للعرض فقط) |   | دفتر اليومية المخصص لقيود إغلاق ورديات الصندوق والقيود العكسية |
| Closing Entry by product | Closing Entry by product | `pos_use_closing_entry_by_product` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_closing_entry_by_product | لا يُدخل (للعرض فقط) |   | قم بعرض تفاصيل بنود البيع حسب الصنف في قيد الإقفال الذي يتم إنشاؤه تلقائياً. |
| AvaTax PoS Integration | AvaTax PoS Integration | `pos_module_pos_avatax` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_avatax | لا يُدخل (للعرض فقط) |   | استخدام التعيين التلقائي للضرائب مع Avatax في نقاط البيع |
| Download Invoice | Download Invoice | `pos_use_download_invoice` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_download_invoice | لا يُدخل (للعرض فقط) |   | تنزيل ملف PDF للفاتورة تلقائيًا فور إصدار فاتورة للطلب. |
| Use a pricelist. | Use a pricelist. | `pos_use_pricelist` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_pricelist | لا يُدخل (للعرض فقط) |   |  |
| Available Pricelists | Available Pricelists | `pos_available_pricelist_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «قائمة الأسعار» (product.pricelist)؛ يُحسب آلياً (_compute_pos_pricelist_id) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Default Pricelist | Default Pricelist | `pos_pricelist_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «قائمة الأسعار» (product.pricelist)؛ يُحسب آلياً (_compute_pos_pricelist_id) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Restrict Price Modifications to Managers | Restrict Price Modifications to Managers | `pos_restrict_price_control` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.restrict_price_control | لا يُدخل (للعرض فقط) |   | لا يسمح بتعديل أسعار الصنف على الطلبات سوى للمستخدمين ذوي صلاحيات وصول المدراء. |
| Tax Display | Tax Display | `pos_iface_tax_included` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من pos_config_id.iface_tax_included؛ الخيارات: السعر غير شامل الضريبة، السعر شامل الضريبة | لا يُدخل (للعرض فقط) |   |  |
| Line Discounts | Line Discounts | `pos_manual_discount` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.manual_discount | لا يُدخل (للعرض فقط) |   |  |
| Global Discounts | Global Discounts | `pos_module_pos_discount` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_discount | لا يُدخل (للعرض فقط) |   |  |
| Pricer electronic price tags | Pricer electronic price tags | `module_pos_pricer` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | قم بعرض أسعار أصنافك من خلال بطاقات الأسعار الإلكترونية |
| Promotions, Coupons, Gift Card & Loyalty Program | Promotions, Coupons, Gift Card & Loyalty Program | `module_loyalty` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Base Unit Price | Base Unit Price | `group_show_uom_price` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Custom Header & Footer | Custom Header & Footer | `pos_use_header_or_footer` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_header_or_footer | لا يُدخل (للعرض فقط) |   |  |
| Receipt Header | Receipt Header | `pos_receipt_header` | نص طويل | اختياري |  | يُحسب آلياً (_compute_pos_receipt_header_footer) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Receipt Footer | Receipt Footer | `pos_receipt_footer` | نص طويل | اختياري |  | يُحسب آلياً (_compute_pos_receipt_header_footer) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Automatic Receipt Printing | Automatic Receipt Printing | `pos_iface_print_auto` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.iface_print_auto | لا يُدخل (للعرض فقط) |   | ستتم طباعة الإيصال تلقائياً عند نهاية كل طلب. |
| SMS Enabled | SMS Enabled | `pos_module_pos_sms` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_sms | لا يُدخل (للعرض فقط) |   | تفعيل خاصية الرسائل النصية القصيرة لـ point_of_sale |
| Self-service invoicing | Self-service invoicing | `point_of_sale_use_ticket_qr_code` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.point_of_sale_use_ticket_qr_code | لا يُدخل (للعرض فقط) |   | قم بطباعة المعلومات على الإيصال للسماح للعميل بالوصول إلى الفاتورة في أي وقت من بوابة النظام. |
| Print | Print | `point_of_sale_ticket_portal_url_display_mode` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من company_id.point_of_sale_ticket_portal_url_display_mode؛ الخيارات: QR Code، رابط URL، رمز QR + رابط | لا يُدخل (للعرض فقط) |   | اختر كيفية طباعة رابط URL الخاص بالبوابة على الإيصال. |
| Gift Receipt | Gift Receipt | `pos_basic_receipt` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.basic_receipt | لا يُدخل (للعرض فقط) |   | طباعة إيصال هدية دون إظهار الأسعار، مثالي للمشتريات المُقدَّمة كهدايا. |
| Bill Printing | Bill Printing | `pos_iface_printbill` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.iface_printbill | لا يُدخل (للعرض فقط) |   | يتيح طباعة الفاتورة المبدئية قبل إتمام الدفع. |
| Customise info | Customise info | `pos_use_custom_receipt_info` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_custom_receipt_info | لا يُدخل (للعرض فقط) |   | أدخل هذه البيانات إذا كانت معلومات المتجر تختلف عن بيانات الشركة |
| phone placeholder | phone placeholder | `custom_phone_placeholder` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.company_id.phone | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Email | Email | `custom_email_placeholder` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.company_id.email | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Website Link | Website Link | `custom_website_placeholder` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.company_id.website | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Receipt Address | Receipt Address | `custom_address_placeholder` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.company_id.receipt_address | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Phone Nb | Phone Nb | `pos_custom_phone` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.custom_phone | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| email placeholder | email placeholder | `pos_custom_email` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.custom_email | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Website | Website | `pos_custom_website` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.custom_website | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Address | Address | `pos_custom_receipt_address` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.custom_receipt_address | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Logo | Logo | `pos_custom_logo` | ملف أو صورة | اختياري |  | منقول آلياً من pos_config_id.custom_logo | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Austria Fiscalization | Austria Fiscalization | `module_l10n_at_pos` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | إعداد بيانات اعتماد Fiskaly المطلوبة للامتثال الضريبي النمساوي (RKSV) |
| Adyen Payment Terminal | Adyen Payment Terminal | `module_pos_adyen` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات بواسطة Adyen. قم بتعيين بيانات اعتماد Adyen الخاصة بك في طريقة الدفع ذات الصلة. |
| Stripe Payment Terminal | Stripe Payment Terminal | `module_pos_stripe` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات عن طريق Stripe. قم بإعداد بيانات اعتماد Stripe الخاصة بك في طريقة الدفع ذات الصلة. |
| Viva.com Payment Terminal | Viva.com Payment Terminal | `module_pos_viva_com` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات عن طريق Viva.com في جهاز الدفع أو الهاتف المحمول. |
| Razorpay Payment Terminal | Razorpay Payment Terminal | `module_pos_razorpay` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات بواسطة Razorpay. قم بتعيين بيانات اعتماد Razorpay الخاصة بك في طريقة الدفع ذات الصلة. |
| Mercado Pago Payment Terminal | Mercado Pago Payment Terminal | `module_pos_mercado_pago` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات بواسطة Mercado Pago. قم بتعيين بيانات اعتماد Mercado Pago الخاصة بك في طريقة الدفع ذات الصلة. |
| Pine Labs Payment Terminal | Pine Labs Payment Terminal | `module_pos_pine_labs` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات بواسطة Pine Labs. قم بتعيين بيانات اعتماد Pine Labs الخاصة بك على طريقة الدفع ذات الصلة. |
| QFPay Payment Terminal | QFPay Payment Terminal | `module_pos_qfpay` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات بواسطة QFPay. قم بتعيين بيانات اعتماد QFPay الخاصة بك على طريقة الدفع ذات الصلة. |
| DPO Pay Payment Terminal | DPO Pay Payment Terminal | `module_pos_dpopay` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تُعالَج المعاملات عبر DPO Pay. أدخل بيانات اعتماد DPO Pay في إعدادات طريقة الدفع المرتبطة. |
| Background Image | Background Image | `pos_customer_display_bg_img` | ملف أو صورة | اختياري |  | منقول آلياً من pos_config_id.customer_display_bg_img | لا يُدخل (للعرض فقط) |   |  |
| Other Devices | Other Devices | `pos_other_devices` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.other_devices | لا يُدخل (للعرض فقط) |   | ربط الطابعات بنقطة البيع. |
| Receipt Printers | Receipt Printers | `pos_receipt_printer_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «طابعة نقطة البيع» (pos.printer)؛ منقول آلياً من pos_config_id.receipt_printer_ids | لا يُدخل (للعرض فقط) |   |  |
| Note Models | Note Models | `pos_note_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «ملاحظة نقطة البيع» (pos.note)؛ منقول آلياً من pos_config_id.note_ids | لا يُدخل (للعرض فقط) |   | الملاحظات المحددة مسبقاً في نقطة البيع هذه. |
| Preparation devices | Preparation devices | `pos_preparation_devices` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.preparation_devices | لا يُدخل (للعرض فقط) |   | ربط طابعات التحضير لطباعة الطلبات في المطبخ أو البار... |
| Preparation Printers | Preparation Printers | `pos_preparation_printer_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «طابعة نقطة البيع» (pos.printer)؛ منقول آلياً من pos_config_id.preparation_printer_ids | لا يُدخل (للعرض فقط) |   |  |
| Show Items on Fired Course Ticket | Show Items on Fired Course Ticket | `pos_use_show_items_on_course_ticket` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_show_items_on_course_ticket | لا يُدخل (للعرض فقط) |   | إظهار الأصناف مرة أخرى في تذكرة مرحلة التقديم على طابعة التجهيز |
| Enable Course Allocation | Enable Course Allocation | `pos_use_course_allocation` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_course_allocation | لا يُدخل (للعرض فقط) |   |  |
| Operation Type | Operation Type | `pos_picking_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «نوع التجهيز» (stock.picking.type)؛ منقول آلياً من pos_config_id.picking_type_id | لا يُدخل (للعرض فقط) |   |  |
| Ship Later | Ship Later | `pos_ship_later` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.ship_later | لا يُدخل (للعرض فقط) |   |  |
| Warehouse (PoS) | Warehouse (PoS) | `pos_warehouse_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «المخزن» (stock.warehouse)؛ منقول آلياً من pos_config_id.warehouse_id | لا يُدخل (للعرض فقط) |   |  |
| Shipping Policy | Shipping Policy | `pos_picking_policy` | قائمة اختيارات ثابتة | إلزامي بشرط |  | منقول آلياً من pos_config_id.picking_policy؛ الخيارات: في أقرب وقت، مع طلبات متأخرة، عندما تجهز كل الأصناف | لا يُدخل (للعرض فقط) |   | إذا سلّمت كل الأصناف دفعة واحدة، يُجدول التسليم حسب أطول مدة تجهيز بين الأصناف، وإلا فحسب أقصرها. |
| Update quantities in stock | Update quantities in stock | `update_stock_quantities` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.point_of_sale_update_stock_quantities؛ الخيارات: عند إغلاق وردية الصندوق، فوراً | لا يُدخل (للعرض فقط) |   | عند إغلاق وردية الصندوق: تُنشأ حركة مخزون واحدة للوردية كلها عند إغلاقها فوراً: كل طلب يصل للخادم تُنشأ له حركة مخزون خاصة |
| Google Places Use Api New | Google Places Use Api New | `google_places_use_api_new` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_google_places_use_api_new) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Not Subject to VAT Available | Not Subject to VAT Available | `vat_disabled_available` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.vat_disabled_available | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Country Group Codes | Country Group Codes | `company_country_group_codes` | بيانات JSON | اختياري |  | منقول آلياً من company_id.country_id.country_group_codes | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Company Country Code | Company Country Code | `company_country_code` | نص قصير | اختياري |  | منقول آلياً من company_id.country_id.code | لا يُدخل (للعرض فقط) |  يظهر بشرط | كود الدولة حسب المعيار الدولي أيزو المكون من حرفين. يمكنك استخدام هذا الحقل لإجراء بحث سريع. |
| Base Tax Received Account Active | Base Tax Received Account Active | `account_cash_basis_base_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_cash_basis_base_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Invoice Online Payment | Invoice Online Payment | `module_account_payment` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Gain Exchange Rate Account Active | Gain Exchange Rate Account Active | `income_currency_exchange_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من income_currency_exchange_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Loss Exchange Rate Account Active | Loss Exchange Rate Account Active | `expense_currency_exchange_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من expense_currency_exchange_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Bank Suspense Account Active | Bank Suspense Account Active | `account_journal_suspense_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_journal_suspense_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Internal Transfer Account Active | Internal Transfer Account Active | `transfer_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من transfer_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Customer Invoices Discounts Account Active | Customer Invoices Discounts Account Active | `account_discount_expense_allocation_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_discount_expense_allocation_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Vendor Bills Discounts Account Active | Vendor Bills Discounts Account Active | `account_discount_income_allocation_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_discount_income_allocation_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Early Discount Gain Account Active | Early Discount Gain Account Active | `account_journal_early_pay_discount_gain_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_journal_early_pay_discount_gain_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Early Discount Loss Account Active | Early Discount Loss Account Active | `account_journal_early_pay_discount_loss_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_journal_early_pay_discount_loss_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Income Account Active | Income Account Active | `income_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من income_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Expense Account Active | Expense Account Active | `expense_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من expense_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Forced Audit Trail | Forced Audit Trail | `force_restrictive_audit_trail` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.force_restrictive_audit_trail | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Display Account Storno | Display Account Storno | `display_account_storno` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.display_account_storno | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Logo Name | Logo Name | `pos_custom_logo_name` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.custom_logo_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Background Image Name | Background Image Name | `pos_customer_display_bg_img_name` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.customer_display_bg_img_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إدارة المستخدمين | يفتح شاشة `67` | دائماً | لا | يفتح شاشة «المستخدمون». |  |
| إضافة لغات | يفتح شاشة `41` | دائماً | لا | يفتح شاشة «إضافة لغات». |  |
| إدارة اللغات | يفتح شاشة `52` | دائماً | لا | يفتح شاشة «اللغات». |  |
| تحديث المعلومات | إجراء برمجي `open_company` | دائماً | لا | زر «تحديث المعلومات»: يفتح شاشة مرتبطة. |  (`base_setup/models/res_config_settings.py`) |
| إدارة الشركات | يفتح شاشة `51` | دائماً | لا | يفتح شاشة «الشركات». |  |
| تهيئة تخطيط المستند | يفتح شاشة `315` | دائماً | لا | يفتح شاشة «قم بتهيئة مخطط مستندك». |  |
| تعديل المخطط | إجراء برمجي `edit_external_header` | بحسب حالة السجل | لا | زر «تعديل المخطط»: ينفذ الإجراء `edit_external_header` على «تهيئة الإعدادات». |  (`base_setup/models/res_config_settings.py`) |
| معاينة المستند | يفتح شاشة `80` | بحسب حالة السجل | لا | يفتح شاشة «معاينة التقرير الخارجي». |  |
| تحديث مخطط البريد الإلكتروني | إجراء برمجي `open_email_layout` | بحسب حالة السجل | لا | زر «تحديث مخطط البريد الإلكتروني»: يفتح شاشة مرتبطة. |  (`mail/models/res_config_settings.py`) |
| مراجعة كافة القوالب | إجراء برمجي `open_mail_templates` | دائماً | لا | زر «مراجعة كافة القوالب»: يفتح شاشة مرتبطة. |  (`mail/models/res_config_settings.py`) |
| خوادم الرسائل الوارد | يفتح شاشة `117` | دائماً | لا | يفتح شاشة «خوادم البريد الوارد». |  |
| خوادم رسائل البريد الإلكتروني الصادرة | يفتح شاشة `17` | دائماً | لا | يفتح شاشة «خوادم البريد الصادر». |  |
| تهيئة رسائل البريد التلخيصية | يفتح شاشة `233` | دائماً | لا | يفتح شاشة «رسائل البريد الإلكتروني الموجزة». |  |
| أنواع الأنشطة | يفتح شاشة `138` | دائماً | لا | يفتح شاشة «أنواع الأنشطة». |  |
| خطط النشاط | يفتح شاشة `143` | دائماً | لا | يفتح شاشة «خطط النشاط». |  |
| الأدوار | يفتح شاشة `137` | دائماً | لا | يفتح شاشة «الأدوار». |  |
| تكوين خوادم ICE | يفتح شاشة `126` | دائماً | لا | يفتح شاشة «خوادم ICE». |  |
| Edit Client Bundle | إجراء برمجي `action_open_sfu_client_source` | دائماً | لا | زر «Edit Client Bundle»: يفتح شاشة مرتبطة. |  (`mail/models/res_config_settings.py`) |
| عرض خدماتي | إجراء برمجي `iap_action_view_my_services` | دائماً | لا | زر «عرض خدماتي»: يعرض السجلات المرتبطة. |  (`iap/models/res_config_settings.py`) |
| صلاحيات الوصول الافتراضية | إجراء برمجي `action_open_template_user` | دائماً | لا | زر «صلاحيات الوصول الافتراضية»: يفتح شاشة مرتبطة. |  (`base/models/res_config.py`) |
| صلاحيات الوصول الافتراضية | إجراء برمجي `open_new_user_default_groups` | دائماً | لا | زر «صلاحيات الوصول الافتراضية»: يفتح شاشة مرتبطة. |  (`base_setup/models/res_config_settings.py`) |
| إدارة مفاتيح الواجهة البرمجية للتطبيق | يفتح شاشة `70` | دائماً | لا | يفتح شاشة «إدراج مفاتيح الواجهة البرمجية للتطبيق». |  |
| التحويل إلى الواجهة الجديدة | إجراء برمجي `action_google_places_switch_to_api_new` | دائماً | لا | زر «التحويل إلى الواجهة الجديدة»: ينفذ الإجراء `action_google_places_switch_to_api_new` على «تهيئة الإعدادات». |  (`google_address_autocomplete/models/res_config_settings.py`) |
| الخصائص | يفتح شاشة `204` | دائماً | لا | يفتح شاشة «الخصائص». |  |
| الوحدات والتغليف | يفتح شاشة `92` | دائماً | لا | يفتح شاشة «الوحدات والتغليف». |  |
| تهيئة طرق التوصيل | إجراء برمجي `action_view_delivery_methods` | بحسب حالة السجل | لا | زر «تهيئة طرق التوصيل»: يعرض السجلات المرتبطة. |  (`stock/models/res_config_settings.py`) |
| البحث عن مزوّد خدمة توصيل | يفتح شاشة `459` | دائماً | لا | يفتح شاشة «جميع مزوّدي خدمات التوصيل». |  |
| مواقع التخزين | يفتح شاشة `449` | دائماً | لا | يفتح شاشة «مواقع التخزين». |  |
| تعيين مسارات المخازن | يفتح شاشة `402` | دائماً | لا | يفتح شاشة «المخازن». |  |
| مراكز العمل | يفتح شاشة `532` | دائماً | لا | يفتح شاشة «مراكز العمل». |  |
| إعادة تحميل | إجراء برمجي `reload_template` | بحسب حالة السجل | لا | زر «إعادة تحميل»: يحمّل البيانات. |  (`account/models/res_config_settings.py`) |
| تخطيط الضرائب في OSS | إجراء برمجي `action_eu_oss_tax_mapping` | دائماً | لا | زر «تخطيط الضرائب في OSS»: ينفذ الإجراء `action_eu_oss_tax_mapping` على «تهيئة الإعدادات». |  (`account/models/res_config_settings.py`) |
| العملات | يفتح شاشة `63` | دائماً | لا | يفتح شاشة «العملات». |  |
| طرق التقريب | يفتح شاشة `314` | بحسب حالة السجل | لا | يفتح شاشة «طرق التقريب». |  |
| تحديث الشروط | إجراء برمجي `action_update_terms` | دائماً | لا | زر «تحديث الشروط»: ينفذ الإجراء `action_update_terms` على «تهيئة الإعدادات». |  (`account/models/res_config_settings.py`) |
| إنشاء رابط URL جديد | إجراء برمجي `regenerate_kiosk_key` | دائماً | لا | زر «إنشاء رابط URL جديد»: ينشئ السجلات آلياً. |  (`hr_attendance/models/res_config_settings.py`) |
| + متجر جديد | إجراء برمجي `action_pos_config_create_new` | دائماً | لا | زر «+ متجر جديد»: ينشئ سجلاً. |  (`point_of_sale/models/res_config_settings.py`) |
| اضغط هنا لإغلاق وردية الصندوق | إجراء برمجي `pos_close_ui` | دائماً | لا | زر «اضغط هنا لإغلاق وردية الصندوق»: يغلق. |  (`pos_self_order/models/res_config_settings.py`) |
| تهيئة أنواع الطلب | يفتح شاشة `606` | دائماً | لا | يفتح شاشة «أنواع الطلب». |  |
| الصالات | يفتح شاشة `707` | دائماً | لا | يفتح شاشة «مخططات الصالات». |  |
| معاينة واجهة الويب | إجراء برمجي `preview_self_order_app` | دائماً | لا | زر «معاينة واجهة الويب»: يعرض السجلات المرتبطة. |  (`pos_self_order/models/res_config_settings.py`) |
| أزرار القائمة الرئيسية | إجراء برمجي `custom_link_action` | دائماً | لا | زر «أزرار القائمة الرئيسية»: ينفذ الإجراء `custom_link_action` على «تهيئة الإعدادات». |  (`pos_self_order/models/res_config_settings.py`) |
| طباعة رموز QR | إجراء برمجي `generate_qr_codes_page` | بحسب حالة السجل | لا | زر «طباعة رموز QR»: ينشئ السجلات آلياً. | Generate the data needed to print the QR codes page (`pos_self_order/models/res_config_settings.py`) |
| تنزيل رموز QR | إجراء برمجي `generate_qr_codes_zip` | بحسب حالة السجل | لا | زر «تنزيل رموز QR»: ينشئ السجلات آلياً. |  (`pos_self_order/models/res_config_settings.py`) |
| حاملات معدنية/خشبية مجانية | إجراء برمجي `get_pos_qr_stands` | بحسب حالة السجل | لا | زر «حاملات معدنية/خشبية مجانية»: ينفذ الإجراء `get_pos_qr_stands` على «تهيئة الإعدادات». | Redirect to the get the free stands with the data of QR codes for the current POS config (`pos_self_order/models/res_config_settings.py`) |
| طرق الدفع | يفتح شاشة `595` | دائماً | لا | يفتح شاشة «طرق الدفع». |  |
| قواعد التقريب | يفتح شاشة `314` | بحسب حالة السجل | لا | يفتح شاشة «طرق التقريب». |  |
| نقاط البيع | يفتح شاشة `598` | دائماً | لا | يفتح شاشة «قائمة نقطة البيع». |  |
| مجموعات الأصناف | يفتح شاشة `587` | دائماً | لا | يفتح شاشة «مجموعات الأصناف». |  |
| تشغيل يدوي | إجراء برمجي `action_launch_cron_generate_invoice_period` | بحسب حالة السجل | لا | زر «تشغيل يدوي»: ينشئ السجلات آلياً. |  (`point_of_sale/models/res_config_settings.py`) |
| الضرائب | يفتح شاشة `304` | دائماً | لا | يفتح شاشة «الضرائب». |  |
| التصنيفات الضريبية | يفتح شاشة `319` | دائماً | لا | يفتح شاشة «التصنيفات الضريبية». |  |
| قوائم الأسعار | يفتح شاشة `207` | دائماً | لا | يفتح شاشة «قوائم الأسعار». |  |
| العروض والخصومات | يفتح شاشة `502` | دائماً | لا | يفتح شاشة «العروض والخصومات». |  |
| بطاقات الهدايا والمحفظة الإلكترونية | يفتح شاشة `503` | دائماً | لا | يفتح شاشة «بطاقات الهدايا والمحفظة الإلكترونية». |  |
| طريقة الدفع | إجراء برمجي `open_payment_method_form` | بحسب حالة السجل | لا | زر «طريقة الدفع»: يسجل الدفع أو الصرف. |  (`point_of_sale/models/res_config_settings.py`) |
| الملاحظات | يفتح شاشة `578` | دائماً | لا | يفتح شاشة «الملاحظات الجاهزة». |  |
| إضافة طابعة | إجراء برمجي `action_pos_printer_dialog` | دائماً | لا | زر «إضافة طابعة»: يطبع السجل. |  (`point_of_sale/models/res_config_settings.py`) |
| إدارة الطابعات | يفتح شاشة `610` | دائماً | لا | يفتح شاشة «الطابعات». |  |

#### البحث والفلاتر

- **يُبحث في:** ID

<a id="s378"></a>

### 5.20 بدء الاستخدام — Onboarding

- **المسار:** الحضور / التهيئة / بدء الاستخدام
- **Path:** Attendances / Configuration / Onboarding
- **نوع الشاشة:** إجراء يُنفذ عند الضغط على القائمة

![بدء الاستخدام: الشاشة](images/m378_1.jpg)

*الصورة: بدء الاستخدام — الشاشة*

<a id="s380"></a>

### 5.21 قواعد الاحتساب التلقائي — Automatic Rules

- **المسار:** الحضور / التهيئة / قواعد الاحتساب التلقائي
- **Path:** Attendances / Configuration / Automatic Rules
- **البيانات:** قاعدة الوقت (`hr.time.rule`، الجدول `hr_time_rule`)
- **عدد السجلات في نسخة الاختبار:** 1
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «قاعدة الوقت».
- **من يرى الشاشة في القائمة:** الحضور / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / المسؤول: إدارة كافة الطلبات (ع)؛ الإجازات / المدير (عتإح)؛ الحضور / المسؤول: إدارة جميع حالات الحضور  (عتإح)؛ قيد على كل المستخدمين: السجلات التي تحقق `['\|', '&', ('company_id', '!=', False), ('company_id', 'in', company_ids), '&', ('company` فقط
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / تقني / المورد / جداول الدوام

> هذه القائمة تفتح الشاشة نفسها الموثقة في موضع آخر من هذه الوثيقة.

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Country | Country | `country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country)؛ يُحسب آلياً (_compute_country_id) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |   |  |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Employees | Employees | `employee_domain` | نص قصير | اختياري | [] |  | يُكتب باليد | التفاصيل / الشروط  | ستنطبق القاعدة تلقائيًا على جميع قيود الوقت للموظفين المطابقين. |
| Time Type | Time Type | `condition_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | إلزامي |  | من «نوع الوقت» (hr.work.entry.type) | يُختار واحد أو أكثر من القائمة | التفاصيل / الشروط  | في حال تعيينه، ستأخذ هذه القاعدة في الاعتبار الأنواع المحددة فقط. |
| Threshold Operator | Threshold Operator | `threshold_operator` | قائمة اختيارات ثابتة | إلزامي | يتجاوز | الخيارات: يتجاوز، أقل من | يُختار من القائمة المنسدلة | التفاصيل / الشروط يظهر بشرط |  |
| Usual work hours | Usual work hours | `expected_hours` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_expected_hours) ويُحفظ | لا يُدخل (للعرض فقط) | التفاصيل / الشروط يظهر بشرط |  |
| Working Hours Mode | Working Hours Mode | `working_hours_mode` | قائمة اختيارات ثابتة | إلزامي | الجدول الزمني اليومي | الخيارات: الجدول الزمني اليومي، الجدول الزمني الأسبوعي، في اليوم، في الأسبوع | يُختار من القائمة المنسدلة | التفاصيل / الشروط  | تحديد شرط بناءً على كمية العمل التي أنجزها الموظف خلال فترة زمنية محددة. |
| Employer Tolerance | Employer Tolerance | `employer_tolerance` | رقم عشري | اختياري |  |  | يُكتب رقماً | التفاصيل / الشروط يظهر بشرط |  |
| Employee Tolerance | Employee Tolerance | `employee_tolerance` | رقم عشري | اختياري |  |  | يُكتب رقماً | التفاصيل / الشروط يظهر بشرط |  |
| Calendar Source | Calendar Source | `calendar_source` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_calendar_source) ويُحفظ؛ الخيارات: الجدول الزمني للموظف، الجدول الزمني المرجعي | لا يُدخل (للعرض فقط) | التفاصيل / الشروط يظهر بشرط | الجدول الزمني المراد استخدامه كأساس مرجعي للساعات المتوقعة. |
| Schedule | Schedule | `resource_calendar_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «فترة عمل المَورِد» (resource.calendar) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | التفاصيل / الشروط يظهر بشرط |  |
| Week Starts On | Week Starts On | `week_start` | قائمة اختيارات ثابتة | اختياري | الاثنين | الخيارات: الاثنين، الثلاثاء، الأربعاء، الخميس، الجمعة، السبت، الأحد | يُختار من القائمة المنسدلة | التفاصيل / الشروط  |  |
| Apply Monday | Apply Monday | `apply_monday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  | تحديد شرط بناءً على توقيت قيد الوقت. |
| Apply Tuesday | Apply Tuesday | `apply_tuesday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply Wednesday | Apply Wednesday | `apply_wednesday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply Thursday | Apply Thursday | `apply_thursday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply Friday | Apply Friday | `apply_friday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply Saturday | Apply Saturday | `apply_saturday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply Sunday | Apply Sunday | `apply_sunday` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| Apply On Public Holidays | Apply On Public Holidays | `apply_on_public_holidays` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | التفاصيل / الشروط  |  |
| From | From | `timing_start` | رقم عشري | اختياري |  |  | يُكتب رقماً | التفاصيل / الشروط  |  |
| To | To | `timing_stop` | رقم عشري | اختياري | 24.0 |  | يُكتب رقماً | التفاصيل / الشروط  |  |
| Set Excess to | Set Excess to | `work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع الوقت» (hr.work.entry.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | التفاصيل  | تحديد نوع وقت سيتم إنشاؤه لاحتساب مقدار الوقت الفائض أو الناقص. |
| Country Work Entry Type | Country Work Entry Type | `country_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_country_work_entry_type_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) | التفاصيل يظهر بشرط |  |
| Allocate % | Allocate % | `leave_compensation_rate` | رقم عشري | اختياري |  |  | يُكتب رقماً | التفاصيل  | Leave allocated or taken at this rate of the excess or deficit. 100% = 1:1. |
| Allocate to | Allocate to | `allocation_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع الوقت» (hr.work.entry.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | التفاصيل يظهر بشرط |  |
| Quantity Period | Quantity Period | `quantity_period` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_quantity_period) ويُحفظ؛ الخيارات: يوم، أسبوع | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name
- **فلاتر جاهزة:** منح راتب، Give Time، معدل الراتب، Holiday Rate، الدولة
- **تجميع حسب:** معدل الراتب، Holiday Rate، الدولة

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_employee_domain` في `hr_work_entry/models/hr_time_rule.py`
- قاعدة في قاعدة البيانات `hr_time_rule_timing_start_is_hour`: Timing Start is an hour of the day
- قاعدة في قاعدة البيانات `hr_time_rule_timing_stop_is_hour`: Timing Stop is an hour of the day
- قاعدة في قاعدة البيانات `hr_time_rule_timing_start_less_than_timing_stop`: Timing Start < Timing Stop
- قاعدة في قاعدة البيانات `hr_time_rule_at_least_one_day`: A time rule must apply on at least one day or on public holidays.


## الحضور / المتابعة

<a id="s376"></a>

### 5.22 الحضور — Attendances

- **المسار:** الحضور / المتابعة / الحضور
- **Path:** Attendances / Management / Attendances
- **البيانات:** الحضور (`hr.attendance`، الجدول `hr_attendance`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** تعذّر إيجاد سجلات حضور                                سوف يتم عرض تقارير حضور موظفيك هنا.
- **تعرض فقط:** السجلات التي تحقق الشرط `[('check_out', '!=', False)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الحضور / تعديل الحضور الذاتي (تإ)؛ الحضور / المسؤول: إدارة جميع حالات الحضور  (عتإح)؛ المسؤول: إدارة الحضور (عتإح)؛ المستخدم: يمكنه قراءة سجلات حضوره (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `['\|',('employee_id.company_id','=',False),('employee_id.company_id', 'in', company_ids)]` فقط
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإجازات / التهيئة / القواعد التلقائية؛ الإعدادات / تقني / المورد / جداول الدوام؛ الحضور / المتابعة / لوحة المتابعة؛ الموظفون / شؤون الموظفين

![الحضور: قائمة السجلات](images/m376_1.jpg)

*الصورة: الحضور — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 4 | تسجيل الحضور | عمود | تاريخ ووقت |
| 5 | تسجيل الخروج | عمود | تاريخ ووقت |
| 6 | مدة الاستراحة | عمود | رقم عشري؛ Extra unpaid break duration (hours) |
| 7 | الوقت المقضي في العمل | عمود | رقم عشري؛ يُحسب آلياً (_compute_worked_hours) ويُحفظ |
| 8 | نوع الوقت | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نوع الوقت» (hr.work.entry.type) |
| 9 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: مسودة، معتمد، تم الرفض |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Status | Status | `state` | قائمة اختيارات ثابتة | إلزامي | مسودة | الخيارات: مسودة، معتمد، تم الرفض | يُختار من القائمة المنسدلة |   |  |
| Source Stale | Source Stale | `source_stale` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط |  |
| Source Attendance | Source Attendance | `source_attendance_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحضور» (hr.attendance) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Time Rule | Time Rule | `time_rule_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «قاعدة الوقت» (hr.time.rule) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Check In/Out | Check In | `check_in` | تاريخ ووقت | إلزامي | 2026-12-31 20:53:35 |  | من التقويم والساعة، وللقراءة فقط في بعض الحالات |   |  |
| Check Out | Check Out | `check_out` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Working Schedule | Working Schedule | `resource_calendar_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «فترة عمل المَورِد» (resource.calendar)؛ منقول آلياً من employee_id.resource_calendar_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| الوقت المقضي في العمل | Worked Hours | `worked_hours` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_worked_hours) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Time Type | Time Type | `work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | العمل | من «نوع الوقت» (hr.work.entry.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Break Duration | Break Duration | `break_duration` | رقم عشري | اختياري |  |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات |   | Extra unpaid break duration (hours) |
| Mode | Mode | `in_mode` | قائمة اختيارات ثابتة | اختياري | يدوي | الخيارات: كشك، شريط النظام، يدوي، تقني | يُختار من القائمة المنسدلة | Logs  |  |
| IP Address | IP Address | `in_ip_address` | نص قصير | اختياري |  |  | يُكتب باليد | Logs يظهر بشرط |  |
| Browser | Browser | `in_browser` | نص قصير | اختياري |  |  | يُكتب باليد | Logs يظهر بشرط |  |
| In Location | In Location | `in_location` | نص قصير | اختياري |  |  | يُكتب باليد | Logs  | بناءً على إحداثيات GPS إن توفرت أو على عنوان IP |
| Latitude | Latitude | `in_latitude` | رقم عشري | اختياري |  |  | يُكتب رقماً | Logs  |  |
| Longitude | Longitude | `in_longitude` | رقم عشري | اختياري |  |  | يُكتب رقماً | Logs  |  |
| الوضع | Out Mode | `out_mode` | قائمة اختيارات ثابتة | اختياري | يدوي | الخيارات: كشك، شريط النظام، يدوي، تقني، تسجيل خروج الموظفين تلقائياً | يُختار من القائمة المنسدلة | Logs  |  |
| عنوان IP | Out IP Address | `out_ip_address` | نص قصير | اختياري |  |  | يُكتب باليد | Logs يظهر بشرط |  |
| المتصفح | Out Browser | `out_browser` | نص قصير | اختياري |  |  | يُكتب باليد | Logs يظهر بشرط |  |
| Out Location | Out Location | `out_location` | نص قصير | اختياري |  |  | يُكتب باليد | Logs  | بناءً على إحداثيات GPS إن توفرت أو على عنوان IP |
| Out Latitude | Out Latitude | `out_latitude` | رقم عشري | اختياري |  |  | يُكتب رقماً | Logs  |  |
| Out Longitude | Out Longitude | `out_longitude` | رقم عشري | اختياري |  |  | يُكتب رقماً | Logs  |  |
| Overtime Attendance | Overtime Attendance | `overtime_attendance_ids` | جدول أسطر تابعة | اختياري |  | من «الحضور» (hr.attendance) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | Rules Outputs  |  |
| Can Edit | Can Edit | `can_edit` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_edit) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Allowed Work Entry Type | Allowed Work Entry Type | `allowed_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_allowed_work_entry_type_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Device & Location Tracking | Device & Location Tracking | `device_tracking_enabled` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من employee_id.company_id.attendance_device_tracking | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
**أسطر «Overtime Attendance»** (الحضور): Time type (اختيار سجل واحد من شاشة أخرى)، Check In (تاريخ ووقت)، Check Out (تاريخ ووقت)، Worked Hours (رقم عشري)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| اعتماد | إجراء برمجي `action_validate` | بحسب حالة السجل | لا | زر «اعتماد»: يعتمد ويثبت السجل. | Validate the attendances, which runs the time rules on them. (`hr_attendance/models/hr_attendance.py`) |
| رفض | إجراء برمجي `action_refuse` | بحسب حالة السجل | لا | زر «رفض»: يرفض الطلب. | Refuse the attendances and the records the time rules created from them (``overtime_attendance_ids``), without running the time rules (``skip_time_rules``). (`hr_attendance/models/hr_attendance.py`) |
| Reset to Draft | إجراء برمجي `action_reset_to_draft` | بحسب حالة السجل | لا | زر «Reset to Draft»: يعيد السجل إلى مسودة. | Set the attendances back to draft. (`hr_attendance/models/hr_attendance.py`) |
| Mark as Reviewed | إجراء برمجي `action_mark_reviewed` | دائماً | لا | زر «Mark as Reviewed»: يعرض السجلات المرتبطة. | Clear the ``source_stale`` flag, without re-running the time rules. (`hr_attendance/models/hr_attendance.py`) |
| عرض على الخرائط | إجراء برمجي `action_in_attendance_maps` | دائماً | لا | زر «عرض على الخرائط»: ينفذ الإجراء `action_in_attendance_maps` على «الحضور». |  (`hr_attendance/models/hr_attendance.py`) |
| عرض على الخرائط | إجراء برمجي `action_out_attendance_maps` | دائماً | لا | زر «عرض على الخرائط»: ينفذ الإجراء `action_out_attendance_maps` على «الحضور». |  (`hr_attendance/models/hr_attendance.py`) |

#### حالات السجل

مسودة ← معتمد ← تم الرفض

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** Employee، Department
- **فلاتر جاهزة:** حضوري، فريقي، بانتظار الاعتماد، معتمد، تم الرفض، التاريخ، الموظفون على رأس العمل، الموظفون المؤرشفون، الموظف
- **تجميع حسب:** الموظف، التاريخ

#### التحققات ورسائل الخطأ المحتملة

- Check that ``break_duration`` is positive, only set on closed attendances and not longer than the attendance.  :raise ValidationError: if one of these conditions is not met (`_check_break_duration`)
- Check the attendance against the other attendances of the employee.  An employee has at most one open attendance (without ``check_out``) and no overlapping attendances. Skipped when the context has ``skip_time_rules``, i.e. for the writes of the time rule pipeline, the refusal and the automatic chec (`_check_validity`)
- Check that ``check_out`` is not earlier than ``check_in``.  :raise ValidationError: if it is (`_check_validity_check_in_check_out`)

<a id="s381"></a>

### 5.23 الموظفون — Employees

- **المسار:** الحضور / المتابعة / الموظفون
- **Path:** Attendances / Management / Employees
- **نوع الشاشة:** إجراء يُنفذ عند الضغط على القائمة

![الموظفون: الشاشة](images/m381_1.jpg)

*الصورة: الموظفون — الشاشة*

<a id="s375"></a>

### 5.24 لوحة المتابعة — Dashboard

- **المسار:** الحضور / المتابعة / لوحة المتابعة
- **Path:** Attendances / Management / Dashboard
- **البيانات:** الحضور (`hr.attendance`، الجدول `hr_attendance`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «الحضور».
- **من يرى الشاشة في القائمة:** الحضور / المسؤول: إدارة جميع حالات الحضور 
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الحضور / تعديل الحضور الذاتي (تإ)؛ الحضور / المسؤول: إدارة جميع حالات الحضور  (عتإح)؛ المسؤول: إدارة الحضور (عتإح)؛ المستخدم: يمكنه قراءة سجلات حضوره (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `['\|',('employee_id.company_id','=',False),('employee_id.company_id', 'in', company_ids)]` فقط
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإجازات / التهيئة / القواعد التلقائية؛ الإعدادات / تقني / المورد / جداول الدوام؛ الحضور / المتابعة / لوحة المتابعة؛ الموظفون / شؤون الموظفين

![لوحة المتابعة: قائمة السجلات](images/m375_1.jpg)

*الصورة: لوحة المتابعة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 5 | تسجيل الحضور | عمود | تاريخ ووقت |
| 6 | تسجيل الخروج | عمود | تاريخ ووقت |
| 7 | مدة الاستراحة | عمود | رقم عشري؛ Extra unpaid break duration (hours) |
| 8 | ساعات | عمود | رقم عشري؛ يُحسب آلياً (_compute_worked_hours) ويُحفظ |
| 9 | النوع | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نوع الوقت» (hr.work.entry.type) |
| 10 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: مسودة، معتمد، تم الرفض |

![لوحة المتابعة: سجل جديد (لم يُحفظ)](images/m375_2.jpg)

*الصورة: لوحة المتابعة — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | اعتماد | زر | زر «اعتماد»: يعتمد ويثبت السجل. |
| 4 | رفض | زر | زر «رفض»: يرفض الطلب. |
| 5 | معتمد مسودة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 6 | Logs | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 7 | الموظف | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «الموظف» (hr.employee) |
| 8 | Check In/Out | حقل | تاريخ ووقت، إلزامي |
| 9 | Worked Hours | حقل | رقم عشري، اختياري؛ يُحسب آلياً (_compute_worked_hours) ويُحفظ |
| 10 | نوع الوقت | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «نوع الوقت» (hr.work.entry.type) |
| 11 | مدة الاستراحة? | حقل | رقم عشري، اختياري؛ Extra unpaid break duration (hours) |
| 12 | Mode | حقل | قائمة اختيارات ثابتة، اختياري؛ الخيارات: كشك، شريط النظام، يدوي، تقني |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Status | Status | `state` | قائمة اختيارات ثابتة | إلزامي | مسودة | الخيارات: مسودة، معتمد، تم الرفض | يُختار من القائمة المنسدلة |   |  |
| Source Stale | Source Stale | `source_stale` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط |  |
| Source Attendance | Source Attendance | `source_attendance_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحضور» (hr.attendance) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Time Rule | Time Rule | `time_rule_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «قاعدة الوقت» (hr.time.rule) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Check In/Out | Check In | `check_in` | تاريخ ووقت | إلزامي | 2026-12-31 20:53:34 |  | من التقويم والساعة، وللقراءة فقط في بعض الحالات |   |  |
| Check Out | Check Out | `check_out` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Working Schedule | Working Schedule | `resource_calendar_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «فترة عمل المَورِد» (resource.calendar)؛ منقول آلياً من employee_id.resource_calendar_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| الوقت المقضي في العمل | Worked Hours | `worked_hours` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_worked_hours) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Time Type | Time Type | `work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | العمل | من «نوع الوقت» (hr.work.entry.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Break Duration | Break Duration | `break_duration` | رقم عشري | اختياري |  |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات |   | Extra unpaid break duration (hours) |
| Mode | Mode | `in_mode` | قائمة اختيارات ثابتة | اختياري | يدوي | الخيارات: كشك، شريط النظام، يدوي، تقني | يُختار من القائمة المنسدلة | Logs  |  |
| IP Address | IP Address | `in_ip_address` | نص قصير | اختياري |  |  | يُكتب باليد | Logs يظهر بشرط |  |
| Browser | Browser | `in_browser` | نص قصير | اختياري |  |  | يُكتب باليد | Logs يظهر بشرط |  |
| In Location | In Location | `in_location` | نص قصير | اختياري |  |  | يُكتب باليد | Logs  | بناءً على إحداثيات GPS إن توفرت أو على عنوان IP |
| Latitude | Latitude | `in_latitude` | رقم عشري | اختياري |  |  | يُكتب رقماً | Logs  |  |
| Longitude | Longitude | `in_longitude` | رقم عشري | اختياري |  |  | يُكتب رقماً | Logs  |  |
| الوضع | Out Mode | `out_mode` | قائمة اختيارات ثابتة | اختياري | يدوي | الخيارات: كشك، شريط النظام، يدوي، تقني، تسجيل خروج الموظفين تلقائياً | يُختار من القائمة المنسدلة | Logs  |  |
| عنوان IP | Out IP Address | `out_ip_address` | نص قصير | اختياري |  |  | يُكتب باليد | Logs يظهر بشرط |  |
| المتصفح | Out Browser | `out_browser` | نص قصير | اختياري |  |  | يُكتب باليد | Logs يظهر بشرط |  |
| Out Location | Out Location | `out_location` | نص قصير | اختياري |  |  | يُكتب باليد | Logs  | بناءً على إحداثيات GPS إن توفرت أو على عنوان IP |
| Out Latitude | Out Latitude | `out_latitude` | رقم عشري | اختياري |  |  | يُكتب رقماً | Logs  |  |
| Out Longitude | Out Longitude | `out_longitude` | رقم عشري | اختياري |  |  | يُكتب رقماً | Logs  |  |
| Overtime Attendance | Overtime Attendance | `overtime_attendance_ids` | جدول أسطر تابعة | اختياري |  | من «الحضور» (hr.attendance) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | Rules Outputs  |  |
| Can Edit | Can Edit | `can_edit` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_edit) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Allowed Work Entry Type | Allowed Work Entry Type | `allowed_work_entry_type_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_allowed_work_entry_type_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Device & Location Tracking | Device & Location Tracking | `device_tracking_enabled` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من employee_id.company_id.attendance_device_tracking | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
**أسطر «Overtime Attendance»** (الحضور): Time type (اختيار سجل واحد من شاشة أخرى)، Check In (تاريخ ووقت)، Check Out (تاريخ ووقت)، Worked Hours (رقم عشري)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| اعتماد | إجراء برمجي `action_validate` | بحسب حالة السجل | لا | زر «اعتماد»: يعتمد ويثبت السجل. | Validate the attendances, which runs the time rules on them. (`hr_attendance/models/hr_attendance.py`) |
| رفض | إجراء برمجي `action_refuse` | بحسب حالة السجل | لا | زر «رفض»: يرفض الطلب. | Refuse the attendances and the records the time rules created from them (``overtime_attendance_ids``), without running the time rules (``skip_time_rules``). (`hr_attendance/models/hr_attendance.py`) |
| Reset to Draft | إجراء برمجي `action_reset_to_draft` | بحسب حالة السجل | لا | زر «Reset to Draft»: يعيد السجل إلى مسودة. | Set the attendances back to draft. (`hr_attendance/models/hr_attendance.py`) |
| Mark as Reviewed | إجراء برمجي `action_mark_reviewed` | دائماً | لا | زر «Mark as Reviewed»: يعرض السجلات المرتبطة. | Clear the ``source_stale`` flag, without re-running the time rules. (`hr_attendance/models/hr_attendance.py`) |
| عرض على الخرائط | إجراء برمجي `action_in_attendance_maps` | دائماً | لا | زر «عرض على الخرائط»: ينفذ الإجراء `action_in_attendance_maps` على «الحضور». |  (`hr_attendance/models/hr_attendance.py`) |
| عرض على الخرائط | إجراء برمجي `action_out_attendance_maps` | دائماً | لا | زر «عرض على الخرائط»: ينفذ الإجراء `action_out_attendance_maps` على «الحضور». |  (`hr_attendance/models/hr_attendance.py`) |

#### حالات السجل

مسودة ← معتمد ← تم الرفض

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** Employee، Department، Check In، Day، Working Schedule
- **فلاتر جاهزة:** حضوري، فريقي، مسودة، معتمد، تم الرفض، في العمل، الأخطاء، تم تسجيل الخروج تلقائياً، Overtime Entries، Source Attendances، التاريخ، الموظفون على رأس العمل، الموظفون المؤرشفون، آخر 3 أشهر، الموظف، القسم، المدير، الطريقة
- **تجميع حسب:** الموظف، القسم، المدير، الطريقة، التاريخ

#### التحققات ورسائل الخطأ المحتملة

- Check that ``break_duration`` is positive, only set on closed attendances and not longer than the attendance.  :raise ValidationError: if one of these conditions is not met (`_check_break_duration`)
- Check the attendance against the other attendances of the employee.  An employee has at most one open attendance (without ``check_out``) and no overlapping attendances. Skipped when the context has ``skip_time_rules``, i.e. for the writes of the time rule pipeline, the refusal and the automatic chec (`_check_validity`)
- Check that ``check_out`` is not earlier than ``check_in``.  :raise ValidationError: if it is (`_check_validity_check_in_check_out`)


## الحضور / جهاز الحضور

<a id="s370"></a>

### 5.25 جهاز الحضور — Kiosk Mode

- **المسار:** الحضور / جهاز الحضور
- **Path:** Attendances / Kiosk Mode
- **نوع الشاشة:** إجراء يُنفذ عند الضغط على القائمة

![جهاز الحضور: الشاشة](images/m370_1.jpg)

*الصورة: جهاز الحضور — الشاشة*


## الحضور / حضوري

<a id="s373"></a>

### 5.26 حضوري — My Attendances

- **المسار:** الحضور / حضوري
- **Path:** Attendances / My Attendances
- **البيانات:** الحضور (`hr.attendance`، الجدول `hr_attendance`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** calendar,list,pivot,graph
- **الهدف:** عرض وإدارة سجلات «الحضور».
- **تعرض فقط:** السجلات التي تحقق الشرط `[('employee_id.user_id', '=', uid)]`
- **من يرى الشاشة في القائمة:** الحضور / تعديل الحضور الذاتي
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الحضور / تعديل الحضور الذاتي (تإ)؛ الحضور / المسؤول: إدارة جميع حالات الحضور  (عتإح)؛ المسؤول: إدارة الحضور (عتإح)؛ المستخدم: يمكنه قراءة سجلات حضوره (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `['\|',('employee_id.company_id','=',False),('employee_id.company_id', 'in', company_ids)]` فقط

![حضوري: الشاشة](images/m373_1.jpg)

*الصورة: حضوري — الشاشة*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | بحث... | زر |  |
| 4 | التقويم View | زر |  |
| 5 | القائمة View | زر |  |
| 6 | محور View | زر |  |
| 7 | الرسم البياني View | زر |  |
| 8 | السابق | زر |  |
| 9 | التالي | زر |  |
| 10 | الأسبوع | زر |  |
| 11 | اليوم | زر |  |
| 12 | إظهار / إخفاء اللوحة الجانبية | زر |  |
| 13 |  | زر |  |
| 14 |  | زر |  |
| 15 | ديسمبر 2026 | زر |  |

#### أعمدة القائمة

| العمود | Column | الاسم التقني | النوع | مصدر البيانات | الوظيفة |
|---|---|---|---|---|---|
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | من «الموظف» (hr.employee) |  |
| Check In | Check In | `check_in` | تاريخ ووقت |  |  |
| Check Out | Check Out | `check_out` | تاريخ ووقت |  |  |
| Break Duration | Break Duration | `break_duration` | رقم عشري |  | Extra unpaid break duration (hours) |
| ساعات | Worked Hours | `worked_hours` | رقم عشري | يُحسب آلياً (_compute_worked_hours) ويُحفظ |  |
| النوع | Time Type | `work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | من «نوع الوقت» (hr.work.entry.type) |  |
| Status | Status | `state` | قائمة اختيارات ثابتة | الخيارات: مسودة، معتمد، تم الرفض |  |
| وضع الإدخال (الداخل) | Mode | `in_mode` | قائمة اختيارات ثابتة | الخيارات: كشك، شريط النظام، يدوي، تقني |  |
| وضع الإدخال (الخارج) | Out Mode | `out_mode` | قائمة اختيارات ثابتة | الخيارات: كشك، شريط النظام، يدوي، تقني، تسجيل خروج الموظفين تلقائياً |  |
| خط العرض الجغرافي (الداخل) | Latitude | `in_latitude` | رقم عشري |  |  |
| خط الطول الجغرافي (الداخل) | Longitude | `in_longitude` | رقم عشري |  |  |
| الموقع (في) | In Location | `in_location` | نص قصير |  | بناءً على إحداثيات GPS إن توفرت أو على عنوان IP |
| خط العرض الجغرافي (الخارج) | Out Latitude | `out_latitude` | رقم عشري |  |  |
| خط الطول الجغرافي (الخارج) | Out Longitude | `out_longitude` | رقم عشري |  |  |
| الموقع (خارجي) | Out Location | `out_location` | نص قصير |  | بناءً على إحداثيات GPS إن توفرت أو على عنوان IP |
| Created by | Created by | `create_uid` | اختيار سجل واحد من شاشة أخرى | من «المستخدم» (res.users) |  |
| Last Updated by | Last Updated by | `write_uid` | اختيار سجل واحد من شاشة أخرى | من «المستخدم» (res.users) |  |
| Last Updated on | Last Updated on | `write_date` | تاريخ ووقت |  |  |
| Color | Color | `color` | رقم صحيح | يُحسب آلياً (_compute_color) ولا يُحفظ |  |
| Time Rule | Time Rule | `time_rule_id` | اختيار سجل واحد من شاشة أخرى | من «قاعدة الوقت» (hr.time.rule) |  |
| Source Stale | Source Stale | `source_stale` | نعم / لا (مربع اختيار) |  |  |

#### حالات السجل

مسودة ← معتمد ← تم الرفض

#### البحث والفلاتر

- **يُبحث في:** Employee، Department، Check In، Day، Working Schedule
- **فلاتر جاهزة:** حضوري، فريقي، مسودة، معتمد، تم الرفض، في العمل، الأخطاء، تم تسجيل الخروج تلقائياً، Overtime Entries، Source Attendances، التاريخ، الموظفون على رأس العمل، الموظفون المؤرشفون، آخر 3 أشهر، الموظف، القسم، المدير، الطريقة
- **تجميع حسب:** الموظف، القسم، المدير، الطريقة، التاريخ

#### التحققات ورسائل الخطأ المحتملة

- Check that ``break_duration`` is positive, only set on closed attendances and not longer than the attendance.  :raise ValidationError: if one of these conditions is not met (`_check_break_duration`)
- Check the attendance against the other attendances of the employee.  An employee has at most one open attendance (without ``check_out``) and no overlapping attendances. Skipped when the context has ``skip_time_rules``, i.e. for the writes of the time rule pipeline, the refusal and the automatic chec (`_check_validity`)
- Check that ``check_out`` is not earlier than ``check_in``.  :raise ValidationError: if it is (`_check_validity_check_in_check_out`)


## الرواتب / إعدادات الرواتب

<a id="s412"></a>

### 5.27 إعدادات الرواتب

- **المسار:** الرواتب / إعدادات الرواتب
- **نوع الشاشة:** إجراء يُنفذ عند الضغط على القائمة

![إعدادات الرواتب: الشاشة](images/m412_1.jpg)

*الصورة: إعدادات الرواتب — الشاشة*


## الرواتب / السلف

<a id="s410"></a>

### 5.28 السلف — Salary advance

- **المسار:** الرواتب / السلف
- **البيانات:** Salary advance (`gs.salary.advance`، الجدول `gs_salary_advance`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «Salary advance».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإ)؛ الموظفون / المدير (عتإح)؛ GOLDEN ERP: مدير الشركة (عتإح)؛ GOLDEN ERP: مدير الموارد البشرية (عتإح)؛ GOLDEN ERP: مراقب ومراجع (ع)؛ GOLDEN ERP: مسؤول الموارد البشرية (عتإ)
- **شاشات مرتبطة:** الفوترة / التهيئة / المحاسبة / العملات؛ الفوترة / العملاء / فواتير العملاء؛ الفوترة / لوحة المتابعة؛ الموظفون / شؤون الموظفين

![السلف: قائمة السجلات](images/m410_1.jpg)

*الصورة: السلف — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | التاريخ | عمود | تاريخ |
| 5 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 6 | المرجع | عمود | نص قصير |
| 7 | المبلغ | عمود | مبلغ مالي |
| 8 | القسط الشهري | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 9 | المخصوم | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 10 | المتبقي | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 11 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: مسودة، مصروفة، مسددة |

![السلف: سجل جديد (لم يُحفظ)](images/m410_2.jpg)

*الصورة: السلف — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | صرف السلفة | زر | يصرف السلفة: مدين سلف الموظفين، دائن الصندوق أو البنك. |
| 4 | مسددة مصروفة مسودة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 5 | الموظف | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «الموظف» (hr.employee) |
| 6 | المرجع | حقل | نص قصير، إلزامي |
| 7 | التاريخ | حقل | تاريخ، إلزامي |
| 8 | الصرف من | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «دفتر اليومية» (account.journal) |
| 9 | المبلغ | حقل | مبلغ مالي، إلزامي |
| 10 | عدد الأقساط | حقل | رقم صحيح، إلزامي |
| 11 | القسط الشهري | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 12 | المخصوم | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 13 | المتبقي | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 14 | الخصومات | حقل | جدول أسطر تابعة، اختياري؛ من «Advance installment on a payslip» (gs.payslip.advance) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| الحالة |  | `state` | قائمة اختيارات ثابتة | اختياري | مسودة | الخيارات: مسودة، مصروفة، مسددة | يُختار من القائمة المنسدلة |   |  |
| الموظف |  | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| المرجع |  | `name` | نص قصير | إلزامي | سلفة |  | يُكتب باليد |   |  |
| التاريخ |  | `date` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| الصرف من |  | `payment_journal_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «دفتر اليومية» (account.journal) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| المبلغ |  | `amount` | مبلغ مالي | إلزامي |  |  | يُكتب مبلغاً بعملة السجل، وللقراءة فقط في بعض الحالات |   |  |
| عدد الأقساط |  | `installments` | رقم صحيح | إلزامي | 1 |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات |   |  |
| القسط الشهري |  | `installment` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| المخصوم |  | `deducted` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| المتبقي |  | `remaining` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| القيد |  | `move_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «قيد اليومية» (account.move) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| الخصومات |  | `deduction_ids` | جدول أسطر تابعة | اختياري |  | من «Advance installment on a payslip» (gs.payslip.advance) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات |   |  |

<!--/detail-->
**أسطر «الخصومات»** (Advance installment on a payslip): payslip_id (اختيار سجل واحد من شاشة أخرى)، Currency (اختيار سجل واحد من شاشة أخرى)، المبلغ (مبلغ مالي)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| صرف السلفة | إجراء برمجي `action_pay` | بحسب حالة السجل | لا | يصرف السلفة: مدين سلف الموظفين، دائن الصندوق أو البنك. |  (`gs_access_payroll/models/payroll.py`) |

#### حالات السجل

مسودة ← مصروفة ← مسددة

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** المرجع


## الرواتب / الموظفون

<a id="s411"></a>

### 5.29 الموظفون — Employee

- **المسار:** الرواتب / الموظفون
- **البيانات:** الموظف (`hr.employee`، الجدول `hr_employee`)
- **عدد السجلات في نسخة الاختبار:** 4
- **طرق العرض:** kanban,list,form,activity,graph,pivot
- **الهدف (من نص المساعدة في الشاشة):** إنشاء موظف                                        استعراض كافة البيانات والمعلومات الخاصة بالموظفين
- **تعرض فقط:** السجلات التي تحقق الشرط `[('company_id', 'in', allowed_company_ids)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ GOLDEN ERP: مدير الشركة (عتإ)؛ GOLDEN ERP: مدير الفرع (ع)؛ GOLDEN ERP: مدير الموارد البشرية (عتإ)؛ GOLDEN ERP: مراقب ومراجع (ع)؛ GOLDEN ERP: مسؤول الموارد البشرية (عتإ)؛ المنصب / المدير (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط؛ قيد على كل المستخدمين: السجلات التي تحقق `user.gs_scope_domain('hr.employee')` فقط
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / المورد / جداول الدوام؛ الصلاحيات / الأدوار؛ الفوترة / التهيئة / المحاسبة / العملات؛ المشتريات / الطلبات / الموردون؛ الموظفون / الأقسام؛ الموظفون / التدريب والتأهيل / حضور الدورات التدريبية؛ الموظفون / التدريب والتقييم / تقييم الأداء؛ الموظفون / التهيئة / التوظيف / المسميات الوظيفية

> هذه القائمة تفتح الشاشة نفسها الموثقة في موضع آخر من هذه الوثيقة.

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| User Status | User Status | `user_state` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من user_id.state؛ الخيارات: تمت دعوته، تم التأكيد، Inactive | لا يُدخل (للعرض فقط) |   |  |
| Employee Record | Employee Record | `version_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «عقد الموظف» (hr.version)؛ يُحسب آلياً (_compute_version_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Version Revision | Version Revision | `version_revision` | نص قصير | اختياري |  | يُحسب آلياً (_compute_version_revision) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Able to see Remaining Time Off | Able to see Remaining Time Off | `show_leaves` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_show_leaves) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Absent Today | Absent Today | `is_absent` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_leave_status) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Hr Icon Display | Hr Icon Display | `hr_icon_display` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولك | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Allocation Remaining Display | Allocation Remaining Display | `allocation_remaining_display` | نص قصير | اختياري |  | يُحسب آلياً (_compute_allocation_remaining_display) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Allocation Display | Allocation Display | `allocation_display` | نص قصير | اختياري |  | يُحسب آلياً (_compute_allocation_remaining_display) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Attendance Status | Attendance Status | `attendance_state` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_attendance_state) ولا يُحفظ؛ الخيارات: تم تسجيل الخروج، تم تسجيل الحضور | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Hours Last Month | Hours Last Month | `hours_last_month` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_hours_last_month) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Display Attendances | Display Attendances | `display_attendances` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_display_attendances) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Hours Last Month Display | Hours Last Month Display | `hours_last_month_display` | نص قصير | اختياري |  | يُحسب آلياً (_compute_hours_last_month) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Related Partners Count | Related Partners Count | `related_partners_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_related_partners_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Employee Records Count | Employee Records Count | `versions_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_versions_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Image | Image | `image_1920` | ملف أو صورة | اختياري |  |  | رفع ملف |   |  |
| Show Hr Icon Display | Show Hr Icon Display | `show_hr_icon_display` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_presence_icon) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| رقم الموظف |  | `gs_code` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |   |  |
| حالة الموظف |  | `gs_status` | قائمة اختيارات ثابتة | إلزامي | على رأس العمل | الخيارات: على رأس العمل، موقوف عن العمل، منتهي الخدمة | يُختار من القائمة المنسدلة |   |  |
| Employee Name | Employee Name | `name` | نص قصير | إلزامي |  | منقول آلياً من resource_id.name | لا يُدخل (للعرض فقط) |   |  |
| البريد الإلكتروني للعمل | Work Email | `work_email` | نص قصير | اختياري |  | يُحسب آلياً (_compute_work_contact_details) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Work Phone Sanitized | Work Phone Sanitized | `work_phone_sanitized` | نص قصير | اختياري |  | يُحسب آلياً (_compute_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Work Phone Formatted | Work Phone Formatted | `work_phone_formatted` | نص قصير | اختياري |  | يُحسب آلياً (_compute_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| هاتف العمل | Work Phone | `work_phone` | نص قصير | اختياري |  | يُحسب آلياً (_compute_work_contact_details) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Mobile Phone Sanitized | Mobile Phone Sanitized | `mobile_phone_sanitized` | نص قصير | اختياري |  | يُحسب آلياً (_compute_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Mobile Phone Formatted | Mobile Phone Formatted | `mobile_phone_formatted` | نص قصير | اختياري |  | يُحسب آلياً (_compute_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| الهاتف المحمول للعمل | Work Mobile | `mobile_phone` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Tags | Tags | `category_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «فئة الموظف» (hr.employee.category) | يُختار واحد أو أكثر من القائمة |   |  |
| Properties | Properties | `employee_properties` | خصائص إضافية | اختياري |  | يُحسب آلياً (_compute) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) | الرواتب يظهر بشرط |  |
| Contract Template | Contract Template | `contract_template_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «عقد الموظف» (hr.version) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | الرواتب  |  |
| نوع الموظف | Employee Type | `employee_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع الموظف» (hr.employee.type)؛ منقول آلياً من version_id.employee_type_id | لا يُدخل (للعرض فقط) | الرواتب  |  |
| تاريخ البدء | Contract Start Date | `contract_date_start` | تاريخ | اختياري |  | منقول آلياً من version_id.contract_date_start | لا يُدخل (للعرض فقط) | الرواتب  |  |
| تاريخ الانتهاء | Contract End Date | `contract_date_end` | تاريخ | اختياري |  | منقول آلياً من version_id.contract_date_end | لا يُدخل (للعرض فقط) | الرواتب يظهر بشرط | تاريخ انتهاء العقد (إذا كان عقدًا محدد المدة). |
| محدد المدة | Fixed Term | `fixed_term` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من version_id.fixed_term | لا يُدخل (للعرض فقط) | الرواتب يظهر بشرط |  |
| Wage | Wage | `wage` | مبلغ مالي | اختياري |  | منقول آلياً من version_id.wage | لا يُدخل (للعرض فقط) | الرواتب  | إجمالي المرتب الشهري للموظف. |
| فئة الأجر | Salary Structure Type | `structure_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري | Employee | من «نوع هيكل الراتب» (hr.payroll.structure.type)؛ منقول آلياً من version_id.structure_type_id | لا يُدخل (للعرض فقط) | الرواتب  |  |
| Working Hours | Working Hours | `resource_calendar_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | 40 hours/week | من «فترة عمل المَورِد» (resource.calendar)؛ منقول آلياً من version_id.resource_calendar_id | لا يُدخل (للعرض فقط) | الرواتب / جدولة  |  |
| Attendance Based | Attendance Based | `attendance_based` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من version_id.attendance_based | لا يُدخل (للعرض فقط) | الرواتب / جدولة  | When enabled, payslips are computed from badge records rather than the employee's work schedule. Time off is always accounted for. |
| Department | Department | `department_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department)؛ منقول آلياً من version_id.department_id | لا يُدخل (للعرض فقط) | العمل / عمل  |  |
| المسمى الوظيفي | Job | `job_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المسمى الوظيفي» (hr.job)؛ منقول آلياً من version_id.job_id | لا يُدخل (للعرض فقط) | العمل / عمل  |  |
| Job Title | Job Title | `job_title` | نص قصير | اختياري |  | منقول آلياً من version_id.job_title | لا يُدخل (للعرض فقط) | العمل / عمل  |  |
| Manager | Manager | `parent_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / عمل  |  |
| Work Address | Work Address | `address_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner)؛ منقول آلياً من version_id.address_id | لا يُدخل (للعرض فقط) | العمل / الموقع يظهر بشرط |  |
| مكان العمل المعتاد | Work Location | `work_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location)؛ منقول آلياً من version_id.work_location_id | لا يُدخل (للعرض فقط) | العمل / الموقع  |  |
| Monday | Monday | `monday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Tuesday | Tuesday | `tuesday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Wednesday | Wednesday | `wednesday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Thursday | Thursday | `thursday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Friday | Friday | `friday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Saturday | Saturday | `saturday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Sunday | Sunday | `sunday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Additional Note | Additional Note | `additional_note` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | العمل / الملاحظات  |  |
| Direct subordinates | Direct subordinates | `child_ids` | جدول أسطر تابعة | اختياري |  | من «الموظف» (hr.employee) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | العمل  |  |
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الموظف» (hr.employee)؛ منقول آلياً من version_id.employee_id | لا يُدخل (للعرض فقط) | السيرة الذاتية يظهر بشرط |  |
| Resume lines | Resume lines | `resume_line_ids` | جدول أسطر تابعة | اختياري |  | من «بند السيرة الذاتية لموظف» (hr.resume.line) | «إضافة سطر» داخل الجدول | السيرة الذاتية  |  |
| Current Employee Skill | Current Employee Skill | `current_employee_skill_ids` | جدول أسطر تابعة | اختياري |  | من «مستوى المهارة المطلوب للموظف» (hr.employee.skill)؛ يُحسب آلياً (_compute_current_employee_skill_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) | السيرة الذاتية  |  |
| Certification | Certification | `certification_ids` | جدول أسطر تابعة | اختياري |  | من «مستوى المهارة المطلوب للموظف» (hr.employee.skill)؛ يُحسب آلياً (_compute_certification_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) | الشهادات  |  |
| البريد الإلكتروني | Private Email | `private_email` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / جهة اتصال خاصة  |  |
| Private Phone Sanitized | Private Phone Sanitized | `private_phone_sanitized` | نص قصير | اختياري |  | يُحسب آلياً (_compute_restricted_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة اتصال خاصة يظهر بشرط |  |
| Private Phone Formatted | Private Phone Formatted | `private_phone_formatted` | نص قصير | اختياري |  | يُحسب آلياً (_compute_restricted_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة اتصال خاصة يظهر بشرط |  |
| رقم الهاتف | Private Phone | `private_phone` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / جهة اتصال خاصة  |  |
| Has Multiple Bank Accounts | Has Multiple Bank Accounts | `has_multiple_bank_accounts` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_has_multiple_bank_accounts) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة اتصال خاصة يظهر بشرط |  |
| Is Trusted Bank Account | Is Trusted Bank Account | `is_trusted_bank_account` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_trusted_bank_account) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة اتصال خاصة يظهر بشرط |  |
| Bank Accounts | Bank Accounts | `bank_account_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «res.partner.bank» (res.partner.bank) | يُختار واحد أو أكثر من القائمة | شخصي / جهة اتصال خاصة يظهر بشرط | حسابات الموظفين البنكية لدفع الرواتب من خلالها |
| Legal Name | Legal Name | `legal_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_legal_name) ويُحفظ | لا يُدخل (للعرض فقط) | شخصي / المعلومات الشخصية يظهر بشرط | الاسم الرسمي للموظف كما هو وارد في الوثائق الحكومية أو المستندات القانونية. |
| Birthday | Birthday | `birthday` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | شخصي / المعلومات الشخصية  |  |
| Show Birthday To Employees | Show Birthday To Employees | `birthday_public_display` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | شخصي / المعلومات الشخصية يظهر بشرط |  |
| Place of Birth | Place of Birth | `place_of_birth` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / المعلومات الشخصية  |  |
| Country of Birth | Country of Birth | `country_of_birth` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | شخصي / المعلومات الشخصية  |  |
| Sex | Sex | `sex` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من version_id.sex؛ الخيارات: ذكر، أنثى | لا يُدخل (للعرض فقط) | شخصي / المعلومات الشخصية  | هذا هو الجنس القانوني المعتمد رسميًا لدى الدولة، ويُستخدم للأغراض الرسمية والتنظيمية. |
| Nationality (Country) | Nationality (Country) | `country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country)؛ منقول آلياً من version_id.country_id | لا يُدخل (للعرض فقط) | شخصي / الجنسية  |  |
| Identification No | Identification No | `identification_id` | نص قصير | اختياري |  | منقول آلياً من version_id.identification_id | لا يُدخل (للعرض فقط) | شخصي / الجنسية  | أدخل رقم الهوية الوطنية للموظف الصادر عن الحكومة (مثل Aadhaar أو SIN أو NIN). يُستخدم هذا الرقم في السجلات الرسمية والامتثال القانوني. |
| Passport No | Passport No | `passport_id` | نص قصير | اختياري |  | منقول آلياً من version_id.passport_id | لا يُدخل (للعرض فقط) | شخصي / الجنسية  |  |
| Passport Expiration Date | Passport Expiration Date | `passport_expiration_date` | تاريخ | اختياري |  | منقول آلياً من version_id.passport_expiration_date | لا يُدخل (للعرض فقط) | شخصي / الجنسية يظهر بشرط |  |
| Visa No | Visa No | `visa_no` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / التأشيرة وتصريح العمل  |  |
| Visa Expiration Date | Visa Expiration Date | `visa_expire` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | شخصي / التأشيرة وتصريح العمل يظهر بشرط |  |
| Work Permit No | Work Permit No | `permit_no` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / التأشيرة وتصريح العمل  |  |
| Work Permit Expiration Date | Work Permit Expiration Date | `work_permit_expiration_date` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | شخصي / التأشيرة وتصريح العمل يظهر بشرط |  |
| work_permit_name | work_permit_name | `work_permit_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_work_permit_name) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / التأشيرة وتصريح العمل يظهر بشرط |  |
| المستند | Work Permit | `has_work_permit` | ملف أو صورة | اختياري |  |  | رفع ملف | شخصي / التأشيرة وتصريح العمل  |  |
| اسم جهة الاتصال | Emergency Contact | `emergency_contact` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / جهة الاتصال في حالات الطوارئ  |  |
| Emergency Phone Sanitized | Emergency Phone Sanitized | `emergency_phone_sanitized` | نص قصير | اختياري |  | يُحسب آلياً (_compute_restricted_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة الاتصال في حالات الطوارئ يظهر بشرط |  |
| Emergency Phone Formatted | Emergency Phone Formatted | `emergency_phone_formatted` | نص قصير | اختياري |  | يُحسب آلياً (_compute_restricted_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة الاتصال في حالات الطوارئ يظهر بشرط |  |
| رقم الهاتف | Emergency Phone | `emergency_phone` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / جهة الاتصال في حالات الطوارئ  |  |
| Private Street | Private Street | `private_street` | نص قصير | اختياري |  | منقول آلياً من version_id.private_street | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Private Street2 | Private Street2 | `private_street2` | نص قصير | اختياري |  | منقول آلياً من version_id.private_street2 | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Private City | Private City | `private_city` | نص قصير | اختياري |  | منقول آلياً من version_id.private_city | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Private State | Private State | `private_state_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country.state» (res.country.state)؛ منقول آلياً من version_id.private_state_id | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Private Zip | Private Zip | `private_zip` | نص قصير | اختياري |  | منقول آلياً من version_id.private_zip | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Private Country | Private Country | `private_country_id` | اختيار سجل واحد من شاشة أخرى | اختياري | اليمن | من «res.country» (res.country)؛ منقول آلياً من version_id.private_country_id | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Home-Work Distance | Home-Work Distance | `distance_home_work` | رقم صحيح | اختياري |  | منقول آلياً من version_id.distance_home_work | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Home-Work Distance unit | Home-Work Distance unit | `distance_home_work_unit` | قائمة اختيارات ثابتة | إلزامي | كم | منقول آلياً من version_id.distance_home_work_unit؛ الخيارات: كم، ميل | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Marital Status | Marital Status | `marital` | قائمة اختيارات ثابتة | إلزامي | أعزب | منقول آلياً من version_id.marital؛ الخيارات: أعزب، متزوج، مقيم قانوني، أرمل، مطلّق | لا يُدخل (للعرض فقط) | شخصي / العائلة  |  |
| Spouse Legal Name | Spouse Legal Name | `spouse_complete_name` | نص قصير | اختياري |  | منقول آلياً من version_id.spouse_complete_name | لا يُدخل (للعرض فقط) | شخصي / العائلة يظهر بشرط |  |
| Spouse Birthdate | Spouse Birthdate | `spouse_birthdate` | تاريخ | اختياري |  | منقول آلياً من version_id.spouse_birthdate | لا يُدخل (للعرض فقط) | شخصي / العائلة يظهر بشرط |  |
| Dependent Children | Dependent Children | `children` | رقم صحيح | اختياري |  | منقول آلياً من version_id.children | لا يُدخل (للعرض فقط) | شخصي / العائلة  |  |
| Certificate Level | Certificate Level | `certificate` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: خريج، البكالوريوس، ماجستير، دكتور، غير ذلك | يُختار من القائمة المنسدلة | شخصي / التعليم  |  |
| Field of Study | Field of Study | `study_field` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / التعليم  |  |
| Id Card Name | Id Card Name | `id_card_name` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / المستندات يظهر بشرط |  |
| Driving License Name | Driving License Name | `driving_license_name` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / المستندات يظهر بشرط |  |
| ID Card Copy | ID Card Copy | `id_card` | ملف أو صورة | اختياري |  |  | رفع ملف | شخصي / المستندات  |  |
| Driving License | Driving License | `driving_license` | ملف أو صورة | اختياري |  |  | رفع ملف | شخصي / المستندات  |  |
| Apply Date | Apply Date | `departure_apply_date` | تاريخ | اختياري |  | منقول آلياً من version_id.departure_apply_date | لا يُدخل (للعرض فقط) | إنهاء التعاون  |  |
| End Reason | End Reason | `departure_reason_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «سبب المغادرة» (hr.departure.reason)؛ منقول آلياً من version_id.departure_reason_id | لا يُدخل (للعرض فقط) | إنهاء التعاون  |  |
| Dismissal Date | Dismissal Date | `dismissal_date` | تاريخ | اختياري |  | منقول آلياً من version_id.dismissal_date | لا يُدخل (للعرض فقط) | إنهاء التعاون  | تاريخ بدء إجراءات المغادرة وإخلاء الطرف. |
| السبب | Additional Information | `departure_description` | نص منسق | اختياري |  | منقول آلياً من version_id.departure_description | لا يُدخل (للعرض فقط) | إنهاء التعاون  |  |
| أرشفة الموظف في | Archive Employee On | `departure_action_date` | تاريخ | اختياري |  | منقول آلياً من version_id.departure_action_date | لا يُدخل (للعرض فقط) | إنهاء التعاون  | التاريخ الذي تُؤرشف فيه بطاقة الموظف (وحساب المستخدم المرتبط به، ما لم يكن مرتبطًا بموظف نشط آخر)، ويكون افتراضيًا في اليوم التالي لتاريخ المغادرة. إذا كان هذا التاريخ يوافق اليوم أو تاريخًا سابقًا، تُطبّق المغادرة فور التأكيد؛ وإلا فتُجدول لتنفيذها في ذلك الت |
| المستخدم | User | `user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users)؛ منقول آلياً من resource_id.user_id | لا يُدخل (للعرض فقط) | الإعدادات / المستخدم  | اسم المستخدم المرتبط بالمورد لإدارة وصوله. |
| Timezone | Timezone | `tz` | قائمة اختيارات ثابتة | إلزامي بشرط | UTC | منقول آلياً من version_id.tz؛ الخيارات: Africa/Abidjan، Africa/Accra، Africa/Addis_Ababa، Africa/Algiers، Africa/Asmara، Africa/Bamako، Africa/Bangui، Africa/Ba | لا يُدخل (للعرض فقط) | الإعدادات / المستخدم  | This field is used in order to define in which timezone the resources will work. |
| HR Responsible | HR Responsible | `hr_responsible_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «المستخدم» (res.users)؛ منقول آلياً من version_id.hr_responsible_id | لا يُدخل (للعرض فقط) | الإعدادات / المعتمِدون  | الشخص المسؤول عن تصديق عقود الموظفين. |
| الإجازات | Time Off Approver | `leave_manager_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users)؛ يُحسب آلياً (_compute_leave_manager) ويُحفظ | لا يُدخل (للعرض فقط) | الإعدادات / المعتمِدون  | قم بتحديد المستخدم المسؤول عن الموافقة على "إجازات" هذا الموظف.  إذا كان فارغاً، تتم الموافقة بواسطة مدير أو مانح الموافقة (يحدد في الإعدادات/المستخدمين). |
| الحضور | Attendance Approver | `attendance_manager_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users)؛ يُحسب آلياً (_compute_attendance_manager) ويُحفظ | لا يُدخل (للعرض فقط) | الإعدادات / المعتمِدون  | سيتمكن المستخدم الذي تم تعيينه في الحضور من الوصول إلى حضور الموظف من خلال التطبيق المخصص وسيتمكن من تعديله. |
| Hourly Cost | Hourly Cost | `hourly_cost` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل | الإعدادات / إعدادات التطبيق  |  |
| رمز PIN | PIN | `pin` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات / الحضور/نقطة البيع  | رمز PIN يُستخدم لتسجيل الدخول/الخروج في وضع Kiosk في تطبيق الحضور (إذا تم تمكينه في التهيئة) ولتغيير الكاشير في تطبيق نقطة البيع. |
| نوع البيع الافتراضي في الكاشير |  | `gs_pos_preset_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «تمكن من تحميل مجموعة من خيارات التهيئة بسهولة» (pos.preset) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | الإعدادات / الحضور/نقطة البيع  | يبدأ منه هذا الكاشير ويعود إليه بعد كل دفع. اتركه فارغاً ليأخذ نوع البيع الافتراضي لنقطة البيع. |
| رقم بطاقة الموظف | Badge ID | `barcode` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات / الحضور/نقطة البيع  | بطاقة الهوية المستخدمة للتعرف على الموظف. |
| External Code | External Code | `external_code` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات / تصدير  | استخدم هذا الكود لتصدير بياناتك إلى طرف خارجي |
| Currency | Currency | `gs_currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) | البدلات والرواتب / البدلات الشهرية يظهر بشرط |  |
| بدل سكن |  | `gs_allowance_housing` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل | البدلات والرواتب / البدلات الشهرية  |  |
| بدل مواصلات |  | `gs_allowance_transport` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل | البدلات والرواتب / البدلات الشهرية  |  |
| بدل إعاشة |  | `gs_allowance_food` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل | البدلات والرواتب / البدلات الشهرية  |  |
| بدلات أخرى |  | `gs_allowance_other` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل | البدلات والرواتب / البدلات الشهرية  |  |
| مشترك في التأمينات |  | `gs_si_enrolled` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | البدلات والرواتب / الاستقطاعات  |  |
| معفى من ضريبة المرتبات |  | `gs_tax_exempt` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | البدلات والرواتب / الاستقطاعات  |  |
| الاسم الأول |  | `gs_name_first` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الاسم الرباعي  |  |
| الاسم الثاني |  | `gs_name_second` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الاسم الرباعي  |  |
| الاسم الثالث |  | `gs_name_third` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الاسم الرباعي  |  |
| اللقب |  | `gs_name_family` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الاسم الرباعي  |  |
| تاريخ التعيين |  | `gs_hire_date` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | البيانات الوظيفية / التعيين  |  |
| نهاية الفترة التجريبية |  | `gs_probation_end` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | البيانات الوظيفية / التعيين  |  |
| تاريخ التثبيت |  | `gs_confirm_date` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | البيانات الوظيفية / التعيين  |  |
| الدرجة الوظيفية |  | `gs_grade` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / التعيين  |  |
| رقم البصمة |  | `gs_fingerprint_id` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / التعيين  |  |
| الضامن |  | `gs_guarantor` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الضامن  |  |
| هاتف الضامن |  | `gs_guarantor_phone` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الضامن  |  |
| المؤهلات والخبرات |  | `gs_qualification_ids` | جدول أسطر تابعة | اختياري |  | من «مؤهل أو خبرة» (gs.hr.qualification) | «إضافة سطر» داخل الجدول | المؤهلات والخبرات  |  |
| الوثائق |  | `gs_document_ids` | جدول أسطر تابعة | اختياري |  | من «وثيقة موظف» (gs.hr.document) | «إضافة سطر» داخل الجدول | الوثائق  |  |
| العهد |  | `gs_custody_ids` | جدول أسطر تابعة | اختياري |  | من «عهدة موظف» (gs.hr.custody) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | العهد والمخالفات  |  |
| المخالفات |  | `gs_violation_ids` | جدول أسطر تابعة | اختياري |  | من «مخالفة وجزاء» (gs.hr.violation) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | العهد والمخالفات  |  |
| الدورات |  | `gs_training_line_ids` | جدول أسطر تابعة | اختياري |  | من «متدرب في دورة» (gs.hr.training.line) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | التدريب والتقييم  |  |
| التقييمات |  | `gs_appraisal_ids` | جدول أسطر تابعة | اختياري |  | من «تقييم أداء موظف» (gs.hr.appraisal) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | التدريب والتقييم  |  |
| المخالصات |  | `gs_settlement_ids` | جدول أسطر تابعة | اختياري |  | من «نهاية الخدمة والمخالصة» (gs.hr.settlement) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | نهاية الخدمة  |  |
| دوره في الكاشير |  | `gs_pos_role_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «GOLDEN ERP role» (gs.role) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | صلاحيات الكاشير  | لموظف الكاشير الذي يدخل برقمه السري دون حساب مستخدم. إن كان للموظف حساب مستخدم تُضاف أدوار حسابه. |
| سقف خصم خاص بالموظف |  | `gs_pos_discount_limit` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | صلاحيات الكاشير  |  |
| سقف خصمه % |  | `gs_pos_max_discount` | رقم عشري | اختياري |  |  | يُكتب رقماً | صلاحيات الكاشير يظهر بشرط | يُطبَّق الأقل بين هذا وسقف دوره. |
| الصالات المسموحة |  | `gs_pos_floor_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «صالة المطعم» (restaurant.floor) | يُختار واحد أو أكثر من القائمة | صلاحيات الكاشير  | فارغ = كل الصالات. |
| القبض |  | `gs_pos_pay` | قائمة اختيارات ثابتة | إلزامي | حسب دوره | الخيارات: حسب دوره، مسموح، ممنوع | يُختار من القائمة المنسدلة | صلاحيات الكاشير  | الدفع وإيداع وسحب النقد في الكاشير. |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | مطعم الريف اليمني | من «الشركة» (res.company)؛ منقول آلياً من resource_id.company_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Total number of allocations | Total number of allocations | `allocations_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_allocation_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True | منقول آلياً من resource_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط | إذا تم تحويل قيمة الحقل النشط إلى خطأ، يمكنك إخفاء سجل مورد دون إزالته. |
| Company Country | Company Country | `company_country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country)؛ منقول آلياً من company_id.country_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Parent Company | Parent Company | `parent_company_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الشركة» (res.company)؛ منقول آلياً من company_id.parent_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Subordinates | Subordinates | `subordinate_ids` | جدول أسطر تابعة | اختياري |  | من «الموظف» (hr.employee)؛ يُحسب آلياً (_compute_subordinates) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | المرؤوسون المباشرون وغير المباشرين |
| Skills | Skills | `employee_skill_ids` | جدول أسطر تابعة | اختياري |  | من «مستوى المهارة المطلوب للموظف» (hr.employee.skill) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Display Certification Page | Display Certification Page | `display_certification_page` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_display_certification_page) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Work Contact | Work Contact | `work_contact_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Split Legal Name | Split Legal Name | `split_legal_name` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_split_legal_name) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | يُحدّد ما إذا كان الاسم القانوني مقسّمًا إلى حقلين للاسم الأول واسم العائلة بحسب دولة الموظف. |
| Allowed Country State | Allowed Country State | `allowed_country_state_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «res.country.state» (res.country.state)؛ منقول آلياً من version_id.allowed_country_state_ids | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Departure | Departure | `departure_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مغادرة الموظف / إنهاء الخدمة» (hr.employee.departure)؛ منقول آلياً من version_id.departure_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
**أسطر «Direct subordinates»** (الموظف): Employee Name (نص قصير)، Date Start (تاريخ)، Date End (تاريخ)

**أسطر «Resume lines»** (بند السيرة الذاتية لموظف): line_type_id (اختيار سجل واحد من شاشة أخرى)، Employee Name (نص قصير)، description (نص منسق)، Date Start (تاريخ)، Date End (تاريخ)، is_course (نعم / لا (مربع اختيار))، duration (رقم صحيح)، external_url (نص قصير)، certificate_file (ملف أو صورة)

**أسطر «Current Employee Skill»** (مستوى المهارة المطلوب للموظف): skill_id (اختيار سجل واحد من شاشة أخرى)، skill_level_id (اختيار سجل واحد من شاشة أخرى)، level_progress (رقم صحيح)، skill_type_id (اختيار سجل واحد من شاشة أخرى)، valid_to (تاريخ)، is_certification (نعم / لا (مربع اختيار))، من (تاريخ)، certificate_file (ملف أو صورة)

**أسطر «Certification»** (مستوى المهارة المطلوب للموظف): skill_id (اختيار سجل واحد من شاشة أخرى)، skill_level_id (اختيار سجل واحد من شاشة أخرى)، level_progress (رقم صحيح)، skill_type_id (اختيار سجل واحد من شاشة أخرى)، valid_to (تاريخ)، is_certification (نعم / لا (مربع اختيار))، من (تاريخ)، certificate_file (ملف أو صورة)

**أسطر «المؤهلات والخبرات»** (مؤهل أو خبرة): Employee Name (نص قصير)، kind (قائمة اختيارات ثابتة)، specialty (نص قصير)، institution (نص قصير)، grade (نص قصير)، date_from (تاريخ)، date_to (تاريخ)

**أسطر «الوثائق»** (وثيقة موظف): doc_type (قائمة اختيارات ثابتة)، number (نص قصير)، issuer (نص قصير)، date_issue (تاريخ)، date_expiry (تاريخ)، days_left (رقم صحيح)، alert (قائمة اختيارات ثابتة)، file (ملف أو صورة)، file_name (نص قصير)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| دعوة | إجراء برمجي `action_send_invitation` | بحسب حالة السجل | لا | زر «دعوة»: يرسل السجل (بريد أو رسالة). | Create a user and send a password-reset (invitation) e-mail to the linked user. (`hr/models/hr_employee.py`) |
| calendar_today | إجراء برمجي `action_time_off_dashboard` | بحسب حالة السجل | لا | ينفذ `action_time_off_dashboard`. |  (`hr_holidays/models/hr_employee.py`) |
| schedule | إجراء برمجي `action_open_last_month_attendances` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`hr_attendance/models/hr_employee.py`) |
| contact_mail | إجراء برمجي `action_related_contacts` | بحسب حالة السجل | لا | ينفذ `action_related_contacts`. |  (`hr/models/hr_employee.py`) |
| contact_page | إجراء برمجي `action_open_versions` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`hr/models/hr_employee.py`) |
| تخصيص الرواتب | إجراء برمجي `action_open_allocation_wizard` | دائماً | لا | زر «تخصيص الرواتب»: يفتح شاشة مرتبطة. |  (`hr/models/hr_employee.py`) |
| الوثوق بالحساب البنكي | إجراء برمجي `action_toggle_primary_bank_account_trust` | بحسب حالة السجل | لا | زر «الوثوق بالحساب البنكي»: ينفذ الإجراء `action_toggle_primary_bank_account_trust` على «الموظف». |  (`hr/models/hr_employee.py`) |
| عدم الوثوق بالحساب البنكي | إجراء برمجي `action_toggle_primary_bank_account_trust` | بحسب حالة السجل | لا | زر «عدم الوثوق بالحساب البنكي»: ينفذ الإجراء `action_toggle_primary_bank_account_trust` على «الموظف». |  (`hr/models/hr_employee.py`) |
| إلغاء إنهاء التعاون | إجراء برمجي `action_cancel_departure` | بحسب حالة السجل | لا | زر «إلغاء إنهاء التعاون»: يلغي السجل. | Cancel the employee's departure: unarchive, restore the contract end date and delete the departure.  The contract end date saved on the departure (``last_contract_date_end``) is restored on the contract that was ended. Versions deleted when the departure was applied are not restored. (`hr/models/hr_employee.py`) |
| إنشاء | إجراء برمجي `generate_random_barcode` | بحسب حالة السجل | لا | زر «إنشاء»: ينشئ السجلات آلياً. |  (`hr/models/hr_employee.py`) |
| قراءة الشارة | إجراء برمجي `open_barcode_scanner` | بحسب حالة السجل | لا | زر «قراءة الشارة»: يفتح شاشة مرتبطة. |  (`hr_attendance/models/hr_employee.py`) |
| طباعة الشارة | يفتح شاشة `344` | بحسب حالة السجل | لا | يفتح شاشة «طباعة الشارة». |  |

#### البحث والفلاتر

- **يُبحث في:** الموظف، رقم الموظف، Department، المدير، Contract Start Date، Job، Skills، Tags
- **فلاتر جاهزة:** أنشطتي، الأنشطة المتأخرة، أنشطة اليوم، الأنشطة المستقبلية، حاضر، عقد دائم، عقد محدد المدة، فترة الإخطار، خارج العقد، بداية العقد، نهاية العقد، مؤرشف، المدير، القسم، المسمى الوظيفي، وسوم الموظفين، نوع الموظف، Today's Work Location، تاريخ المغادرة، الخصائص
- **تجميع حسب:** المدير، القسم، المسمى الوظيفي، وسوم الموظفين، نوع الموظف، Today's Work Location، بداية العقد، تاريخ المغادرة، الخصائص

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_salary_distribution` في `hr/models/hr_employee.py`
- تحقق برمجي `_verify_barcode` في `hr/models/hr_employee.py`
- تحقق برمجي `_verify_pin` في `hr/models/hr_employee.py`
- قاعدة في قاعدة البيانات `hr_employee_barcode_uniq`: The Badge ID must be unique, this one is already assigned to another employee.
- قاعدة في قاعدة البيانات `hr_employee_user_uniq`: A user cannot be linked to multiple employees in the same company.
- قاعدة في قاعدة البيانات `hr_employee_gs_code_unique`: رقم الموظف مستخدم لموظف آخر.


## الرواتب / قسائم الرواتب

<a id="s409"></a>

### 5.30 قسائم الرواتب — Payslip

- **المسار:** الرواتب / قسائم الرواتب
- **البيانات:** Payslip (`gs.payslip`، الجدول `gs_payslip`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form,pivot
- **الهدف:** عرض وإدارة سجلات «Payslip».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإ)؛ الموظفون / المدير (عتإح)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids)]` فقط
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الرواتب / كشوف الرواتب الشهرية؛ الفوترة / التهيئة / المحاسبة / العملات؛ الفوترة / العملاء / فواتير العملاء؛ الموظفون / شؤون الموظفين

![قسائم الرواتب: قائمة السجلات](images/m409_1.jpg)

*الصورة: قسائم الرواتب — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 5 | من | عمود | تاريخ |
| 6 | الراتب الأساسي | عمود | مبلغ مالي |
| 7 | البدلات | عمود | مبلغ مالي |
| 8 | أيام الغياب بدون أجر | عمود | رقم عشري |
| 9 | ساعات إضافية | عمود | رقم عشري |
| 10 | إجمالي الاستحقاق | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 11 | تأمينات (الموظف) | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 12 | ضريبة المرتبات | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 13 | خصم السلف | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 14 | صافي الراتب | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 15 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: مسودة، معتمدة، مرحّلة |

![قسائم الرواتب: سجل جديد (لم يُحفظ)](images/m409_2.jpg)

*الصورة: قسائم الرواتب — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | جلب الحضور | زر | يسحب أيام الحضور وساعات الإضافي من تطبيق الحضور لفترة القسيمة. |
| 4 | اعتماد | زر | يعتمد القسيمة. |
| 5 | مرحّلة معتمدة مسودة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 6 | Name | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_name) ويُحفظ |
| 7 | الموظف | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «الموظف» (hr.employee) |
| 8 | من | حقل | تاريخ، إلزامي |
| 9 | إلى | حقل | تاريخ، إلزامي |
| 10 | أيام الحضور | حقل | رقم عشري، اختياري |
| 11 | أيام الغياب بدون أجر | حقل | رقم عشري، اختياري |
| 12 | ساعات إضافية | حقل | رقم عشري، اختياري |
| 13 | الراتب الأساسي | حقل | مبلغ مالي، اختياري |
| 14 | البدلات | حقل | مبلغ مالي، اختياري |
| 15 | قيمة الإضافي | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 16 | مكافأة | حقل | مبلغ مالي، اختياري |
| 17 | خصم الغياب | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 18 | إجمالي الاستحقاق | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 19 | وعاء التأمينات | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 20 | تأمينات (الموظف) | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 21 | الوعاء الضريبي | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 22 | ضريبة المرتبات | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 23 | خصم السلف | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 24 | جزاءات | حقل | مبلغ مالي، اختياري |
| 25 | إجمالي الاستقطاعات | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 26 | صافي الراتب | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 27 | تأمينات (المنشأة) | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 28 | ملاحظات | حقل | نص طويل، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| الحالة |  | `state` | قائمة اختيارات ثابتة | اختياري | مسودة | الخيارات: مسودة، معتمدة، مرحّلة | يُختار من القائمة المنسدلة |   |  |
| Name | Name | `name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_name) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| الموظف |  | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| من |  | `date_from` | تاريخ | إلزامي |  |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| إلى |  | `date_to` | تاريخ | إلزامي |  |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| كشف الرواتب |  | `run_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «Payroll run» (gs.payslip.run) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | مطعم الريف اليمني | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| أيام الحضور |  | `worked_days` | رقم عشري | اختياري |  |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات | الحضور  |  |
| أيام الغياب بدون أجر |  | `absence_days` | رقم عشري | اختياري |  |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات | الحضور  |  |
| ساعات إضافية |  | `overtime_hours` | رقم عشري | اختياري |  |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات | الحضور  |  |
| الراتب الأساسي |  | `basic` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل، وللقراءة فقط في بعض الحالات | الاستحقاقات  |  |
| البدلات |  | `allowances` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل، وللقراءة فقط في بعض الحالات | الاستحقاقات  |  |
| قيمة الإضافي |  | `overtime_amount` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) | الاستحقاقات  |  |
| مكافأة |  | `bonus` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل، وللقراءة فقط في بعض الحالات | الاستحقاقات  |  |
| خصم الغياب |  | `absence_deduction` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) | الاستحقاقات  |  |
| إجمالي الاستحقاق |  | `gross` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) | الاستحقاقات  |  |
| وعاء التأمينات |  | `si_base` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) | الاستقطاعات  |  |
| تأمينات (الموظف) |  | `si_employee` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) | الاستقطاعات  |  |
| الوعاء الضريبي |  | `taxable` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) | الاستقطاعات  |  |
| ضريبة المرتبات |  | `tax` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) | الاستقطاعات  |  |
| خصم السلف |  | `advance_deduction` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) | الاستقطاعات  |  |
| جزاءات |  | `penalty` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل، وللقراءة فقط في بعض الحالات | الاستقطاعات  |  |
| إجمالي الاستقطاعات |  | `total_deductions` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) | الاستقطاعات  |  |
| صافي الراتب |  | `net` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) | الاستقطاعات  |  |
| أقساط السلف |  | `advance_line_ids` | جدول أسطر تابعة | اختياري |  | من «Advance installment on a payslip» (gs.payslip.advance) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | أقساط السلف  |  |
| تأمينات (المنشأة) |  | `si_employer` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| القيد |  | `move_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «قيد اليومية» (account.move) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| ملاحظات |  | `note` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |

<!--/detail-->
**أسطر «أقساط السلف»** (Advance installment on a payslip): advance_id (اختيار سجل واحد من شاشة أخرى)، Currency (اختيار سجل واحد من شاشة أخرى)، amount (مبلغ مالي)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| جلب الحضور | إجراء برمجي `action_fetch_attendance` | بحسب حالة السجل | لا | يسحب أيام الحضور وساعات الإضافي من تطبيق الحضور لفترة القسيمة. | Days present and overtime hours from the Attendance app for the period. (`gs_payroll/models/payslip.py`) |
| اعتماد | إجراء برمجي `action_confirm` | بحسب حالة السجل | لا | يعتمد القسيمة. |  (`gs_payroll/models/payslip.py`) |
| ترحيل القيد | إجراء برمجي `action_post` | بحسب حالة السجل | لا | يرحّل قيد القسيمة: المصروف مقابل الصافي والضريبة والتأمينات والسلف والجزاءات. |  (`gs_hr/models/payslip.py`) |
| إرجاع لمسودة | إجراء برمجي `action_draft` | بحسب حالة السجل | لا | يعيد القسيمة مسودة للتعديل. |  (`gs_payroll/models/payslip.py`) |

#### حالات السجل

مسودة ← معتمدة ← مرحّلة

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** Name

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `gs_payslip_employee_period_unique`: قسيمة واحدة للموظف في الفترة.


## الرواتب / كشوف الرواتب الشهرية

<a id="s408"></a>

### 5.31 كشوف الرواتب الشهرية — Payroll run

- **المسار:** الرواتب / كشوف الرواتب الشهرية
- **البيانات:** Payroll run (`gs.payslip.run`، الجدول `gs_payslip_run`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «Payroll run».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإ)؛ الموظفون / المدير (عتإح)؛ GOLDEN ERP: مدير الشركة (عتإح)؛ GOLDEN ERP: مدير الموارد البشرية (عتإح)؛ GOLDEN ERP: مراقب ومراجع (ع)؛ GOLDEN ERP: مسؤول الموارد البشرية (عتإ)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids)]` فقط
- **شاشات مرتبطة:** الرواتب / قسائم الرواتب؛ الفوترة / التهيئة / المحاسبة / العملات؛ الفوترة / العملاء / فواتير العملاء؛ الفوترة / لوحة المتابعة

![كشوف الرواتب الشهرية: قائمة السجلات](images/m408_1.jpg)

*الصورة: كشوف الرواتب الشهرية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | كشف الرواتب | عمود | نص قصير |
| 5 | من | عمود | تاريخ |
| 6 | إلى | عمود | تاريخ |
| 7 | إجمالي الاستحقاق | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_totals) ولا يُحفظ |
| 8 | صافي الرواتب | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_totals) ولا يُحفظ |
| 9 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: مسودة، معتمد، مرحّل، مصروف |

![كشوف الرواتب الشهرية: سجل جديد (لم يُحفظ)](images/m408_2.jpg)

*الصورة: كشوف الرواتب الشهرية — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | إنشاء القسائم | زر | ينشئ قسيمة راتب لكل موظف نشط له راتب، ولا يكرر من هو موجود في الكشف. |
| 4 | مصروف مرحّل معتمد مسودة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 5 | رواتب ديسمبر 2026 | حقل | نص قصير، إلزامي |
| 6 | من | حقل | تاريخ، إلزامي |
| 7 | إلى | حقل | تاريخ، إلزامي |
| 8 | إجمالي الاستحقاق | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_totals) ولا يُحفظ |
| 9 | التأمينات (الموظف + المنشأة) | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_totals) ولا يُحفظ |
| 10 | الضريبة | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_totals) ولا يُحفظ |
| 11 | صافي الرواتب | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_totals) ولا يُحفظ |
| 12 | القسائم | حقل | جدول أسطر تابعة، اختياري؛ من «Payslip» (gs.payslip) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| الحالة |  | `state` | قائمة اختيارات ثابتة | اختياري | مسودة | الخيارات: مسودة، معتمد، مرحّل، مصروف | يُختار من القائمة المنسدلة |   |  |
| كشف الرواتب |  | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| من |  | `date_from` | تاريخ | إلزامي | 2026-12-01 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| إلى |  | `date_to` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| الصرف من |  | `payment_journal_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «دفتر اليومية» (account.journal) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| إجمالي الاستحقاق |  | `total_gross` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_totals) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| التأمينات (الموظف + المنشأة) |  | `total_si` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_totals) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| الضريبة |  | `total_tax` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_totals) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| صافي الرواتب |  | `total_net` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_totals) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| قيد الصرف |  | `payment_move_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «قيد اليومية» (account.move) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| القسائم |  | `slip_ids` | جدول أسطر تابعة | اختياري |  | من «Payslip» (gs.payslip) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات |   |  |

<!--/detail-->
**أسطر «القسائم»** (Payslip): Currency (اختيار سجل واحد من شاشة أخرى)، employee_id (اختيار سجل واحد من شاشة أخرى)، من (تاريخ)، إلى (تاريخ)، basic (مبلغ مالي)، allowances (مبلغ مالي)، worked_days (رقم عشري)، absence_days (رقم عشري)، overtime_hours (رقم عشري)، bonus (مبلغ مالي)، penalty (مبلغ مالي)، gross (مبلغ مالي)، si_employee (مبلغ مالي)، tax (مبلغ مالي)، advance_deduction (مبلغ مالي)، net (مبلغ مالي)، الحالة (قائمة اختيارات ثابتة)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إنشاء القسائم | إجراء برمجي `action_generate` | بحسب حالة السجل | لا | ينشئ قسيمة راتب لكل موظف نشط له راتب، ولا يكرر من هو موجود في الكشف. | One payslip per active employee with a wage, not already in this run. (`gs_payroll/models/payslip.py`) |
| اعتماد الكشف | إجراء برمجي `action_confirm` | بحسب حالة السجل | لا | يعتمد كشف الرواتب. مع سياسة فصل المهام يلزم معتمدان غير المُعِدّ، ولا يُحذف الكشف بعد اعتماده. |  (`gs_access_payroll/models/payroll.py`) |
| ترحيل القيود | إجراء برمجي `action_post` | بحسب حالة السجل | لا | يرحّل قيود الرواتب: المصروف مقابل الصافي المستحق والضريبة والتأمينات والسلف والجزاءات. |  (`gs_payroll/models/payslip.py`) |
| صرف الرواتب | إجراء برمجي `action_pay` | بحسب حالة السجل | لا | يصرف صافي الرواتب: مدين الرواتب المستحقة، دائن الصندوق أو البنك. | Pays the net salaries: Dr salaries payable / Cr cash or bank. (`gs_payroll/models/payslip.py`) |
| طباعة القسائم | إجراء برمجي `action_print` | بحسب حالة السجل | لا | يطبع كشف الرواتب. |  (`gs_payroll/models/payslip.py`) |

#### حالات السجل

مسودة ← معتمد ← مرحّل ← مصروف

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** كشف الرواتب


## الموظفون / الأقسام

<a id="s201"></a>

### 5.32 الأقسام — Departments

- **المسار:** الموظفون / الأقسام
- **Path:** Employees / Departments
- **البيانات:** القسم (`hr.department`، الجدول `hr_department`)
- **عدد السجلات في نسخة الاختبار:** 1
- **طرق العرض:** kanban,list,form
- **الهدف (من نص المساعدة في الشاشة):** إنشاء قسم جديد                                        قم بتنظيم الموظفين حسب القسم واحصل على نظرة عامة على كل من.                     النفقات والجداول الزمنية والإجازات والتوظيف وما إلى ذلك.
- **تعرض فقط:** السجلات التي تحقق الشرط `[("has_read_access", "=", True)]`
- **من يرى الشاشة في القائمة:** الدور / مستخدم بصلاحيات محدودة
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عإح)؛ الموظفون / المسؤول: إدارة كافة الموظفين (ت)؛ GOLDEN ERP: مدير الشركة (عتإ)؛ GOLDEN ERP: مدير الموارد البشرية (عتإ)؛ GOLDEN ERP: مراقب ومراجع (ع)؛ GOLDEN ERP: مسؤول الموارد البشرية (ع)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ الدور / مستخدم بصلاحيات محدودة (ت)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الموظفون / الأقسام؛ الموظفون / شؤون الموظفين

![الأقسام: قائمة السجلات](images/m201_1.jpg)

*الصورة: الأقسام — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر |  |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | بطاقة سجل | بطاقة | بطاقة سجل: الضغط عليها يفتح السجل. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | اختياري | مطعم الريف اليمني | من «الشركة» (res.company)؛ يُحسب آلياً (_compute_company_id) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| الموظفون | Total Employee | `total_employee` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_total_employee) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| الخطط | Plans Count | `plans_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_plan_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Department Name | Department Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Manager | Manager | `manager_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Parent Department | Parent Department | `parent_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Child Departments | Child Departments | `child_ids` | جدول أسطر تابعة | اختياري |  | من «القسم» (hr.department) | «إضافة سطر» داخل الجدول |  يظهر بشرط |  |
| اللون | Color Index | `color` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| group | إجراء برمجي `action_employee_from_department` | دائماً | لا | ينفذ `action_employee_from_department`. |  (`hr/models/hr_department.py`) |
| format_list_bulleted | إجراء برمجي `action_plan_from_department` | دائماً | لا | ينفذ `action_plan_from_department`. |  (`hr/models/hr_department.py`) |

#### البحث والفلاتر

- **يُبحث في:** القسم، Manager
- **فلاتر جاهزة:** مؤرشف


## الموظفون / التدريب والتأهيل

<a id="s288"></a>

### 5.33 الشهادات — Certifications

- **المسار:** الموظفون / التدريب والتأهيل / الشهادات
- **Path:** Employees / Learning / Certifications
- **نوع الشاشة:** إجراء يُنفذ عند الضغط على القائمة

![الشهادات: الشاشة](images/m288_1.jpg)

*الصورة: الشهادات — الشاشة*

<a id="s289"></a>

### 5.34 حضور الدورات التدريبية — Training Attendances

- **المسار:** الموظفون / التدريب والتأهيل / حضور الدورات التدريبية
- **Path:** Employees / Learning / Training Attendances
- **البيانات:** بند السيرة الذاتية لموظف (`hr.resume.line`، الجدول `hr_resume_line`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,kanban,form,calendar
- **الهدف:** عرض وإدارة سجلات «بند السيرة الذاتية لموظف».
- **تعرض فقط:** السجلات التي تحقق الشرط `[('line_type_id.is_course', '=', True), ('company_id', 'in', allowed_company_ids)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ الدور / مستخدم بصلاحيات محدودة (تإح)
- **شاشات مرتبطة:** الموظفون / التهيئة / السيرة الذاتية / الأقسام؛ الموظفون / شؤون الموظفين

![حضور الدورات التدريبية: قائمة السجلات](images/m289_1.jpg)

*الصورة: حضور الدورات التدريبية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 5 | عنوان التدريب | عمود | نص قصير |
| 6 | التاريخ | عمود | تاريخ |
| 7 | قسم السيرة الذاتية | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نوع بند السيرة الذاتية» (hr.resume.line.type) |
| 8 | الشهادة | عمود | ملف أو صورة |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Type | Type | `line_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع بند السيرة الذاتية» (hr.resume.line.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| الموظف | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Course Type | Course Type | `course_type` | قائمة اختيارات ثابتة | إلزامي | خارجي | الخيارات: خارجي | يُختار من القائمة المنسدلة |  يظهر بشرط |  |
| External URL | External URL | `external_url` | نص قصير | اختياري |  | يُحسب آلياً (_compute_external_url) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Date Start | Date Start | `date_start` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب |   |  |
| Date End | Date End | `date_end` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |   |  |
| Duration | Duration | `duration` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   |  |
| Certificate | Certificate | `certificate_file` | ملف أو صورة | اختياري |  |  | رفع ملف |   |  |
| Properties | Properties | `resume_line_properties` | خصائص إضافية | اختياري |  | يُحسب آلياً (_compute) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Description | Description | `description` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص |   |  |
| Course | Course | `is_course` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من line_type_id.is_course | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Department

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `hr_resume_line_date_check`: The start date must be anterior to the end date.


## الموظفون / التدريب والتقييم

<a id="s431"></a>

### 5.35 الدورات التدريبية

- **المسار:** الموظفون / التدريب والتقييم / الدورات التدريبية
- **Path:** Employees / التدريب والتقييم / الدورات التدريبية
- **البيانات:** دورة تدريبية (`gs.hr.training`، الجدول `gs_hr_training`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «دورة تدريبية».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ GOLDEN ERP: مدير الشركة (عتإح)؛ GOLDEN ERP: مدير الفرع (ع)؛ GOLDEN ERP: مدير الموارد البشرية (عتإح)؛ GOLDEN ERP: مراقب ومراجع (ع)؛ GOLDEN ERP: مسؤول الموارد البشرية (عتإ)
- **شاشات مرتبطة:** الفوترة / التهيئة / المحاسبة / العملات

![الدورات التدريبية: قائمة السجلات](images/m431_1.jpg)

*الصورة: الدورات التدريبية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اسم الدورة | عمود | نص قصير |
| 5 | نوع الدورة | عمود | قائمة اختيارات ثابتة؛ الخيارات: داخلية، خارجية |
| 6 | المدرب أو الجهة | عمود | نص قصير |
| 7 | من | عمود | تاريخ |
| 8 | إلى | عمود | تاريخ |
| 9 | عدد الساعات | عمود | رقم عشري |
| 10 | عدد المتدربين | عمود | رقم صحيح؛ يُحسب آلياً (_compute_counts) ويُحفظ |
| 11 | الناجحون | عمود | رقم صحيح؛ يُحسب آلياً (_compute_counts) ويُحفظ |
| 12 | التكلفة | عمود | مبلغ مالي |
| 13 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: مخططة، قيد التنفيذ، منتهية، ملغاة |

![الدورات التدريبية: سجل جديد (لم يُحفظ)](images/m431_2.jpg)

*الصورة: الدورات التدريبية — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | بدء الدورة | زر | يبدأ الدورة (قيد التنفيذ). |
| 4 | إلغاء | زر | يلغي الدورة. |
| 5 | منتهية قيد التنفيذ مخططة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 6 | المتدربون | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 7 | محاور الدورة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 8 | اسم الدورة | حقل | نص قصير، إلزامي |
| 9 | نوع الدورة | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: داخلية، خارجية |
| 10 | المدرب أو الجهة | حقل | نص قصير، اختياري |
| 11 | المكان | حقل | نص قصير، اختياري |
| 12 | من | حقل | تاريخ، إلزامي |
| 13 | إلى | حقل | تاريخ، إلزامي |
| 14 | عدد الساعات | حقل | رقم عشري، اختياري |
| 15 | التكلفة | حقل | مبلغ مالي، اختياري |
| 16 | المتدربون | حقل | جدول أسطر تابعة، اختياري؛ من «متدرب في دورة» (gs.hr.training.line) |

![الدورات التدريبية: السجل — تبويب «محاور الدورة»](images/m431_2_1.jpg)

*الصورة: الدورات التدريبية — السجل — تبويب «محاور الدورة»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | بدء الدورة | زر | يبدأ الدورة (قيد التنفيذ). |
| 4 | إلغاء | زر | يلغي الدورة. |
| 5 | منتهية قيد التنفيذ مخططة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 6 | المتدربون | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 7 | محاور الدورة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 8 | اسم الدورة | حقل | نص قصير، إلزامي |
| 9 | نوع الدورة | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: داخلية، خارجية |
| 10 | المدرب أو الجهة | حقل | نص قصير، اختياري |
| 11 | المكان | حقل | نص قصير، اختياري |
| 12 | من | حقل | تاريخ، إلزامي |
| 13 | إلى | حقل | تاريخ، إلزامي |
| 14 | عدد الساعات | حقل | رقم عشري، اختياري |
| 15 | التكلفة | حقل | مبلغ مالي، اختياري |
| 16 | محاور الدورة | حقل | نص طويل، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| الحالة |  | `state` | قائمة اختيارات ثابتة | إلزامي | مخططة | الخيارات: مخططة، قيد التنفيذ، منتهية، ملغاة | يُختار من القائمة المنسدلة |   |  |
| اسم الدورة |  | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| نوع الدورة |  | `kind` | قائمة اختيارات ثابتة | إلزامي | داخلية | الخيارات: داخلية، خارجية | يُختار من القائمة المنسدلة |   |  |
| المدرب أو الجهة |  | `trainer` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| المكان |  | `place` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| من |  | `date_from` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب |   |  |
| إلى |  | `date_to` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب |   |  |
| عدد الساعات |  | `hours` | رقم عشري | اختياري |  |  | يُكتب رقماً |   |  |
| التكلفة |  | `cost` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل |   |  |
| المتدربون |  | `line_ids` | جدول أسطر تابعة | اختياري |  | من «متدرب في دورة» (gs.hr.training.line) | «إضافة سطر» داخل الجدول | المتدربون  |  |
| محاور الدورة |  | `topics` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | محاور الدورة  |  |

<!--/detail-->
**أسطر «المتدربون»** (متدرب في دورة): employee_id (اختيار سجل واحد من شاشة أخرى)، attendance (رقم عشري)، score (رقم عشري)، result (قائمة اختيارات ثابتة)، certificate (ملف أو صورة)، certificate_name (نص قصير)، note (نص قصير)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| بدء الدورة | إجراء برمجي `action_start` | بحسب حالة السجل | لا | يبدأ الدورة (قيد التنفيذ). |  (`gs_hr/models/hr_phase2.py`) |
| إنهاء الدورة | إجراء برمجي `action_done` | بحسب حالة السجل | لا | ينهي الدورة. |  (`gs_hr/models/hr_phase2.py`) |
| إلغاء | إجراء برمجي `action_cancel` | بحسب حالة السجل | لا | يلغي الدورة. |  (`gs_hr/models/hr_phase2.py`) |
| إرجاع إلى مخططة | إجراء برمجي `action_plan` | بحسب حالة السجل | لا | يعيد الدورة إلى «مخططة». |  (`gs_hr/models/hr_phase2.py`) |

#### حالات السجل

مخططة ← قيد التنفيذ ← منتهية ← ملغاة

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** اسم الدورة

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_dates` في `gs_hr/models/hr_phase2.py`

<a id="s432"></a>

### 5.36 تقييم الأداء

- **المسار:** الموظفون / التدريب والتقييم / تقييم الأداء
- **Path:** Employees / التدريب والتقييم / تقييم الأداء
- **البيانات:** تقييم أداء موظف (`gs.hr.appraisal`، الجدول `gs_hr_appraisal`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «تقييم أداء موظف».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإ)؛ الموظفون / المدير (عتإح)؛ GOLDEN ERP: مدير الشركة (عتإح)؛ GOLDEN ERP: مدير الفرع (ع)؛ GOLDEN ERP: مدير الموارد البشرية (عتإح)؛ GOLDEN ERP: مراقب ومراجع (ع)؛ GOLDEN ERP: مسؤول الموارد البشرية (عتإ)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون؛ الموظفون / الأقسام؛ الموظفون / شؤون الموظفين

![تقييم الأداء: قائمة السجلات](images/m432_1.jpg)

*الصورة: تقييم الأداء — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الرقم | عمود | نص قصير |
| 5 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 6 | القسم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «القسم» (hr.department)؛ منقول آلياً من employee_id.department_id |
| 7 | تاريخ التقييم | عمود | تاريخ |
| 8 | الفترة من | عمود | تاريخ |
| 9 | إلى | عمود | تاريخ |
| 10 | المقيّم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users) |
| 11 | النتيجة % | عمود | رقم عشري؛ يُحسب آلياً (_compute_total) ويُحفظ |
| 12 | التقدير | عمود | نص قصير؛ يُحسب آلياً (_compute_total) ويُحفظ |
| 13 | التوصية | عمود | قائمة اختيارات ثابتة؛ الخيارات: لا شيء، مكافأة، ترقية، تدريب، إنذار |
| 14 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: مسودة، معتمد |

![تقييم الأداء: سجل جديد (لم يُحفظ)](images/m432_2.jpg)

*الصورة: تقييم الأداء — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | اعتماد التقييم | زر | يعتمد التقييم. |
| 4 | معتمد مسودة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 5 | الرقم | حقل | نص قصير، اختياري |
| 6 | الموظف | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «الموظف» (hr.employee) |
| 7 | المقيّم | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «المستخدم» (res.users) |
| 8 | تاريخ التقييم | حقل | تاريخ، إلزامي |
| 9 | فترة التقييم | حقل | تاريخ، إلزامي |
| 10 | إلى | حقل | تاريخ، إلزامي |
| 11 | البنود | حقل | جدول أسطر تابعة، اختياري؛ من «بند في تقييم» (gs.hr.appraisal.line) |
| 12 | النتيجة % | حقل | رقم عشري، اختياري؛ يُحسب آلياً (_compute_total) ويُحفظ |
| 13 | التقدير | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_total) ويُحفظ |
| 14 | نقاط القوة | حقل | نص طويل، اختياري |
| 15 | ما يحتاج إلى تحسين | حقل | نص طويل، اختياري |
| 16 | التوصية | حقل | قائمة اختيارات ثابتة، اختياري؛ الخيارات: لا شيء، مكافأة، ترقية، تدريب، إنذار |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| الحالة |  | `state` | قائمة اختيارات ثابتة | إلزامي | مسودة | الخيارات: مسودة، معتمد | يُختار من القائمة المنسدلة |   |  |
| الرقم |  | `name` | نص قصير | اختياري | جديد |  | يُكتب باليد |   |  |
| الموظف |  | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| القسم |  | `department_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department)؛ منقول آلياً من employee_id.department_id | لا يُدخل (للعرض فقط) |   |  |
| المقيّم |  | `evaluator_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| تاريخ التقييم |  | `date` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| الفترة من |  | `period_from` | تاريخ | إلزامي | 2026-06-30 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| إلى |  | `period_to` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| البنود |  | `line_ids` | جدول أسطر تابعة | اختياري |  | من «بند في تقييم» (gs.hr.appraisal.line) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات |   |  |
| النتيجة % |  | `total` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_total) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| التقدير |  | `grade` | نص قصير | اختياري |  | يُحسب آلياً (_compute_total) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| نقاط القوة |  | `strengths` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر)، وللقراءة فقط في بعض الحالات |   |  |
| ما يحتاج إلى تحسين |  | `improvements` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر)، وللقراءة فقط في بعض الحالات |   |  |
| التوصية |  | `recommendation` | قائمة اختيارات ثابتة | اختياري | لا شيء | الخيارات: لا شيء، مكافأة، ترقية، تدريب، إنذار | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   |  |

<!--/detail-->
**أسطر «البنود»** (بند في تقييم): criterion_id (اختيار سجل واحد من شاشة أخرى)، weight (رقم عشري)، score (رقم عشري)، note (نص قصير)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| اعتماد التقييم | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | يعتمد التقييم. |  (`gs_hr/models/hr_phase2.py`) |
| إرجاع إلى مسودة | إجراء برمجي `action_draft` | بحسب حالة السجل | لا | يعيد التقييم مسودة. |  (`gs_hr/models/hr_phase2.py`) |

#### حالات السجل

مسودة ← معتمد

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** الرقم

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_period` في `gs_hr/models/hr_phase2.py`


## الموظفون / التقارير

<a id="s455"></a>

### 5.37 كشف الرواتب — GOLDEN ERP report

- **المسار:** الموظفون / التقارير / كشف الرواتب
- **Path:** Employees / Reporting / كشف الرواتب
- **البيانات:** GOLDEN ERP report (`gs.report`، الجدول `gs_report`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «GOLDEN ERP report».
- **من يرى الشاشة في القائمة:** الموظفون / المسؤول: إدارة كافة الموظفين
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (عتإح)
- **شاشات مرتبطة:** الفوترة / التهيئة / المحاسبة / العملات؛ الفوترة / التهيئة / المحاسبة / دليل الحسابات؛ المخزون / التقارير / المخزون؛ المخزون / التهيئة / الأصناف / مجموعات الأصناف؛ المخزون / التهيئة / المخازن / المخازن؛ المشتريات / الطلبات / الموردون؛ الموظفون / الأقسام؛ نقطة البيع / نقاط البيع

![كشف الرواتب: السجل](images/m455_1.jpg)

*الصورة: كشف الرواتب — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | العنوان | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_title) ولا يُحفظ |
| 2 | التقرير | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: كشف حساب تفصيلي، أعمار الديون، أرصدة الأصناف في المخازن، حركة صنف، المبيعات حسب الصنف، المبيعات اليومية، المبيعات حسب الكاشير ونقطة البيع، المقبوضات حسب طريقة الدفع، المشتريات حسب الصنف، المشتريات حسب المورد، كشف الرواتب، ملخص شؤون الموظفين |
| 3 | القسم | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «القسم» (hr.department) |
| 4 | من تاريخ | حقل | تاريخ، إلزامي |
| 5 | إلى تاريخ | حقل | تاريخ، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| العنوان |  | `title` | نص قصير | اختياري |  | يُحسب آلياً (_compute_title) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Show Filter | Show Filter | `show_filter` | نص قصير | اختياري |  | يُحسب آلياً (_compute_show_filter) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| التقرير |  | `report_type` | قائمة اختيارات ثابتة | إلزامي | المبيعات اليومية | الخيارات: كشف حساب تفصيلي، أعمار الديون، أرصدة الأصناف في المخازن، حركة صنف، المبيعات حسب الصنف، المبيعات اليومية، المبيعات حسب الكاشير ونقطة البيع، المقبوضات ح | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   |  |
| الحساب |  | `account_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «الحساب» (account.account) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| الحسابات |  | `account_kind` | قائمة اختيارات ثابتة | اختياري | العملاء | الخيارات: العملاء، الموردون | يُختار من القائمة المنسدلة |  يظهر بشرط |  |
| المخزن |  | `warehouse_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المخزن» (stock.warehouse) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| مجموعة الأصناف |  | `categ_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مجموعة الأصناف» (product.category) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| الصنف |  | `product_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «متغير الصنف» (product.product) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| نقطة البيع |  | `pos_config_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «تهيئة نقطة البيع» (pos.config) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| المورد |  | `partner_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| القسم |  | `department_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| من تاريخ |  | `date_from` | تاريخ | إلزامي | 2026-12-01 |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| إلى تاريخ |  | `date_to` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| القيود المرحّلة فقط |  | `posted_only` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| إخفاء الأصناف الصفرية |  | `hide_zero` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| عرض | إجراء برمجي `action_compute` | دائماً | لا | يملأ أسطر التقرير حسب الفلاتر. |  (`gs_reports/models/gs_report.py`) |
| طباعة | إجراء برمجي `action_print` | دائماً | لا | يطبع التقرير PDF بالأعمدة نفسها. |  (`gs_reports/models/gs_report.py`) |
| إغلاق |  `` | دائماً | لا | زر «إغلاق»: ينفذ الإجراء `None` على «GOLDEN ERP report». |  |

#### البحث والفلاتر

- **يُبحث في:** ID

<a id="s456"></a>

### 5.38 ملخص شؤون الموظفين — GOLDEN ERP report

- **المسار:** الموظفون / التقارير / ملخص شؤون الموظفين
- **Path:** Employees / Reporting / ملخص شؤون الموظفين
- **البيانات:** GOLDEN ERP report (`gs.report`، الجدول `gs_report`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «GOLDEN ERP report».
- **من يرى الشاشة في القائمة:** الموظفون / المسؤول: إدارة كافة الموظفين
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (عتإح)
- **شاشات مرتبطة:** الفوترة / التهيئة / المحاسبة / العملات؛ الفوترة / التهيئة / المحاسبة / دليل الحسابات؛ المخزون / التقارير / المخزون؛ المخزون / التهيئة / الأصناف / مجموعات الأصناف؛ المخزون / التهيئة / المخازن / المخازن؛ المشتريات / الطلبات / الموردون؛ الموظفون / الأقسام؛ نقطة البيع / نقاط البيع

![ملخص شؤون الموظفين: السجل](images/m456_1.jpg)

*الصورة: ملخص شؤون الموظفين — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | العنوان | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_title) ولا يُحفظ |
| 2 | التقرير | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: كشف حساب تفصيلي، أعمار الديون، أرصدة الأصناف في المخازن، حركة صنف، المبيعات حسب الصنف، المبيعات اليومية، المبيعات حسب الكاشير ونقطة البيع، المقبوضات حسب طريقة الدفع، المشتريات حسب الصنف، المشتريات حسب المورد، كشف الرواتب، ملخص شؤون الموظفين |
| 3 | القسم | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «القسم» (hr.department) |
| 4 | من تاريخ | حقل | تاريخ، إلزامي |
| 5 | إلى تاريخ | حقل | تاريخ، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| العنوان |  | `title` | نص قصير | اختياري |  | يُحسب آلياً (_compute_title) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Show Filter | Show Filter | `show_filter` | نص قصير | اختياري |  | يُحسب آلياً (_compute_show_filter) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| التقرير |  | `report_type` | قائمة اختيارات ثابتة | إلزامي | المبيعات اليومية | الخيارات: كشف حساب تفصيلي، أعمار الديون، أرصدة الأصناف في المخازن، حركة صنف، المبيعات حسب الصنف، المبيعات اليومية، المبيعات حسب الكاشير ونقطة البيع، المقبوضات ح | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   |  |
| الحساب |  | `account_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «الحساب» (account.account) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| الحسابات |  | `account_kind` | قائمة اختيارات ثابتة | اختياري | العملاء | الخيارات: العملاء، الموردون | يُختار من القائمة المنسدلة |  يظهر بشرط |  |
| المخزن |  | `warehouse_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المخزن» (stock.warehouse) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| مجموعة الأصناف |  | `categ_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مجموعة الأصناف» (product.category) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| الصنف |  | `product_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «متغير الصنف» (product.product) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| نقطة البيع |  | `pos_config_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «تهيئة نقطة البيع» (pos.config) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| المورد |  | `partner_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| القسم |  | `department_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| من تاريخ |  | `date_from` | تاريخ | إلزامي | 2026-12-01 |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| إلى تاريخ |  | `date_to` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| القيود المرحّلة فقط |  | `posted_only` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| إخفاء الأصناف الصفرية |  | `hide_zero` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| عرض | إجراء برمجي `action_compute` | دائماً | لا | يملأ أسطر التقرير حسب الفلاتر. |  (`gs_reports/models/gs_report.py`) |
| طباعة | إجراء برمجي `action_print` | دائماً | لا | يطبع التقرير PDF بالأعمدة نفسها. |  (`gs_reports/models/gs_report.py`) |
| إغلاق |  `` | دائماً | لا | زر «إغلاق»: ينفذ الإجراء `None` على «GOLDEN ERP report». |  |

#### البحث والفلاتر

- **يُبحث في:** ID

<a id="s290"></a>

### 5.39 مهارات الموظفين — Skills Inventory

- **المسار:** الموظفون / التقارير / مهارات الموظفين
- **Path:** Employees / Reporting / Skills Inventory
- **البيانات:** تقرير مهارات الموظفين (`hr.employee.skill.report`، الجدول `hr_employee_skill_report`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,pivot
- **الهدف (من نص المساعدة في الشاشة):** سيقدم لك هذا التقرير لمحة عامة عن المهارات لكل موظف.                 قم بإنشائها في التهيئة وإضافتها إلى الموظف.
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (ع)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط

![مهارات الموظفين: قائمة السجلات](images/m290_1.jpg)

*الصورة: مهارات الموظفين — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 4 | نوع المهارة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نوع المهارة» (hr.skill.type) |
| 5 | المهارة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المهارة» (hr.skill) |
| 6 | مستوى المهارة | عمود | نص قصير |
| 7 | مستوى التقدم | عمود | رقم عشري |

#### أعمدة القائمة

| العمود | Column | الاسم التقني | النوع | مصدر البيانات | الوظيفة |
|---|---|---|---|---|---|
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | من «الموظف» (hr.employee) |  |
| Skill Type | Skill Type | `skill_type_id` | اختيار سجل واحد من شاشة أخرى | من «نوع المهارة» (hr.skill.type) |  |
| Skill | Skill | `skill_id` | اختيار سجل واحد من شاشة أخرى | من «المهارة» (hr.skill) |  |
| Skill Level | Skill Level | `skill_level` | نص قصير |  |  |
| Level Progress | Level Progress | `level_progress` | رقم عشري |  |  |

#### البحث والفلاتر

- **يُبحث في:** Employee، Department، Skill، Skill Type
- **فلاتر جاهزة:** مؤرشف، الموظف، القسم، الوظائف، نوع المهارة، المهارة
- **تجميع حسب:** الموظف، القسم، الوظائف، نوع المهارة، المهارة


## الموظفون / التهيئة

<a id="s214"></a>

### 5.40 الإعدادات — Settings

- **المسار:** الموظفون / التهيئة / الإعدادات
- **Path:** Employees / Configuration / Settings
- **البيانات:** تهيئة الإعدادات (`res.config.settings`، الجدول `res_config_settings`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «تهيئة الإعدادات».
- **من يرى الشاشة في القائمة:** المنصب / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإ)
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإعدادات / الترجمات / اللغات؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / البريد الإلكتروني / رسائل البريد الإلكتروني الموجزة؛ الإعدادات / تقني / البريد الإلكتروني / نطاقات الألقاب؛ الإعدادات / تقني / المورد / جداول الدوام؛ الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / قوالب الرسائل النصية القصيرة؛ الإعدادات / تقني / هيكل قاعدة البيانات / المرفقات؛ الإعدادات / تقني / واجهة المستخدم / أدوات العرض

![الإعدادات: السجل](images/m214_1.jpg)

*الصورة: الإعدادات — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | حفظ | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Is Root Company | Is Root Company | `is_root_company` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_root_company) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Number of Active Users | Number of Active Users | `active_user_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_active_user_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Number of Languages | Number of Languages | `language_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_language_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | مطعم الريف اليمني | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Company Name | Company Name | `company_name` | نص قصير | اختياري |  | منقول آلياً من company_id.display_name | لا يُدخل (للعرض فقط) |   |  |
| Company Informations | Company Informations | `company_informations` | نص طويل | اختياري |  | يُحسب آلياً (_compute_company_informations) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Number of Companies | Number of Companies | `company_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_company_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Document Template | Document Template | `external_report_layout_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «أداة العرض» (ir.ui.view)؛ منقول آلياً من company_id.external_report_layout_id | لا يُدخل (للعرض فقط) |   |  |
| Email Button Text | Email Button Text | `email_primary_color` | نص قصير | اختياري |  | منقول آلياً من company_id.email_primary_color | لا يُدخل (للعرض فقط) |   |  |
| Email Button Color | Email Button Color | `email_secondary_color` | نص قصير | اختياري |  | منقول آلياً من company_id.email_secondary_color | لا يُدخل (للعرض فقط) |   |  |
| Weight unit of measure | Weight unit of measure | `product_weight_in_lbs` | قائمة اختيارات ثابتة | اختياري | كيلوجرام (كجم) | الخيارات: كيلوجرام (كجم)، رطل (lb) | يُختار من القائمة المنسدلة |   |  |
| Volume unit of measure | Volume unit of measure | `product_volume_volume_in_cubic_feet` | قائمة اختيارات ثابتة | اختياري | متر مكعب (m³) | الخيارات: متر مكعب (m³)، قدم مكعب (ft³) | يُختار من القائمة المنسدلة |   |  |
| Use Custom Email Servers | Use Custom Email Servers | `external_email_server_default` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Alias Domain | Alias Domain | `alias_domain_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نطاق البريد الإلكتروني» (mail.alias.domain)؛ منقول آلياً من company_id.alias_domain_id | لا يُدخل (للعرض فقط) |   | إذا قمت بإعداد نطاق البريد الإلكتروني catch-all المعاد توجيهه إلى خادم النظام، فأدخل اسم النطاق هنا. |
| Support Gmail Authentication | Support Gmail Authentication | `module_google_gmail` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Gmail Client Id | Gmail Client Id | `google_gmail_client_identifier` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Gmail Client Secret | Gmail Client Secret | `google_gmail_client_secret` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Support Outlook Authentication | Support Outlook Authentication | `module_microsoft_outlook` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Outlook Client Id | Outlook Client Id | `microsoft_outlook_client_identifier` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Outlook Client Secret | Outlook Client Secret | `microsoft_outlook_client_secret` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Digest Emails | Digest Emails | `digest_emails` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Digest Email | Digest Email | `digest_id` | اختيار سجل واحد من شاشة أخرى | اختياري | موجزك الدوري من النظام | من «الموجز» (digest.digest) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Restrict Template Rendering | Restrict Template Rendering | `restrict_template_rendering` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   | سيظل بوسع المستخدمين تكوين القوالب.  ولكن، وحدها أدوات تعديل قوالب البريد الإلكتروني ستكون قادرة على إنشاء قوالب جديدة ديناميكية أو تعديل القوالب الموجودة. |
| Use Klipy API | Use Klipy API | `use_tenor_api` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | If you want to use Klipy API to share GIFs in conversations. |
| Klipy API key | Klipy API key | `tenor_api_key` | نص قصير | إلزامي |  |  | يُكتب باليد |  يظهر بشرط | Add a Klipy GIF API key to enable GIFs support. https://docs.klipy.com/getting-started |
| Use Google Translate API | Use Google Translate API | `use_google_translate_api` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | If you want to use Google Translate API to enable message translation. |
| Message Translation API Key | Message Translation API Key | `google_translate_api_key` | نص قصير | إلزامي |  |  | يُكتب باليد |  يظهر بشرط | يتطلب مفتاح Google API صالح لتمكين ترجمة الرسائل.  https://cloud.google.com/translate/docs/setup |
| Use Call Server | Use Call Server | `use_call_server` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | If you want to use your own SFU or ICE servers for video calls. |
| Use SFU server | Use SFU server | `use_sfu_server` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | إذا كنت ترغب في إعداد خادم SFU لإجراء مكالمات جماعية كبيرة. |
| SFU Server URL | SFU Server URL | `sfu_server_url` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| SFU Server key | SFU Server key | `sfu_server_key` | نص قصير | اختياري |  |  | يُكتب باليد |   | مفتاح Base64 مشفر |
| Use Custom SFU Bundle | Use Custom SFU Bundle | `use_custom_sfu_client` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Use Twilio ICE servers | Use Twilio ICE servers | `use_twilio_rtc_servers` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | إذا أردت استخدام twilio كمزود خادم TURN/STUN |
| SID | Account SID | `twilio_account_sid` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Token | Account Auth Token | `twilio_account_token` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| SMS | SMS | `module_sms` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Partner Autocomplete | Partner Autocomplete | `module_partner_autocomplete` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Customer Account | Customer Account | `auth_signup_uninvited` | قائمة اختيارات ثابتة | إلزامي | تسجيل مجاني | الخيارات: بدعوة، تسجيل مجاني | يُختار من القائمة المنسدلة |   |  |
| Enable password reset from Login page | Enable password reset from Login page | `auth_signup_reset_password` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Customer API Keys | Customer API Keys | `portal_allow_api_keys` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Enforce two-factor authentication | Enforce two-factor authentication | `auth_totp_enforce` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Two-factor authentication enforcing policy | Two-factor authentication enforcing policy | `auth_totp_policy` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: الموظفين فقط، كافة المستخدمين | يُختار من القائمة المنسدلة |   |  |
| Allow users to import data from CSV/XLS/XLSX/ODS files | Allow users to import data from CSV/XLS/XLSX/ODS files | `module_base_import` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Show Effect | Show Effect | `show_effect` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Web App Name | Web App Name | `web_app_name` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Use external authentication providers (OAuth) | Use external authentication providers (OAuth) | `module_auth_oauth` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Barcode Database | Barcode Database | `module_product_barcodelookup` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| LDAP Authentication | LDAP Authentication | `module_auth_ldap` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Unsplash Image Library | Unsplash Image Library | `module_web_unsplash` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Access Key | Access Key | `unsplash_access_key` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Application ID | Application ID | `unsplash_app_id` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| GeoLocalize | GeoLocalize | `module_base_geolocalize` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| API | API | `geoloc_provider_id` | اختيار سجل واحد من شاشة أخرى | اختياري | Open Street Map | من «base.geo_provider» (base.geo_provider) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Technical Name | Technical Name | `geoloc_provider_techname` | نص قصير | اختياري |  | منقول آلياً من geoloc_provider_id.tech_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Google Map API Key | Google Map API Key | `geoloc_provider_googlemap_key` | نص قصير | اختياري |  |  | يُكتب باليد |   | قم بزيارة https://developers.google.com/maps/documentation/geocoding/get-api-key للمزيد من المعلومات. |
| reCAPTCHA | reCAPTCHA | `module_google_recaptcha` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Cloudflare Turnstile | Cloudflare Turnstile | `module_website_cf_turnstile` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Google Address Autocomplete | Google Address Autocomplete | `module_google_address_autocomplete` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Google Places API Key | Google Places API Key | `google_places_api_key` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Profiling enabled until | Profiling enabled until | `profiling_enabled_until` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |   |  |
| Allow the users to synchronize their calendar with Outlook Calendar | Allow the users to synchronize their calendar with Outlook Calendar | `module_microsoft_calendar` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Allow the users to synchronize their calendar  with Google Calendar | Allow the users to synchronize their calendar  with Google Calendar | `module_google_calendar` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Levels of Approvals * | Levels of Approvals * | `po_double_validation` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.po_double_validation؛ الخيارات: تأكيد أوامر الشراء في خطوة واحدة، احصل على مستويين من الموافقة لتأكيد أمر شراء | لا يُدخل (للعرض فقط) |  يظهر بشرط | قم بتوفير آلية التصديق المزدوج للمشتريات |
| Company Currency | Company Currency | `company_currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Purchase Order Modification * | Purchase Order Modification * | `po_lock` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.po_lock؛ الخيارات: السماح بتعديل أوامر الشراء، أوامر الشراء المؤكّدة غير قابلة للتحرير | لا يُدخل (للعرض فقط) |  يظهر بشرط | تعديل أمر الشراء المستخدم عندما ترغب في جعل أمر الشراء قابلاً للتحرير بعد تأكيده |
| Purchase Order Approval | Purchase Order Approval | `po_order_approval` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Minimum Amount | Minimum Amount | `po_double_validation_amount` | مبلغ مالي | اختياري |  | منقول آلياً من company_id.po_double_validation_amount | لا يُدخل (للعرض فقط) |   | المبلغ الأدنى الذي يتطلب التصديق المزدوج |
| Lock Confirmed Orders | Lock Confirmed Orders | `lock_confirmed_po` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Purchase Warnings | Purchase Warnings | `group_warning_purchase` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Purchase Agreements | Purchase Agreements | `module_purchase_requisition` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Receipt Reminder | Receipt Reminder | `group_send_reminder` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   | السماح بإرسال رسائل البريد الإلكتروني تلقائياً لتذكير مورّدك بتاريخ الإيصال |
| Purchase Alternative | Purchase Alternative | `module_purchase_alternative` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| المطابقة الثلاثية | 3-way matching: purchases, receptions and bills | `module_account_3way_match` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Variants | Variants | `group_product_variant` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Purchase Grid Entry | Purchase Grid Entry | `module_purchase_product_matrix` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Units of Measure & Packagings | Units of Measure & Packagings | `group_uom` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Is the Sale Module Installed | Is the Sale Module Installed | `is_installed_sale` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط |  |
| Dropshipping | Dropshipping | `module_stock_dropshipping` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Replenish on Order (MTO) | Replenish on Order (MTO) | `replenish_on_order` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_replenish_on_order) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Packages | Packages | `group_stock_tracking_lot` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Batch, Wave & Cluster Transfers | Batch, Wave & Cluster Transfers | `group_stock_picking_batch` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Warnings for Stock | Warnings for Stock | `group_warning_stock` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| سياسة الشحن | Picking Policy | `picking_policy` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من company_id.picking_policy؛ الخيارات: في أقرب وقت ممكن، مع الطلبات المتأخرة، عندما تكون كافة الأصناف جاهزة | لا يُدخل (للعرض فقط) |   |  |
| Quality | Quality | `module_quality_control` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Quality Worksheet | Quality Worksheet | `module_quality_control_worksheet` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Day of the month | Day of the month | `annual_inventory_day` | رقم صحيح | اختياري |  | منقول آلياً من company_id.annual_inventory_day | لا يُدخل (للعرض فقط) |   | اليوم من الشهر الذي يجب أن يحدث فيه المخزون السنوي. إذا كانت القيمة صفر أو سالبة، سيتم اختيار اليوم الأول من الشهر.          إذا كانت القيمة أكبر من آخر يوم في الشهر، سيتم اختيار آخر يوم من الشهر. |
| Annual Inventory Month | Annual Inventory Month | `annual_inventory_month` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.annual_inventory_month؛ الخيارات: يناير، فبراير، مارس، أبريل، مايو، يونيو، يوليو، أغسطس، سبتمبر، أكتوبر، نوفمبر، ديسمبر | لا يُدخل (للعرض فقط) |   | شهر المخزون السنوي للأصناف التي ليست في موقع مع تاريخ مخزون دوري. قم بتعيين بلا شهر إذا لم يمن هناك مخزون سنوي. |
| Barcode Scanner | Barcode Scanner | `module_stock_barcode` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Stock Barcode Database | Stock Barcode Database | `module_stock_barcode_barcodelookup` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Delivery Methods | Delivery Methods | `module_delivery` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Transport Management | Transport Management | `module_stock_fleet` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Email Confirmation picking | Email Confirmation picking | `stock_move_email_validation` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.stock_move_email_validation | لا يُدخل (للعرض فقط) |   |  |
| Stock Text Validation with stock move | Stock Text Validation with stock move | `stock_text_confirmation` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.stock_text_confirmation | لا يُدخل (للعرض فقط) |   |  |
| SMS Confirmation | SMS Confirmation | `module_stock_sms` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Stock Text Validation type | Stock Text Validation type | `stock_confirmation_type` | قائمة اختيارات ثابتة | إلزامي بشرط |  | منقول آلياً من company_id.stock_confirmation_type؛ الخيارات: الرسائل النصية القصيرة | لا يُدخل (للعرض فقط) |   |  |
| SMS Template | SMS Template | `stock_sms_confirmation_template_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «قوالب الرسائل النصية القصيرة» (sms.template)؛ منقول آلياً من company_id.stock_sms_confirmation_template_id | لا يُدخل (للعرض فقط) |   | رسالة نصية قصيرة يتم إرسالها إلى العميل بمجرد أن قد تم توصيل الطلب. |
| Signature | Signature | `group_stock_sign_delivery` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Lots & Serial Numbers | Lots & Serial Numbers | `group_stock_production_lot` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Print GS1 Barcodes for Lots & Serial Numbers | Print GS1 Barcodes for Lots & Serial Numbers | `group_stock_lot_print_gs1` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Separator | Separator | `barcode_separator` | نص قصير | اختياري | , |  | يُكتب باليد |   | الحرف (الأحرف) المستخدمة لفصل البيانات الموجودة داخل باركود مجمع (أي باركود يحتوي على ترميزات باركود متعددة) |
| Expiration Dates | Expiration Dates | `module_product_expiry` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | قم بتتبع التواريخ التالية في أرقام الدفعات والأرقام التسلسلية: يُفضل الاستخدام قبل، تاريخ الإزالة، تاريخ انتهاء الحياة، التنبيه. يتم تعيين التواريخ المماثلة لهذه تلقائياً عند إنشاء رقم الدفعة/الرقم التسلسلي بناءً على القيم المحددة في الصنف (بالأيام). |
| Display Lots & Serial Numbers on Delivery Slips | Display Lots & Serial Numbers on Delivery Slips | `group_lot_on_delivery_slip` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Consignment | Consignment | `group_stock_tracking_owner` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Landed Costs | Landed Costs | `module_stock_landed_costs` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | قم بتطبيق التكاليف المُضافة على عمليات الاستلام وقسمها بين الأصناف لتحديث سعر تكلفتها. |
| Display Lots & Serial Numbers on Invoices | Display Lots & Serial Numbers on Invoices | `group_lot_on_invoice` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Storage Locations | Storage Locations | `group_stock_multi_locations` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | حفظ الأصناف في أماكن محددة في مخزنك (كالصناديق، الأرفف) ولتتمكن من تتبع المخزون بناء عليه. |
| Multi-Step Routes | Multi-Step Routes | `group_stock_adv_location` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | قم بإضافة وتخصيص عمليات المسارات لمعالجة حركات الصنف في مخزنك (مخازنك): مثال: تفريغ > مراقبة الجودة > مخزون الأصناف القادمة، استلام > تغليف > الشحن للأصناف الصادرة.   بإمكانك أيضا تعيين استراتيجيات تخزين في مواقع المخازن حتى تتمكن من إرسال الأصناف الصادرة إلى  |
| Replenishment Horizon | Replenishment Horizon | `horizon_days` | رقم صحيح | اختياري |  | منقول آلياً من company_id.horizon_days | لا يُدخل (للعرض فقط) |   | اضبط الأفق الزمني لتفعيل قواعد إعادة الطلب مبكرًا للحصول على                                 وقت كافٍ لإعادة التزويد وتجنّب التأخير، أو فعّلها في الوقت المحدد تمامًا                                 ('0 يوم') لتجنّب تكدّس المخزون. |
| Days to Purchase | Days to Purchase | `days_to_purchase` | رقم صحيح | اختياري |  | منقول آلياً من company_id.days_to_purchase | لا يُدخل (للعرض فقط) |   | الأيام المطلوبة لتأكيد أمر شراء. قم بتحديد متى يجب تصديق أمر الشراء |
| MRP Work Orders | MRP Work Orders | `group_mrp_routings` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Subcontracting | Subcontracting | `module_mrp_subcontracting` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Unlock Manufacturing Orders | Unlock Manufacturing Orders | `group_unlocked_by_default` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| By-Products | By-Products | `group_mrp_byproducts` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Master Production Schedule | Master Production Schedule | `module_mrp_mps` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Country Code | Country Code | `country_code` | نص قصير | اختياري |  | منقول آلياً من company_id.account_fiscal_country_id.code | لا يُدخل (للعرض فقط) |  يظهر بشرط | كود الدولة حسب المعيار الدولي أيزو المكون من حرفين. يمكنك استخدام هذا الحقل لإجراء بحث سريع. |
| Company has a chart of accounts | Company has a chart of accounts | `has_chart_of_accounts` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_has_chart_of_accounts) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Has Accounting Entries | Has Accounting Entries | `has_accounting_entries` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_has_chart_of_accounts) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Chart Template | Chart Template | `chart_template` | قائمة اختيارات ثابتة | إلزامي بشرط | دليل الحسابات العامة (أساسية) | الخيارات: دليل الحسابات العامة (أساسية)، 🇦🇪 الإمارات العربية المتحدة، 🇦🇷 الأرجنتين - Argentine Generic Chart of Accounts for Registered Accountants، 🇦🇷 الأرجنتي | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   |  |
| PEPPOL Invoicing | PEPPOL Invoicing | `module_account_peppol` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Not Subject to VAT | Not Subject to VAT | `vat_disabled` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.vat_disabled | لا يُدخل (للعرض فقط) |   |  |
| Default Sale Tax | Default Sale Tax | `sale_tax_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الضريبة» (account.tax)؛ منقول آلياً من company_id.account_sale_tax_id | لا يُدخل (للعرض فقط) |   |  |
| Default Purchase Tax | Default Purchase Tax | `purchase_tax_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الضريبة» (account.tax)؛ منقول آلياً من company_id.account_purchase_tax_id | لا يُدخل (للعرض فقط) |   |  |
| Default Sales Price Include | Default Sales Price Include | `account_price_include` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من company_id.account_price_include؛ الخيارات: شامل الضريبة، غير شامل الضريبة | لا يُدخل (للعرض فقط) |   | خطأ في ما إذا كان سعر البيع المستخدم في الصنف والفواتير مع هذه الشركة يشمل ضرائبها. |
| Tax calculation rounding method | Tax calculation rounding method | `tax_calculation_rounding_method` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.tax_calculation_rounding_method؛ الخيارات: التقريب حسب الضريبة، التقريب لكل بند | لا يُدخل (للعرض فقط) |   |  |
| AvaTax | AvaTax | `module_account_avatax` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Verify VAT Numbers | Verify VAT Numbers | `vat_check_vies` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.vat_check_vies | لا يُدخل (للعرض فقط) |   |  |
| Cash Basis | Cash Basis | `tax_exigibility` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.tax_exigibility | لا يُدخل (للعرض فقط) |   |  |
| Tax Cash Basis Journal | Tax Cash Basis Journal | `tax_cash_basis_journal_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «دفتر اليومية» (account.journal)؛ منقول آلياً من company_id.tax_cash_basis_journal_id | لا يُدخل (للعرض فقط) |   |  |
| Base Tax Received Account | Base Tax Received Account | `account_cash_basis_base_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_cash_basis_base_account_id | لا يُدخل (للعرض فقط) |   | الحساب الذي سيُضبط حسب البنود المذكورة في قيد يومية حركة النقد ويُستخدم لتتبع الضريبة المفروضة على المبلغ الأساسي. |
| Fiscal Country Code | Fiscal Country Code | `account_fiscal_country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country)؛ منقول آلياً من company_id.account_fiscal_country_id | لا يُدخل (للعرض فقط) |   | الدولة التي تُستخدَم التقارير الضريبية منها لهذه الشركة |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) |   | العملة الرئيسية للشركة. |
| Multi-Currencies | Multi-Currencies | `group_multi_currency` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط | يتيح لك العمل في بيئة متعددة العملات |
| Automatic Currency Rates | Automatic Currency Rates | `module_currency_rate_live` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Snailmail | Snailmail | `module_snailmail_account` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Customer Addresses | Customer Addresses | `group_sale_delivery_address` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Total Rounding | Total Rounding | `group_cash_rounding` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Intrastat | Intrastat | `module_account_intrastat` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Default incoterm | Default incoterm | `incoterm_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الشروط التجارية» (account.incoterms)؛ منقول آلياً من company_id.incoterm_id | لا يُدخل (للعرض فقط) |   | الشروط التجارية الدولية هي مجموعة من الشروط والأحكام مسبقة الإعداد، وتستخدم عادة في المعاملات الدولية. |
| Sale Receipt | Sale Receipt | `show_sale_receipts` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Default Terms & Conditions | Default Terms & Conditions | `use_invoice_terms` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Terms & Conditions format | Terms & Conditions format | `terms_type` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.terms_type؛ الخيارات: إضافة ملاحظة، أضف رابطاً لصفحة ويب | لا يُدخل (للعرض فقط) |   |  |
| Terms & Conditions | Terms & Conditions | `invoice_terms` | نص منسق | اختياري |  | منقول آلياً من company_id.invoice_terms | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Display preview button | Display preview button | `preview_ready` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_terms_preview) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Sales Credit Limit | Sales Credit Limit | `account_use_credit_limit` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.account_use_credit_limit | لا يُدخل (للعرض فقط) |   | تمكين الحد الائتماني للشركاء. |
| Default Credit Limit | Default Credit Limit | `account_default_credit_limit` | رقم عشري | اختياري |  | منقول آلياً من company_id.account_credit_limit | لا يُدخل (للعرض فقط) |   | هذا هو الحد الائتماني الافتراضي الذي سيتم استخدامه للشركاء الذين لا يملكون حداً محدداً. |
| Total amount of invoice in words | Total amount of invoice in words | `display_invoice_amount_total_words` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.display_invoice_amount_total_words | لا يُدخل (للعرض فقط) |   |  |
| Taxes in company currency | Taxes in company currency | `display_invoice_tax_company_currency` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.display_invoice_tax_company_currency | لا يُدخل (للعرض فقط) |   |  |
| سداد الفاتورة إلكترونياً | Pay Invoices Online | `pay_invoices_online` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| أضف رابط رمز QR إلى ملف PDF | Display Link QR-code | `link_qr_code` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.link_qr_code | لا يُدخل (للعرض فقط) |   |  |
| Use batch payments | Use batch payments | `module_account_batch_payment` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | يتيح لك ذلك تجميع الدفعات في دفعة واحدة لتسهيل عملية التسوية. - سوف يقوم بتثبيت التطبيق account_batch_payment. |
| Use SEPA Direct Debit | Use SEPA Direct Debit | `module_account_sepa_direct_debit` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Display SEPA QR-code | Display SEPA QR-code | `qr_code` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.qr_code | لا يُدخل (للعرض فقط) |   |  |
| Auto-validate bills | Auto-validate bills | `autopost_bills` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.autopost_bills | لا يُدخل (للعرض فقط) |   |  |
| Allow check printing and deposits | Allow check printing and deposits | `module_account_check_printing` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| SEPA Credit Transfer / ISO20022 | SEPA Credit Transfer / ISO20022 | `module_account_iso20022` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Document Digitization | Document Digitization | `module_account_extract` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Currency Exchange Journal | Currency Exchange Journal | `currency_exchange_journal_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «دفتر اليومية» (account.journal)؛ منقول آلياً من company_id.currency_exchange_journal_id | لا يُدخل (للعرض فقط) |   | دفتر اليومية المحاسبي حيث تُسجل فروق أسعار الصرف التلقائية |
| Gain Exchange Rate Account | Gain Exchange Rate Account | `income_currency_exchange_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.income_currency_exchange_account_id | لا يُدخل (للعرض فقط) |   |  |
| Loss Exchange Rate Account | Loss Exchange Rate Account | `expense_currency_exchange_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.expense_currency_exchange_account_id | لا يُدخل (للعرض فقط) |   |  |
| Bank Suspense | Bank Suspense | `account_journal_suspense_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_journal_suspense_account_id | لا يُدخل (للعرض فقط) |   | يتم ترحيل الحركات المصرفية تلقائياً بمجرد الاستيراد أو المزامنة. الطرف المقابل لهذه الحركات هو حساب المتعلقات المصرفية. تستبدل عملية المطابقة حساب المتعلقات بالحساب النهائي. |
| Internal Transfer | Internal Transfer | `transfer_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.transfer_account_id | لا يُدخل (للعرض فقط) |   | يُستخدم الحساب الوسيط عند الانتقال من حساب سيولة إلى آخر. |
| Customer Invoices Discounts Account | Customer Invoices Discounts Account | `account_discount_expense_allocation_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_discount_expense_allocation_id | لا يُدخل (للعرض فقط) |   |  |
| Vendor Bills Discounts Account | Vendor Bills Discounts Account | `account_discount_income_allocation_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_discount_income_allocation_id | لا يُدخل (للعرض فقط) |   |  |
| Early Discount Gain | Early Discount Gain | `account_journal_early_pay_discount_gain_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_journal_early_pay_discount_gain_account_id | لا يُدخل (للعرض فقط) |   | حساب لفرق المبلغ بعد منح تخفيض الدخل |
| Early Discount Loss | Early Discount Loss | `account_journal_early_pay_discount_loss_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.account_journal_early_pay_discount_loss_account_id | لا يُدخل (للعرض فقط) |   | حساب لفرق المبلغ بعد منح تخفيض المصروفات |
| Income Account | Income Account | `income_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.income_account_id | لا يُدخل (للعرض فقط) |   | سوف يتم استخدام هذا الحساب عند اعتماد فاتورة عميل. |
| Expense Account | Expense Account | `expense_account_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الحساب» (account.account)؛ منقول آلياً من company_id.expense_account_id | لا يُدخل (للعرض فقط) |   | يتم احتساب المصروفات عند اعتماد فاتورة مورّد، إلا عند استخدام نظام المحاسبة الأنجلو-ساكسونية مع التقييم الدائم للمخزون، في هذه الحالة، تُحتسب المصروفات (حساب تكلفة السلع المباعة) عند اعتماد فاتورة العميل. |
| Import .qif files | Import .qif files | `module_account_bank_statement_import_qif` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Analytic Accounting | Analytic Accounting | `group_analytic_accounting` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Budget Management | Budget Management | `module_account_budget` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Allow Product Margin | Allow Product Margin | `module_product_margin` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Restricted Audit Trail | Restricted Audit Trail | `restrictive_audit_trail` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.restrictive_audit_trail | لا يُدخل (للعرض فقط) |   | قم بتمكين هذا الخيار لمنع حذف السجلات المتعلقة بحركة القيد |
| PEPPOL eligible | PEPPOL eligible | `is_account_peppol_eligible` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_account_peppol_eligible) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Storno accounting | Storno accounting | `account_storno` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.account_storno | لا يُدخل (للعرض فقط) |   |  |
| Quick encoding | Quick encoding | `quick_edit_mode_enabled` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.quick_edit_mode_enabled | لا يُدخل (للعرض فقط) |   |  |
| Quick Edit Mode | Quick Edit Mode | `quick_edit_mode` | قائمة اختيارات ثابتة | إلزامي بشرط |  | منقول آلياً من company_id.quick_edit_mode؛ الخيارات: فواتير العملاء، فواتير المشتريات، فواتير العملاء والموردين | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Document's sequence editable | Document's sequence editable | `document_sequence_editable` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.document_sequence_editable | لا يُدخل (للعرض فقط) |   |  |
| Review data | Review data | `set_to_review_documents` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.set_to_review_documents | لا يُدخل (للعرض فقط) |   |  |
| Company Working Hours | Company Working Hours | `resource_calendar_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «فترة عمل المَورِد» (resource.calendar)؛ منقول آلياً من company_id.resource_calendar_id | لا يُدخل (للعرض فقط) |   |  |
| Company Timezone | Company Timezone | `company_tz` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من company_id.tz؛ الخيارات: Africa/Abidjan، Africa/Accra، Africa/Addis_Ababa، Africa/Algiers، Africa/Asmara، Africa/Bamako، Africa/Bangui، Africa/Ba | لا يُدخل (للعرض فقط) |   |  |
| Based on attendances | Based on attendances | `hr_presence_control_attendance` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.hr_presence_control_attendance | لا يُدخل (للعرض فقط) |   |  |
| Based on user status in system | Based on user status in system | `hr_presence_control_login` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.hr_presence_control_login | لا يُدخل (للعرض فقط) |   |  |
| Advanced Presence Control | Advanced Presence Control | `module_hr_presence` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Based on number of emails sent | Based on number of emails sent | `hr_presence_control_email` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.hr_presence_control_email | لا يُدخل (للعرض فقط) |   |  |
| Based on IP Address | Based on IP Address | `hr_presence_control_ip` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.hr_presence_control_ip | لا يُدخل (للعرض فقط) |   |  |
| # emails to send | # emails to send | `hr_presence_control_email_amount` | رقم صحيح | اختياري |  | منقول آلياً من company_id.hr_presence_control_email_amount | لا يُدخل (للعرض فقط) |   |  |
| Valid IP addresses | Valid IP addresses | `hr_presence_control_ip_list` | نص قصير | اختياري |  | منقول آلياً من company_id.hr_presence_control_ip_list | لا يُدخل (للعرض فقط) |   |  |
| Skills Management | Skills Management | `module_hr_skills` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Contract Expiry Notice Period | Contract Expiry Notice Period | `contract_expiration_notice_period` | رقم صحيح | اختياري |  | منقول آلياً من company_id.contract_expiration_notice_period | لا يُدخل (للعرض فقط) |   |  |
| Work Permit Expiry Notice Period | Work Permit Expiry Notice Period | `work_permit_expiration_notice_period` | رقم صحيح | اختياري |  | منقول آلياً من company_id.work_permit_expiration_notice_period | لا يُدخل (للعرض فقط) |   |  |
| Attendance Validation | Attendance Validation | `attendance_validation` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.attendance_validation؛ الخيارات: أيام العمل تُعتمد تلقائياً، أيام العمل تحتاج اعتماداً يدوياً، أيام العمل تحتاج اعتماداً إذا خرجت عن ه | لا يُدخل (للعرض فقط) |   |  |
| Validation Tolerance (Hours) | Validation Tolerance (Hours) | `attendance_validation_tolerance` | رقم عشري | اختياري |  | منقول آلياً من company_id.attendance_validation_tolerance | لا يُدخل (للعرض فقط) |   |  |
| Automatic Check Out | Automatic Check Out | `auto_check_out` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.auto_check_out | لا يُدخل (للعرض فقط) |   |  |
| Auto Check Out Mode | Auto Check Out Mode | `auto_check_out_mode` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.auto_check_out_mode؛ الخيارات: هامش السماح، وقت محدد | لا يُدخل (للعرض فقط) |   |  |
| Auto Check Out Tolerance | Auto Check Out Tolerance | `auto_check_out_tolerance` | رقم عشري | اختياري |  | منقول آلياً من company_id.auto_check_out_tolerance | لا يُدخل (للعرض فقط) |   |  |
| Auto Check Out Specific Time | Auto Check Out Specific Time | `auto_check_out_specific_time` | رقم عشري | اختياري |  | منقول آلياً من company_id.auto_check_out_specific_time | لا يُدخل (للعرض فقط) |   |  |
| Single Check-In Attendance System | Single Check-In Attendance System | `single_check_in` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.single_check_in | لا يُدخل (للعرض فقط) |   |  |
| Absence Management | Absence Management | `absence_management` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.absence_management | لا يُدخل (للعرض فقط) |   |  |
| Attendance From Systray | Attendance From Systray | `attendance_from_systray` | نعم / لا (مربع اختيار) | إلزامي |  | منقول آلياً من company_id.attendance_from_systray | لا يُدخل (للعرض فقط) |   |  |
| Device & Location Tracking | Device & Location Tracking | `attendance_device_tracking` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.attendance_device_tracking | لا يُدخل (للعرض فقط) |   |  |
| Take Pictures on Check-In | Take Pictures on Check-In | `attendance_capture_check_in` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.attendance_capture_check_in | لا يُدخل (للعرض فقط) |   |  |
| Break Management on Checkout | Break Management on Checkout | `attendance_break_management` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.attendance_break_management | لا يُدخل (للعرض فقط) |   | عند التفعيل يستطيع الموظفون تسجيل إجمالي مدة استراحتهم بعد الانصراف. |
| Attendance Time Type | Attendance Time Type | `attendance_work_entry_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع الوقت» (hr.work.entry.type)؛ منقول آلياً من company_id.attendance_work_entry_type_id | لا يُدخل (للعرض فقط) |   | Work entry type assigned to attendances and read by the time rule engine. |
| Attendance Mode | Attendance Mode | `attendance_kiosk_mode` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.attendance_kiosk_mode؛ الخيارات: الباركود / RFID، الباركود / رقاقات RFID والتحديد التلقائي، اختيار يدوي | لا يُدخل (للعرض فقط) |   |  |
| Attendance Kiosk Delay | Attendance Kiosk Delay | `attendance_kiosk_delay` | رقم صحيح | إلزامي |  | منقول آلياً من company_id.attendance_kiosk_delay | لا يُدخل (للعرض فقط) |   |  |
| Barcode Source | Barcode Source | `attendance_barcode_source` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من company_id.attendance_barcode_source؛ الخيارات: الماسح الضوئي، الكاميرا الأمامية، الكاميرا الخلفية | لا يُدخل (للعرض فقط) |   |  |
| Attendance Kiosk Url | Attendance Kiosk Url | `attendance_kiosk_url` | نص قصير | اختياري |  | منقول آلياً من company_id.attendance_kiosk_url | لا يُدخل (للعرض فقط) |   |  |
| Employee PIN Identification | Employee PIN Identification | `attendance_kiosk_use_pin` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.attendance_kiosk_use_pin | لا يُدخل (للعرض فقط) |   |  |
| Is Kiosk Mode | Is Kiosk Mode | `use_kiosk_mode` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط |  |
| Pos Selectable Categ | Pos Selectable Categ | `pos_selectable_categ_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعة الأصناف» (pos.category)؛ يُحسب آلياً (_compute_pos_selectable_categ_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Has Active Session | Has Active Session | `pos_has_active_session` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.has_active_session | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Pos Allowed Pricelist | Pos Allowed Pricelist | `pos_allowed_pricelist_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «قائمة الأسعار» (product.pricelist)؛ يُحسب آلياً (_compute_pos_allowed_pricelist_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Advanced Cash Control | Advanced Cash Control | `pos_cash_control` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.cash_control | لا يُدخل (للعرض فقط) |  يظهر بشرط | تحقق من المبلغ الموجود في الصندوق عند الفتح و الإغلاق. |
| Company has chart of accounts | Company has chart of accounts | `pos_company_has_template` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.company_has_template | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Point of Sale | Point of Sale | `pos_config_id` | اختيار سجل واحد من شاشة أخرى | اختياري | كاشير المطعم | من «تهيئة نقطة البيع» (pos.config) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Is a Bar/Restaurant | Is a Bar/Restaurant | `pos_module_pos_restaurant` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_restaurant | لا يُدخل (للعرض فقط) |   |  |
| Use Presets | Use Presets | `pos_use_presets` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_presets | لا يُدخل (للعرض فقط) |   |  |
| Available Presets | Available Presets | `pos_available_preset_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «تمكن من تحميل مجموعة من خيارات التهيئة بسهولة» (pos.preset)؛ منقول آلياً من pos_config_id.available_preset_ids | لا يُدخل (للعرض فقط) |   |  |
| Default Preset | Default Preset | `pos_default_preset_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «تمكن من تحميل مجموعة من خيارات التهيئة بسهولة» (pos.preset)؛ منقول آلياً من pos_config_id.default_preset_id | لا يُدخل (للعرض فقط) |   |  |
| Restaurant Floors | Restaurant Floors | `pos_floor_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «صالة المطعم» (restaurant.floor)؛ منقول آلياً من pos_config_id.floor_ids | لا يُدخل (للعرض فقط) |   | صالات المطعم المتاحة في نقطة البيع هذه. |
| Self Ordering Mode | Self Ordering Mode | `pos_self_ordering_mode` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من pos_config_id.self_ordering_mode؛ الخيارات: تعطيل، قائمة QR، قائمة QR + الطلب، كشك | لا يُدخل (للعرض فقط) |  يظهر بشرط | اختر وضع الطلب الذاتي |
| Self Ordering Service Mode | Self Ordering Service Mode | `pos_self_ordering_service_mode` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من pos_config_id.self_ordering_service_mode؛ الخيارات: منطقة الاستلام، طاولة، Dynamic QR | لا يُدخل (للعرض فقط) |   | اختر وضع الكشك |
| Default User | Default User | `pos_self_ordering_default_user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users)؛ منقول آلياً من pos_config_id.self_ordering_default_user_id | لا يُدخل (للعرض فقط) |   | سيتم استخدام صلاحيات وصول هذا المستخدم عند زيارة الموقع الإلكتروني للطلب الذاتي، عندما لا تكون هناك جلسة مفتوحة. |
| Pay After: | Pay After: | `pos_self_ordering_pay_after` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من pos_config_id.self_ordering_pay_after؛ الخيارات: وجبة، كل طلب (يتطلب إصدار أودو للمؤسسات) | لا يُدخل (للعرض فقط) |   | اختر متى يقوم العميل بالدفع |
| Self Online Payment | Self Online Payment | `pos_self_order_online_payment_method_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «طريقة دفع نقطة البيع» (pos.payment.method)؛ منقول آلياً من pos_config_id.self_order_online_payment_method_id | لا يُدخل (للعرض فقط) |   | طريقة الدفع عبر الإنترنت ليتم استخدامها عندما يقوم العميل بالدفع ذاتياً عبر الإنترنت. |
| Add Media | Add Media | `pos_self_ordering_image_home_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مرفق» (ir.attachment)؛ منقول آلياً من pos_config_id.self_ordering_image_home_ids | لا يُدخل (للعرض فقط) |   | Media items to display on the self order screen |
| Default Language | Default Language | `pos_self_ordering_default_language_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «اللغة» (res.lang)؛ منقول آلياً من pos_config_id.self_ordering_default_language_id | لا يُدخل (للعرض فقط) |   | اللغة الافتراضية لوضع الكشك |
| Available Languages | Available Languages | `pos_self_ordering_available_language_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «اللغة» (res.lang)؛ منقول آلياً من pos_config_id.self_ordering_available_language_ids | لا يُدخل (للعرض فقط) |   | اللغات المتاحة في وضع الكشك |
| Set background image | Set background image | `pos_self_ordering_image_background_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مرفق» (ir.attachment)؛ منقول آلياً من pos_config_id.self_ordering_image_background_ids | لا يُدخل (للعرض فقط) |   | الصورة التي سيتم عرضها في الخلفية |
| Color | Color | `pos_self_ordering_primary_color` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.self_ordering_primary_color | لا يُدخل (للعرض فقط) |   |  |
| Payment Methods | Payment Methods | `pos_payment_method_ids` | اختيار عدة سجلات (وسوم) | إلزامي بشرط |  | من «طريقة دفع نقطة البيع» (pos.payment.method)؛ منقول آلياً من pos_config_id.payment_method_ids | لا يُدخل (للعرض فقط) |   |  |
| Automatically validates orders paid with an electronic payment (terminals, qr codes, ...). | Automatically validates orders paid with an electronic payment (terminals, qr codes, ...). | `pos_auto_validate_electronic_payment` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.auto_validate_electronic_payment | لا يُدخل (للعرض فقط) |   | اعتماد الطلبات المدفوعة إلكترونيًا تلقائيًا (عبر أجهزة الدفع، أو رموز QR، وغيرها). |
| Total Rounding (PoS) | Total Rounding (PoS) | `pos_cash_rounding` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.cash_rounding | لا يُدخل (للعرض فقط) |   |  |
| Rounding Method | Rounding Method | `pos_rounding_method` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «تقريب القيم المالية في الحساب» (account.cash.rounding)؛ منقول آلياً من pos_config_id.rounding_method | لا يُدخل (للعرض فقط) |   |  |
| Only apply rounding on cash | Only apply rounding on cash | `pos_only_round_cash_method` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.only_round_cash_method | لا يُدخل (للعرض فقط) |   |  |
| الدفع بنقرة واحدة | Fast Payment Validation | `pos_use_fast_payment` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_fast_payment | لا يُدخل (للعرض فقط) |   | قم بتمكين طرق الدفع السريعة للتحقق من صحة الطلبات على شاشة الصنف. |
| طرق الدفع | Fast Payment Methods | `pos_fast_payment_method_ids` | اختيار عدة سجلات (وسوم) | إلزامي بشرط |  | من «طريقة دفع نقطة البيع» (pos.payment.method)؛ منقول آلياً من pos_config_id.fast_payment_method_ids | لا يُدخل (للعرض فقط) |   | ستكون طرق الدفع هذه متاحة للدفع السريع |
| Set Maximum Difference | Set Maximum Difference | `pos_set_maximum_difference` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.set_maximum_difference | لا يُدخل (للعرض فقط) |   | قم بتحديد الفرق الأقصى المسموح به بين المبلغ المتوقع والمبلغ الفعلي عند إغلاق وردية الصندوق. |
| Amount Authorized Difference | Amount Authorized Difference | `pos_amount_authorized_diff` | رقم عشري | اختياري |  | منقول آلياً من pos_config_id.amount_authorized_diff | لا يُدخل (للعرض فقط) |   | يعبر هذا الحقل عن الفارق الأقصى المسموح به بين الرصيد الختامي والقيمة النظرية عند إغلاق وردية الصندوق، لمستخدمي نقطة البيع من غير المدراء. إذا وصل المستخدم إلى هذا الحد الأقصى، ستظهر له رسالة خطأ عند إغلاق وردية الصندوق لإخباره بأنه عليه التواصل مع مديره. |
| Mixed Currencies per Order | Mixed Currencies per Order | `pos_gs_mixed_currency` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.gs_mixed_currency | لا يُدخل (للعرض فقط) |   | Allow one order to be paid with several currencies, for example part in SAR and the rest in YER. |
| Change in Base Currency | Change in Base Currency | `pos_gs_change_in_base_currency` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.gs_change_in_base_currency | لا يُدخل (للعرض فقط) |   | Always give the change in the company currency, whatever currency the customer paid with. |
| Product tips | Product tips | `pos_iface_tipproduct` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.iface_tipproduct | لا يُدخل (للعرض فقط) |   |  |
| Tip Product | Tip Product | `pos_tip_product_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «متغير الصنف» (product.product)؛ منقول آلياً من pos_config_id.tip_product_id | لا يُدخل (للعرض فقط) |   | يستخدم هذا الصنف كمرجع في فواتير العميل. |
| Set Tip After Payment | Set Tip After Payment | `pos_set_tip_after_payment` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.set_tip_after_payment | لا يُدخل (للعرض فقط) |   | تعديل المبلغ المعتمد عبر أجهزة الدفع لإضافة إكرامية بعد مغادرة العملاء أو في نهاية اليوم. |
| Tip Percentage 1 | Tip Percentage 1 | `pos_tip_percentage_1` | رقم صحيح | اختياري |  | منقول آلياً من pos_config_id.tip_percentage_1 | لا يُدخل (للعرض فقط) |   |  |
| Tip Percentage 2 | Tip Percentage 2 | `pos_tip_percentage_2` | رقم صحيح | اختياري |  | منقول آلياً من pos_config_id.tip_percentage_2 | لا يُدخل (للعرض فقط) |   |  |
| Tip Percentage 3 | Tip Percentage 3 | `pos_tip_percentage_3` | رقم صحيح | اختياري |  | منقول آلياً من pos_config_id.tip_percentage_3 | لا يُدخل (للعرض فقط) |   |  |
| Module Pos Hr | Module Pos Hr | `pos_module_pos_hr` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_hr | لا يُدخل (للعرض فقط) |   | إظهار شاشة تسجيل دخول الموظفين |
| Employees with manager level access | Employees with manager level access | `pos_manager_employee_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «الموظف» (hr.employee)؛ منقول آلياً من pos_config_id.manager_employee_ids | لا يُدخل (للعرض فقط) |   | صلاحيات كاملة، منها التقارير وإدارة النقد وإغلاق وردية الصندوق. |
| Employees with cashier level access | Employees with cashier level access | `pos_cashier_employee_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «الموظف» (hr.employee)؛ منقول آلياً من pos_config_id.cashier_employee_ids | لا يُدخل (للعرض فقط) |   | صلاحيات الكاشير كاملة: البيع والخصومات والمرتجعات وإتمام الدفع. |
| Employees with restrictive level access | Employees with restrictive level access | `pos_restrictive_employee_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «الموظف» (hr.employee)؛ منقول آلياً من pos_config_id.restrictive_employee_ids | لا يُدخل (للعرض فقط) |   | يبيع ويُتم الدفع، لكن لا يطبّق خصومات ولا مرتجعات ولا يلغي طلبات. |
| Employees with supervised level access | Employees with supervised level access | `pos_supervised_employee_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «الموظف» (hr.employee)؛ منقول آلياً من pos_config_id.supervised_employee_ids | لا يُدخل (للعرض فقط) |   | يبيع، لكن يلزم اعتماد مستوى أعلى قبل إتمام الدفع. |
| Large Scrollbars | Large Scrollbars | `pos_iface_big_scrollbars` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.iface_big_scrollbars | لا يُدخل (للعرض فقط) |   | لشاشات اللمس غير الدقيقة. |
| Trusted Point of Sale Configurations | Trusted Point of Sale Configurations | `pos_trusted_config_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «تهيئة نقطة البيع» (pos.config)؛ منقول آلياً من pos_config_id.trusted_config_ids | لا يُدخل (للعرض فقط) |   |  |
| Show Product Images | Show Product Images | `pos_show_product_images` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.show_product_images | لا يُدخل (للعرض فقط) |   | إظهار صور الأصناف في واجهة نقطة البيع. |
| Show Category Images | Show Category Images | `pos_show_category_images` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.show_category_images | لا يُدخل (للعرض فقط) |   | إظهار صور الفئات في واجهة نقطة البيع. |
| الحجز | Online Booking | `pos_module_pos_appointment` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_appointment | لا يُدخل (للعرض فقط) |   |  |
| Group products by categories | Group products by categories | `pos_iface_group_by_categ` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.iface_group_by_categ | لا يُدخل (للعرض فقط) |   | عرض الأصناف مجمعة حسب الفئات. |
| Default Screen | Default Screen | `pos_default_screen` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من pos_config_id.default_screen؛ الخيارات: الطاولات، الكاشير | لا يُدخل (للعرض فقط) |   |  |
| Restrict Categories | Restrict Categories | `pos_limit_categories` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.limit_categories | لا يُدخل (للعرض فقط) |   |  |
| Available PoS Product Categories | Available PoS Product Categories | `pos_iface_available_categ_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعة الأصناف» (pos.category)؛ يُحسب آلياً (_compute_pos_iface_available_categ_ids) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Margins & Costs | Margins & Costs | `pos_is_margins_costs_accessible_to_every_user` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.is_margins_costs_accessible_to_every_user | لا يُدخل (للعرض فقط) |   | عندما لا يكون مفعلاً، وحده مدير نقطة البيع بوسعه عرض هامش وتكاليف الصنف ضمن معلومات الصنف. |
| Nomenclature | Nomenclature | `barcode_nomenclature_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نظام ترقيم الباركود» (barcode.nomenclature)؛ منقول آلياً من company_id.nomenclature_id | لا يُدخل (للعرض فقط) |   |  |
| Fallback Nomenclature | Fallback Nomenclature | `pos_fallback_nomenclature_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نظام ترقيم الباركود» (barcode.nomenclature)؛ منقول آلياً من pos_config_id.fallback_nomenclature_id | لا يُدخل (للعرض فقط) |   |  |
| Closing Mode | Closing Mode | `pos_session_closing_mode` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من pos_config_id.session_closing_mode؛ الخيارات: يوميًا، عند إغلاق الجلسة | لا يُدخل (للعرض فقط) |   |  |
| Daily Closing Hour | Daily Closing Hour | `pos_session_closing_daily_hour` | رقم عشري | اختياري |  | منقول آلياً من pos_config_id.session_closing_daily_hour | لا يُدخل (للعرض فقط) |  يظهر بشرط | الساعة التي تُغلق فيها وردية الصندوق تلقائيًا عندما يكون وضع الإغلاق مضبوطًا على "يوميًا". |
| Default Customer | Default Customer | `pos_default_partner_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner)؛ منقول آلياً من pos_config_id.default_partner_id | لا يُدخل (للعرض فقط) |   | العميل الافتراضي المُستخدم عند إغلاق وردية الصندوق |
| Tax Regime Selection value | Tax Regime Selection value | `pos_tax_regime_selection` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.tax_regime_selection | لا يُدخل (للعرض فقط) |   |  |
| Default Fiscal Position | Default Fiscal Position | `pos_default_fiscal_position_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «التصنيف الضريبي» (account.fiscal.position)؛ يُحسب آلياً (_compute_pos_fiscal_positions) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Fiscal Positions | Fiscal Positions | `pos_fiscal_position_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «التصنيف الضريبي» (account.fiscal.position)؛ يُحسب آلياً (_compute_pos_fiscal_positions) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Point of Sale Journal | Point of Sale Journal | `pos_journal_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «دفتر اليومية» (account.journal)؛ منقول آلياً من pos_config_id.journal_id | لا يُدخل (للعرض فقط) |   | دفتر اليومية المستخدم لفواتير العملاء وإشعارات المرتجعات الدائنة. |
| Closing Journal | Closing Journal | `pos_closing_journal_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «دفتر اليومية» (account.journal)؛ منقول آلياً من pos_config_id.closing_journal_id | لا يُدخل (للعرض فقط) |   | دفتر اليومية المخصص لقيود إغلاق ورديات الصندوق والقيود العكسية |
| Closing Entry by product | Closing Entry by product | `pos_use_closing_entry_by_product` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_closing_entry_by_product | لا يُدخل (للعرض فقط) |   | قم بعرض تفاصيل بنود البيع حسب الصنف في قيد الإقفال الذي يتم إنشاؤه تلقائياً. |
| AvaTax PoS Integration | AvaTax PoS Integration | `pos_module_pos_avatax` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_avatax | لا يُدخل (للعرض فقط) |   | استخدام التعيين التلقائي للضرائب مع Avatax في نقاط البيع |
| Download Invoice | Download Invoice | `pos_use_download_invoice` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_download_invoice | لا يُدخل (للعرض فقط) |   | تنزيل ملف PDF للفاتورة تلقائيًا فور إصدار فاتورة للطلب. |
| Use a pricelist. | Use a pricelist. | `pos_use_pricelist` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_pricelist | لا يُدخل (للعرض فقط) |   |  |
| Available Pricelists | Available Pricelists | `pos_available_pricelist_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «قائمة الأسعار» (product.pricelist)؛ يُحسب آلياً (_compute_pos_pricelist_id) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Default Pricelist | Default Pricelist | `pos_pricelist_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «قائمة الأسعار» (product.pricelist)؛ يُحسب آلياً (_compute_pos_pricelist_id) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Restrict Price Modifications to Managers | Restrict Price Modifications to Managers | `pos_restrict_price_control` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.restrict_price_control | لا يُدخل (للعرض فقط) |   | لا يسمح بتعديل أسعار الصنف على الطلبات سوى للمستخدمين ذوي صلاحيات وصول المدراء. |
| Tax Display | Tax Display | `pos_iface_tax_included` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من pos_config_id.iface_tax_included؛ الخيارات: السعر غير شامل الضريبة، السعر شامل الضريبة | لا يُدخل (للعرض فقط) |   |  |
| Line Discounts | Line Discounts | `pos_manual_discount` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.manual_discount | لا يُدخل (للعرض فقط) |   |  |
| Global Discounts | Global Discounts | `pos_module_pos_discount` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_discount | لا يُدخل (للعرض فقط) |   |  |
| Pricer electronic price tags | Pricer electronic price tags | `module_pos_pricer` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | قم بعرض أسعار أصنافك من خلال بطاقات الأسعار الإلكترونية |
| Promotions, Coupons, Gift Card & Loyalty Program | Promotions, Coupons, Gift Card & Loyalty Program | `module_loyalty` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Base Unit Price | Base Unit Price | `group_show_uom_price` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Custom Header & Footer | Custom Header & Footer | `pos_use_header_or_footer` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_header_or_footer | لا يُدخل (للعرض فقط) |   |  |
| Receipt Header | Receipt Header | `pos_receipt_header` | نص طويل | اختياري |  | يُحسب آلياً (_compute_pos_receipt_header_footer) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Receipt Footer | Receipt Footer | `pos_receipt_footer` | نص طويل | اختياري |  | يُحسب آلياً (_compute_pos_receipt_header_footer) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Automatic Receipt Printing | Automatic Receipt Printing | `pos_iface_print_auto` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.iface_print_auto | لا يُدخل (للعرض فقط) |   | ستتم طباعة الإيصال تلقائياً عند نهاية كل طلب. |
| SMS Enabled | SMS Enabled | `pos_module_pos_sms` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.module_pos_sms | لا يُدخل (للعرض فقط) |   | تفعيل خاصية الرسائل النصية القصيرة لـ point_of_sale |
| Self-service invoicing | Self-service invoicing | `point_of_sale_use_ticket_qr_code` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.point_of_sale_use_ticket_qr_code | لا يُدخل (للعرض فقط) |   | قم بطباعة المعلومات على الإيصال للسماح للعميل بالوصول إلى الفاتورة في أي وقت من بوابة النظام. |
| Print | Print | `point_of_sale_ticket_portal_url_display_mode` | قائمة اختيارات ثابتة | إلزامي |  | منقول آلياً من company_id.point_of_sale_ticket_portal_url_display_mode؛ الخيارات: QR Code، رابط URL، رمز QR + رابط | لا يُدخل (للعرض فقط) |   | اختر كيفية طباعة رابط URL الخاص بالبوابة على الإيصال. |
| Gift Receipt | Gift Receipt | `pos_basic_receipt` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.basic_receipt | لا يُدخل (للعرض فقط) |   | طباعة إيصال هدية دون إظهار الأسعار، مثالي للمشتريات المُقدَّمة كهدايا. |
| Bill Printing | Bill Printing | `pos_iface_printbill` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.iface_printbill | لا يُدخل (للعرض فقط) |   | يتيح طباعة الفاتورة المبدئية قبل إتمام الدفع. |
| Customise info | Customise info | `pos_use_custom_receipt_info` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_custom_receipt_info | لا يُدخل (للعرض فقط) |   | أدخل هذه البيانات إذا كانت معلومات المتجر تختلف عن بيانات الشركة |
| phone placeholder | phone placeholder | `custom_phone_placeholder` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.company_id.phone | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Email | Email | `custom_email_placeholder` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.company_id.email | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Website Link | Website Link | `custom_website_placeholder` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.company_id.website | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Receipt Address | Receipt Address | `custom_address_placeholder` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.company_id.receipt_address | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Phone Nb | Phone Nb | `pos_custom_phone` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.custom_phone | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| email placeholder | email placeholder | `pos_custom_email` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.custom_email | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Website | Website | `pos_custom_website` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.custom_website | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Address | Address | `pos_custom_receipt_address` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.custom_receipt_address | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Logo | Logo | `pos_custom_logo` | ملف أو صورة | اختياري |  | منقول آلياً من pos_config_id.custom_logo | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Austria Fiscalization | Austria Fiscalization | `module_l10n_at_pos` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | إعداد بيانات اعتماد Fiskaly المطلوبة للامتثال الضريبي النمساوي (RKSV) |
| Adyen Payment Terminal | Adyen Payment Terminal | `module_pos_adyen` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات بواسطة Adyen. قم بتعيين بيانات اعتماد Adyen الخاصة بك في طريقة الدفع ذات الصلة. |
| Stripe Payment Terminal | Stripe Payment Terminal | `module_pos_stripe` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات عن طريق Stripe. قم بإعداد بيانات اعتماد Stripe الخاصة بك في طريقة الدفع ذات الصلة. |
| Viva.com Payment Terminal | Viva.com Payment Terminal | `module_pos_viva_com` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات عن طريق Viva.com في جهاز الدفع أو الهاتف المحمول. |
| Razorpay Payment Terminal | Razorpay Payment Terminal | `module_pos_razorpay` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات بواسطة Razorpay. قم بتعيين بيانات اعتماد Razorpay الخاصة بك في طريقة الدفع ذات الصلة. |
| Mercado Pago Payment Terminal | Mercado Pago Payment Terminal | `module_pos_mercado_pago` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات بواسطة Mercado Pago. قم بتعيين بيانات اعتماد Mercado Pago الخاصة بك في طريقة الدفع ذات الصلة. |
| Pine Labs Payment Terminal | Pine Labs Payment Terminal | `module_pos_pine_labs` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات بواسطة Pine Labs. قم بتعيين بيانات اعتماد Pine Labs الخاصة بك على طريقة الدفع ذات الصلة. |
| QFPay Payment Terminal | QFPay Payment Terminal | `module_pos_qfpay` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تتم معالجة المعاملات بواسطة QFPay. قم بتعيين بيانات اعتماد QFPay الخاصة بك على طريقة الدفع ذات الصلة. |
| DPO Pay Payment Terminal | DPO Pay Payment Terminal | `module_pos_dpopay` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | تُعالَج المعاملات عبر DPO Pay. أدخل بيانات اعتماد DPO Pay في إعدادات طريقة الدفع المرتبطة. |
| Background Image | Background Image | `pos_customer_display_bg_img` | ملف أو صورة | اختياري |  | منقول آلياً من pos_config_id.customer_display_bg_img | لا يُدخل (للعرض فقط) |   |  |
| Other Devices | Other Devices | `pos_other_devices` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.other_devices | لا يُدخل (للعرض فقط) |   | ربط الطابعات بنقطة البيع. |
| Receipt Printers | Receipt Printers | `pos_receipt_printer_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «طابعة نقطة البيع» (pos.printer)؛ منقول آلياً من pos_config_id.receipt_printer_ids | لا يُدخل (للعرض فقط) |   |  |
| Note Models | Note Models | `pos_note_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «ملاحظة نقطة البيع» (pos.note)؛ منقول آلياً من pos_config_id.note_ids | لا يُدخل (للعرض فقط) |   | الملاحظات المحددة مسبقاً في نقطة البيع هذه. |
| Preparation devices | Preparation devices | `pos_preparation_devices` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.preparation_devices | لا يُدخل (للعرض فقط) |   | ربط طابعات التحضير لطباعة الطلبات في المطبخ أو البار... |
| Preparation Printers | Preparation Printers | `pos_preparation_printer_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «طابعة نقطة البيع» (pos.printer)؛ منقول آلياً من pos_config_id.preparation_printer_ids | لا يُدخل (للعرض فقط) |   |  |
| Show Items on Fired Course Ticket | Show Items on Fired Course Ticket | `pos_use_show_items_on_course_ticket` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_show_items_on_course_ticket | لا يُدخل (للعرض فقط) |   | إظهار الأصناف مرة أخرى في تذكرة مرحلة التقديم على طابعة التجهيز |
| Enable Course Allocation | Enable Course Allocation | `pos_use_course_allocation` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.use_course_allocation | لا يُدخل (للعرض فقط) |   |  |
| Operation Type | Operation Type | `pos_picking_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «نوع التجهيز» (stock.picking.type)؛ منقول آلياً من pos_config_id.picking_type_id | لا يُدخل (للعرض فقط) |   |  |
| Ship Later | Ship Later | `pos_ship_later` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من pos_config_id.ship_later | لا يُدخل (للعرض فقط) |   |  |
| Warehouse (PoS) | Warehouse (PoS) | `pos_warehouse_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «المخزن» (stock.warehouse)؛ منقول آلياً من pos_config_id.warehouse_id | لا يُدخل (للعرض فقط) |   |  |
| Shipping Policy | Shipping Policy | `pos_picking_policy` | قائمة اختيارات ثابتة | إلزامي بشرط |  | منقول آلياً من pos_config_id.picking_policy؛ الخيارات: في أقرب وقت، مع طلبات متأخرة، عندما تجهز كل الأصناف | لا يُدخل (للعرض فقط) |   | إذا سلّمت كل الأصناف دفعة واحدة، يُجدول التسليم حسب أطول مدة تجهيز بين الأصناف، وإلا فحسب أقصرها. |
| Update quantities in stock | Update quantities in stock | `update_stock_quantities` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من company_id.point_of_sale_update_stock_quantities؛ الخيارات: عند إغلاق وردية الصندوق، فوراً | لا يُدخل (للعرض فقط) |   | عند إغلاق وردية الصندوق: تُنشأ حركة مخزون واحدة للوردية كلها عند إغلاقها فوراً: كل طلب يصل للخادم تُنشأ له حركة مخزون خاصة |
| Google Places Use Api New | Google Places Use Api New | `google_places_use_api_new` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_google_places_use_api_new) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Not Subject to VAT Available | Not Subject to VAT Available | `vat_disabled_available` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.vat_disabled_available | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Country Group Codes | Country Group Codes | `company_country_group_codes` | بيانات JSON | اختياري |  | منقول آلياً من company_id.country_id.country_group_codes | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Company Country Code | Company Country Code | `company_country_code` | نص قصير | اختياري |  | منقول آلياً من company_id.country_id.code | لا يُدخل (للعرض فقط) |  يظهر بشرط | كود الدولة حسب المعيار الدولي أيزو المكون من حرفين. يمكنك استخدام هذا الحقل لإجراء بحث سريع. |
| Base Tax Received Account Active | Base Tax Received Account Active | `account_cash_basis_base_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_cash_basis_base_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Invoice Online Payment | Invoice Online Payment | `module_account_payment` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Gain Exchange Rate Account Active | Gain Exchange Rate Account Active | `income_currency_exchange_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من income_currency_exchange_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Loss Exchange Rate Account Active | Loss Exchange Rate Account Active | `expense_currency_exchange_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من expense_currency_exchange_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Bank Suspense Account Active | Bank Suspense Account Active | `account_journal_suspense_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_journal_suspense_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Internal Transfer Account Active | Internal Transfer Account Active | `transfer_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من transfer_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Customer Invoices Discounts Account Active | Customer Invoices Discounts Account Active | `account_discount_expense_allocation_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_discount_expense_allocation_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Vendor Bills Discounts Account Active | Vendor Bills Discounts Account Active | `account_discount_income_allocation_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_discount_income_allocation_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Early Discount Gain Account Active | Early Discount Gain Account Active | `account_journal_early_pay_discount_gain_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_journal_early_pay_discount_gain_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Early Discount Loss Account Active | Early Discount Loss Account Active | `account_journal_early_pay_discount_loss_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من account_journal_early_pay_discount_loss_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Income Account Active | Income Account Active | `income_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من income_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Expense Account Active | Expense Account Active | `expense_account_active` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من expense_account_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Forced Audit Trail | Forced Audit Trail | `force_restrictive_audit_trail` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.force_restrictive_audit_trail | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Display Account Storno | Display Account Storno | `display_account_storno` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من company_id.display_account_storno | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Logo Name | Logo Name | `pos_custom_logo_name` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.custom_logo_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Background Image Name | Background Image Name | `pos_customer_display_bg_img_name` | نص قصير | اختياري |  | منقول آلياً من pos_config_id.customer_display_bg_img_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إدارة المستخدمين | يفتح شاشة `67` | دائماً | لا | يفتح شاشة «المستخدمون». |  |
| إضافة لغات | يفتح شاشة `41` | دائماً | لا | يفتح شاشة «إضافة لغات». |  |
| إدارة اللغات | يفتح شاشة `52` | دائماً | لا | يفتح شاشة «اللغات». |  |
| تحديث المعلومات | إجراء برمجي `open_company` | دائماً | لا | زر «تحديث المعلومات»: يفتح شاشة مرتبطة. |  (`base_setup/models/res_config_settings.py`) |
| إدارة الشركات | يفتح شاشة `51` | دائماً | لا | يفتح شاشة «الشركات». |  |
| تهيئة تخطيط المستند | يفتح شاشة `315` | دائماً | لا | يفتح شاشة «قم بتهيئة مخطط مستندك». |  |
| تعديل المخطط | إجراء برمجي `edit_external_header` | بحسب حالة السجل | لا | زر «تعديل المخطط»: ينفذ الإجراء `edit_external_header` على «تهيئة الإعدادات». |  (`base_setup/models/res_config_settings.py`) |
| معاينة المستند | يفتح شاشة `80` | بحسب حالة السجل | لا | يفتح شاشة «معاينة التقرير الخارجي». |  |
| تحديث مخطط البريد الإلكتروني | إجراء برمجي `open_email_layout` | بحسب حالة السجل | لا | زر «تحديث مخطط البريد الإلكتروني»: يفتح شاشة مرتبطة. |  (`mail/models/res_config_settings.py`) |
| مراجعة كافة القوالب | إجراء برمجي `open_mail_templates` | دائماً | لا | زر «مراجعة كافة القوالب»: يفتح شاشة مرتبطة. |  (`mail/models/res_config_settings.py`) |
| خوادم الرسائل الوارد | يفتح شاشة `117` | دائماً | لا | يفتح شاشة «خوادم البريد الوارد». |  |
| خوادم رسائل البريد الإلكتروني الصادرة | يفتح شاشة `17` | دائماً | لا | يفتح شاشة «خوادم البريد الصادر». |  |
| تهيئة رسائل البريد التلخيصية | يفتح شاشة `233` | دائماً | لا | يفتح شاشة «رسائل البريد الإلكتروني الموجزة». |  |
| أنواع الأنشطة | يفتح شاشة `138` | دائماً | لا | يفتح شاشة «أنواع الأنشطة». |  |
| خطط النشاط | يفتح شاشة `143` | دائماً | لا | يفتح شاشة «خطط النشاط». |  |
| الأدوار | يفتح شاشة `137` | دائماً | لا | يفتح شاشة «الأدوار». |  |
| تكوين خوادم ICE | يفتح شاشة `126` | دائماً | لا | يفتح شاشة «خوادم ICE». |  |
| Edit Client Bundle | إجراء برمجي `action_open_sfu_client_source` | دائماً | لا | زر «Edit Client Bundle»: يفتح شاشة مرتبطة. |  (`mail/models/res_config_settings.py`) |
| عرض خدماتي | إجراء برمجي `iap_action_view_my_services` | دائماً | لا | زر «عرض خدماتي»: يعرض السجلات المرتبطة. |  (`iap/models/res_config_settings.py`) |
| صلاحيات الوصول الافتراضية | إجراء برمجي `action_open_template_user` | دائماً | لا | زر «صلاحيات الوصول الافتراضية»: يفتح شاشة مرتبطة. |  (`base/models/res_config.py`) |
| صلاحيات الوصول الافتراضية | إجراء برمجي `open_new_user_default_groups` | دائماً | لا | زر «صلاحيات الوصول الافتراضية»: يفتح شاشة مرتبطة. |  (`base_setup/models/res_config_settings.py`) |
| إدارة مفاتيح الواجهة البرمجية للتطبيق | يفتح شاشة `70` | دائماً | لا | يفتح شاشة «إدراج مفاتيح الواجهة البرمجية للتطبيق». |  |
| التحويل إلى الواجهة الجديدة | إجراء برمجي `action_google_places_switch_to_api_new` | دائماً | لا | زر «التحويل إلى الواجهة الجديدة»: ينفذ الإجراء `action_google_places_switch_to_api_new` على «تهيئة الإعدادات». |  (`google_address_autocomplete/models/res_config_settings.py`) |
| الخصائص | يفتح شاشة `204` | دائماً | لا | يفتح شاشة «الخصائص». |  |
| الوحدات والتغليف | يفتح شاشة `92` | دائماً | لا | يفتح شاشة «الوحدات والتغليف». |  |
| تهيئة طرق التوصيل | إجراء برمجي `action_view_delivery_methods` | بحسب حالة السجل | لا | زر «تهيئة طرق التوصيل»: يعرض السجلات المرتبطة. |  (`stock/models/res_config_settings.py`) |
| البحث عن مزوّد خدمة توصيل | يفتح شاشة `459` | دائماً | لا | يفتح شاشة «جميع مزوّدي خدمات التوصيل». |  |
| مواقع التخزين | يفتح شاشة `449` | دائماً | لا | يفتح شاشة «مواقع التخزين». |  |
| تعيين مسارات المخازن | يفتح شاشة `402` | دائماً | لا | يفتح شاشة «المخازن». |  |
| مراكز العمل | يفتح شاشة `532` | دائماً | لا | يفتح شاشة «مراكز العمل». |  |
| إعادة تحميل | إجراء برمجي `reload_template` | بحسب حالة السجل | لا | زر «إعادة تحميل»: يحمّل البيانات. |  (`account/models/res_config_settings.py`) |
| تخطيط الضرائب في OSS | إجراء برمجي `action_eu_oss_tax_mapping` | دائماً | لا | زر «تخطيط الضرائب في OSS»: ينفذ الإجراء `action_eu_oss_tax_mapping` على «تهيئة الإعدادات». |  (`account/models/res_config_settings.py`) |
| العملات | يفتح شاشة `63` | دائماً | لا | يفتح شاشة «العملات». |  |
| طرق التقريب | يفتح شاشة `314` | بحسب حالة السجل | لا | يفتح شاشة «طرق التقريب». |  |
| تحديث الشروط | إجراء برمجي `action_update_terms` | دائماً | لا | زر «تحديث الشروط»: ينفذ الإجراء `action_update_terms` على «تهيئة الإعدادات». |  (`account/models/res_config_settings.py`) |
| إنشاء رابط URL جديد | إجراء برمجي `regenerate_kiosk_key` | دائماً | لا | زر «إنشاء رابط URL جديد»: ينشئ السجلات آلياً. |  (`hr_attendance/models/res_config_settings.py`) |
| + متجر جديد | إجراء برمجي `action_pos_config_create_new` | دائماً | لا | زر «+ متجر جديد»: ينشئ سجلاً. |  (`point_of_sale/models/res_config_settings.py`) |
| اضغط هنا لإغلاق وردية الصندوق | إجراء برمجي `pos_close_ui` | دائماً | لا | زر «اضغط هنا لإغلاق وردية الصندوق»: يغلق. |  (`pos_self_order/models/res_config_settings.py`) |
| تهيئة أنواع الطلب | يفتح شاشة `606` | دائماً | لا | يفتح شاشة «أنواع الطلب». |  |
| الصالات | يفتح شاشة `707` | دائماً | لا | يفتح شاشة «مخططات الصالات». |  |
| معاينة واجهة الويب | إجراء برمجي `preview_self_order_app` | دائماً | لا | زر «معاينة واجهة الويب»: يعرض السجلات المرتبطة. |  (`pos_self_order/models/res_config_settings.py`) |
| أزرار القائمة الرئيسية | إجراء برمجي `custom_link_action` | دائماً | لا | زر «أزرار القائمة الرئيسية»: ينفذ الإجراء `custom_link_action` على «تهيئة الإعدادات». |  (`pos_self_order/models/res_config_settings.py`) |
| طباعة رموز QR | إجراء برمجي `generate_qr_codes_page` | بحسب حالة السجل | لا | زر «طباعة رموز QR»: ينشئ السجلات آلياً. | Generate the data needed to print the QR codes page (`pos_self_order/models/res_config_settings.py`) |
| تنزيل رموز QR | إجراء برمجي `generate_qr_codes_zip` | بحسب حالة السجل | لا | زر «تنزيل رموز QR»: ينشئ السجلات آلياً. |  (`pos_self_order/models/res_config_settings.py`) |
| حاملات معدنية/خشبية مجانية | إجراء برمجي `get_pos_qr_stands` | بحسب حالة السجل | لا | زر «حاملات معدنية/خشبية مجانية»: ينفذ الإجراء `get_pos_qr_stands` على «تهيئة الإعدادات». | Redirect to the get the free stands with the data of QR codes for the current POS config (`pos_self_order/models/res_config_settings.py`) |
| طرق الدفع | يفتح شاشة `595` | دائماً | لا | يفتح شاشة «طرق الدفع». |  |
| قواعد التقريب | يفتح شاشة `314` | بحسب حالة السجل | لا | يفتح شاشة «طرق التقريب». |  |
| نقاط البيع | يفتح شاشة `598` | دائماً | لا | يفتح شاشة «قائمة نقطة البيع». |  |
| مجموعات الأصناف | يفتح شاشة `587` | دائماً | لا | يفتح شاشة «مجموعات الأصناف». |  |
| تشغيل يدوي | إجراء برمجي `action_launch_cron_generate_invoice_period` | بحسب حالة السجل | لا | زر «تشغيل يدوي»: ينشئ السجلات آلياً. |  (`point_of_sale/models/res_config_settings.py`) |
| الضرائب | يفتح شاشة `304` | دائماً | لا | يفتح شاشة «الضرائب». |  |
| التصنيفات الضريبية | يفتح شاشة `319` | دائماً | لا | يفتح شاشة «التصنيفات الضريبية». |  |
| قوائم الأسعار | يفتح شاشة `207` | دائماً | لا | يفتح شاشة «قوائم الأسعار». |  |
| العروض والخصومات | يفتح شاشة `502` | دائماً | لا | يفتح شاشة «العروض والخصومات». |  |
| بطاقات الهدايا والمحفظة الإلكترونية | يفتح شاشة `503` | دائماً | لا | يفتح شاشة «بطاقات الهدايا والمحفظة الإلكترونية». |  |
| طريقة الدفع | إجراء برمجي `open_payment_method_form` | بحسب حالة السجل | لا | زر «طريقة الدفع»: يسجل الدفع أو الصرف. |  (`point_of_sale/models/res_config_settings.py`) |
| الملاحظات | يفتح شاشة `578` | دائماً | لا | يفتح شاشة «الملاحظات الجاهزة». |  |
| إضافة طابعة | إجراء برمجي `action_pos_printer_dialog` | دائماً | لا | زر «إضافة طابعة»: يطبع السجل. |  (`point_of_sale/models/res_config_settings.py`) |
| إدارة الطابعات | يفتح شاشة `610` | دائماً | لا | يفتح شاشة «الطابعات». |  |

#### البحث والفلاتر

- **يُبحث في:** ID

<a id="s212"></a>

### 5.41 المسميات الوظيفية — Job Positions

- **المسار:** الموظفون / التهيئة / التوظيف / المسميات الوظيفية
- **Path:** Employees / Configuration / Recruitment / Job Positions
- **البيانات:** المسمى الوظيفي (`hr.job`، الجدول `hr_job`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** أأنت جاهز لتقوم بالتوظيف بشكل أكثر كفاءة؟                                                         فلنقم بإنشاء منصب وظيفي
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الموظفون / الأقسام؛ الموظفون / التهيئة / الموظف / أنواع الموظفين؛ الموظفون / شؤون الموظفين

> لا توجد سجلات في هذه القائمة في نسخة الاختبار (يعرض Odoo بيانات مثال غير قابلة للفتح)، فلم تُلتقط صورة لسجل. حقول السجل موثقة أدناه من تعريف الشاشة.

![المسميات الوظيفية: قائمة السجلات](images/m212_1.jpg)

*الصورة: المسميات الوظيفية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | المسمى الوظيفي | عمود | نص قصير |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Job Position | Job Position | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Recruiter | Recruiter | `recruiter_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الموظف» (hr.employee)؛ يُحسب آلياً (_compute_recruiter_id) ويُحفظ | لا يُدخل (للعرض فقط) | التفاصيل / عملية التوظيف  | سيكون مسؤول التوظيف القيمة الافتراضية لكافة المتقدمين للوظائف في هذا المنصب            الوظيفي. تتم إضافة مسؤول التوظيف تلقائياً إلى كافة الاجتماعات مع المتقدم للوظيفة. |
| Target | Target | `no_of_recruitment` | رقم صحيح | اختياري | 1 |  | يُكتب رقماً | التفاصيل / عملية التوظيف  | عدد الموظفين المتوقع توظيفهم. |
| Department | Department | `department_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department)؛ يُحسب آلياً (_compute_department_id) ويُحفظ | لا يُدخل (للعرض فقط) | التفاصيل / الوظيفة  |  |
| المهارات المتوقعة | Current Job Skill | `current_job_skill_ids` | جدول أسطر تابعة | اختياري |  | من «Skill for job position» (hr.job.skill)؛ يُحسب آلياً (_compute_current_job_skill_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) | التفاصيل / الوظيفة  |  |
| Employee Type | Employee Type | `employee_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع الموظف» (hr.employee.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | التفاصيل / العقد  |  |
| Job Description | Job Description | `description` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص | الملخص  |  |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | مطعم الريف اليمني | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
**أسطر «المهارات المتوقعة»** (Skill for job position): skill_id (اختيار سجل واحد من شاشة أخرى)، skill_level_id (اختيار سجل واحد من شاشة أخرى)، Display Name (نص قصير)، color (رقم صحيح)

#### البحث والفلاتر

- **يُبحث في:** المسمى الوظيفي، Department
- **فلاتر جاهزة:** مؤرشف، القسم، نوع الموظف
- **تجميع حسب:** القسم، نوع الموظف

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `hr_job_name_company_uniq`: The name of the job position must be unique per department in company!
- قاعدة في قاعدة البيانات `hr_job_no_of_recruitment_positive`: The expected number of new employees must be positive.

<a id="s213"></a>

### 5.42 قوالب العقود — Contract Templates

- **المسار:** الموظفون / التهيئة / التوظيف / قوالب العقود
- **Path:** Employees / Configuration / Recruitment / Contract Templates
- **البيانات:** عقد الموظف (`hr.version`، الجدول `hr_version`)
- **عدد السجلات في نسخة الاختبار:** 4
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** لم يتم العثور على قالب                   فلننشئ واحداً
- **تعرض فقط:** السجلات التي تحقق الشرط `[('employee_id', '=', False)]`
- **من يرى الشاشة في القائمة:** الموظفون / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids)]` فقط
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / المورد / جداول الدوام؛ الفوترة / التهيئة / المحاسبة / العملات؛ الموظفون / الأقسام؛ الموظفون / التهيئة / التوظيف / المسميات الوظيفية؛ الموظفون / التهيئة / الموظف / أنواع الموظفين؛ الموظفون / شؤون الموظفين

![قوالب العقود: قائمة السجلات](images/m213_1.jpg)

*الصورة: قوالب العقود — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | الوظيفة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المسمى الوظيفي» (hr.job) |
| 6 | القسم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «القسم» (hr.department) |
| 7 | الأجر | عمود | مبلغ مالي؛ إجمالي المرتب الشهري للموظف. |
| 8 | نوع الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نوع الموظف» (hr.employee.type) |
| 9 | نوع هيكل الراتب | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نوع هيكل الراتب» (hr.payroll.structure.type)؛ يُحسب آلياً (_compute_structure_type_id) ويُحفظ |
| 10 | ساعات العمل | عمود | اختيار سجل واحد من شاشة أخرى؛ من «فترة عمل المَورِد» (resource.calendar) |

![قوالب العقود: سجل جديد (لم يُحفظ)](images/m213_2.jpg)

*الصورة: قوالب العقود — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | معلومات الراتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | اسم القالب | حقل | نص قصير، اختياري |
| 5 | الوظيفة | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «المسمى الوظيفي» (hr.job) |
| 6 | القسم | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «القسم» (hr.department) |
| 7 | مسؤول الموارد البشرية? | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «المستخدم» (res.users)؛ الشخص المسؤول عن تصديق عقود الموظفين. |
| 8 | نوع الموظف | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «نوع الموظف» (hr.employee.type) |
| 9 | الأجر? | حقل | مبلغ مالي، اختياري؛ إجمالي المرتب الشهري للموظف. |
| 10 | فئة الأجر | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «نوع هيكل الراتب» (hr.payroll.structure.type)؛ يُحسب آلياً (_compute_structure_type_id) ويُحفظ |
| 11 | ساعات العمل? | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «فترة عمل المَورِد» (resource.calendar) |
| 12 | حسب الحضور? | حقل | نعم / لا (مربع اختيار)، اختياري؛ When enabled, payslips are computed from badge records rather than the employee's work schedule. Time off is always accounted for. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد |   |  |
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| تاريخ السريان | Effective Date | `date_version` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| Job | Job | `job_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المسمى الوظيفي» (hr.job) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Department | Department | `department_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| HR Responsible | HR Responsible | `hr_responsible_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   | الشخص المسؤول عن تصديق عقود الموظفين. |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) | معلومات الراتب يظهر بشرط |  |
| نوع الموظف | Employee Type | `employee_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع الموظف» (hr.employee.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | معلومات الراتب / نظرة عامة على العقد  |  |
| Wage | Wage | `wage` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل | معلومات الراتب / نظرة عامة على العقد  | إجمالي المرتب الشهري للموظف. |
| فئة الأجر | Salary Structure Type | `structure_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري | Employee | من «نوع هيكل الراتب» (hr.payroll.structure.type)؛ يُحسب آلياً (_compute_structure_type_id) ويُحفظ | لا يُدخل (للعرض فقط) | معلومات الراتب / نظرة عامة على العقد  |  |
| Working Hours | Working Hours | `resource_calendar_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | 40 hours/week | من «فترة عمل المَورِد» (resource.calendar) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | معلومات الراتب / جدولة  |  |
| Attendance Based | Attendance Based | `attendance_based` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | معلومات الراتب / جدولة  | When enabled, payslips are computed from badge records rather than the employee's work schedule. Time off is always accounted for. |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | اختياري | مطعم الريف اليمني | من «الشركة» (res.company)؛ يُحسب آلياً (_compute_company_id) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Company country | Company country | `company_country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country)؛ منقول آلياً من company_id.country_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Employee، Job، Department، Working Hours
- **فلاتر جاهزة:** عقد جاري، العقود المنتهية، العقود المستقبلية، الموظفون على رأس العمل، تاريخ بدء العقد، تاريخ انتهاء العقد، مؤرشف، الأنشطة المتأخرة، أنشطة اليوم، الأنشطة المستقبلية، الموظف، المسمى الوظيفي، القسم، جدول العمل، نوع هيكل الراتب
- **تجميع حسب:** الموظف، المسمى الوظيفي، القسم، جدول العمل، نوع هيكل الراتب

#### التحققات ورسائل الخطأ المحتملة

- Check that the time off of the versions does not span different working schedules. (`_check_contracts`)
- تحقق برمجي `_check_dates` في `hr/models/hr_version.py`
- قاعدة في قاعدة البيانات `hr_version_check_contract_start_date_defined`: The contract must have a start date.
- قاعدة في قاعدة البيانات `hr_version_check_unique_date_version`: An employee cannot have multiple active versions sharing the same effective date.
- قاعدة في قاعدة البيانات `hr_version_check_wage_positive`: The wage must be a positive value.

<a id="s291"></a>

### 5.43 أنواع الدوام — Time Types

- **المسار:** الموظفون / التهيئة / الدوام / أنواع الدوام
- **Path:** Employees / Configuration / Time Management / Time Types
- **البيانات:** نوع الوقت (`hr.work.entry.type`، الجدول `hr_work_entry_type`)
- **عدد السجلات في نسخة الاختبار:** 18
- **طرق العرض:** list,kanban,form
- **الهدف (من نص المساعدة في الشاشة):** إنشاء نوع وقت جديد
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (ع)؛ الموظفون / المدير (عتإح)؛ الإجازات / الموظف (ع)؛ الإجازات / المدير (عتإح)؛ المستخدم: يمكنه قراءة سجلات حضوره (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('country_id', 'in', user.env.companies.mapped('country_id').ids + [False])]` فقط

> هذه القائمة تفتح الشاشة نفسها الموثقة في موضع آخر من هذه الوثيقة.

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Allocations | Allocations | `allocation_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_allocation_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Group Time Off | Group Time Off | `group_days_leave` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_group_days_leave) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط | إذا تم تعيين الحقل النشط إلى خطأ، فسيتيح لك ذلك إخفاء نوع الوقت دون إزالته. |
| الرمز | Payroll Code | `code` | نص قصير | إلزامي |  |  | يُكتب باليد |   | يُستخدم الرمز كمرجع في قواعد الرواتب. انتبه، قد يؤدي تغيير رمز حالي إلى نتائج غير مرغوب فيها. |
| يعتبر | Count As | `count_as` | قائمة اختيارات ثابتة | إلزامي | وقت العمل | الخيارات: وقت العمل، الغياب | يُختار من القائمة المنسدلة |   | يحدد ما إذا كان القيد يُحتسب كوقت عمل أم غياب. |
| Unit | Unit | `unit_of_measure` | قائمة اختيارات ثابتة | إلزامي | ساعات | الخيارات: ساعات، الأيام | يُختار من القائمة المنسدلة |   | Define if the time type will be allocated/accrued in hours or days |
| Duration Type | Duration Type | `request_unit` | قائمة اختيارات ثابتة | إلزامي | Full Day | الخيارات: Full Day، نصف يوم، Custom Hours | يُختار من القائمة المنسدلة |   | Define the minimum time off duration in which an employee can take when requesting a leave |
| Selectable in Time Off | Selectable in Time Off | `time_off_selectable` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Selectable in Working Schedule | Selectable in Working Schedule | `resource_calendar_selectable` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_resource_calendar_selectable) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Country | Country | `country_id` | اختيار سجل واحد من شاشة أخرى | اختياري | اليمن | من «res.country» (res.country) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Display Code | Display Code | `display_code` | نص قصير | اختياري |  |  | يُكتب باليد |   | يمكن تغيير هذا الرمز، فهو لغرض العرض فقط (3 أحرف كحد أقصى) |
| Color | Color | `color` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   | The color selected here will be used in every screen with the time type. |
| الموافقة | Time Off Validation | `leave_validation_type` | قائمة اختيارات ثابتة | اختياري | By HR Responsible | الخيارات: None، By HR Responsible، By Time Off Approver، By HR Responsible and Time Off Approver | يُختار من القائمة المنسدلة | الإجازات / طلبات الإجازات  |  |
| Requires Allocation | Requires Allocation | `requires_allocation` | نعم / لا (مربع اختيار) | إلزامي | True |  | ضغطة على المربع | الإجازات / التخصيص  |  |
| Allow Employee Requests | Allow Employee Requests | `employee_requests` | نعم / لا (مربع اختيار) | إلزامي |  |  | ضغطة على المربع | الإجازات / التخصيص يظهر بشرط | طلبات الأيام الإضافية المسموح بها: يمكنك طلب أيام مخصصة لنفسك.          غير مسموح بها: لا يمكن للمستخدم طلب أيام مخصصة. |
| الموافقة | Approval | `allocation_validation_type` | قائمة اختيارات ثابتة | اختياري | By HR Responsible | الخيارات: None، By HR Responsible، By Time Off Approver، By HR Responsible and Time Off Approver | يُختار من القائمة المنسدلة | الإجازات / التخصيص يظهر بشرط | قم بتحديد مستوى الموافقة المطلوب في حال الطلب من قِبَل الموظف             #     - لا حاجة للتصديق: تتم الموافقة على طلب الموظف تلقائياً.             #     - تتم الموافقة من قِبَل مدير الإجازات: يجب أن تتم الموافقة على طلب الموظف يدوياً             #       من ق |
| Allow Negative | Allow Negative | `allows_negative` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | إذا تم تحديده، يمكن أن يتجاوز طلب المستخدمين الأيام المخصصة ويمكن أن يصبح الرصيد سلبيًا. |
| Maximum Excess Amount | Maximum Excess Amount | `max_allowed_negative` | رقم صحيح | اختياري |  |  | يُكتب رقماً | الإجازات / التهيئة  | حدد الحد الأقصى لمستوى الأيام السلبية التي يمكن أن يصل إليها هذا النوع من الإجازة. يجب أن تكون القيمة 1 على الأقل. |
| Count Days as | Count Days as | `count_days_as` | قائمة اختيارات ثابتة | اختياري | Working Days | الخيارات: Working Days، Calendar Days | يُختار من القائمة المنسدلة | الإجازات / التهيئة  | If you take a leave on the whole week, worked days will result in a various number based on the working hours of the employee, calendar days will result in 7 in every case. |
| Ignore Public Holidays | Ignore Public Holidays | `include_public_holidays_in_duration` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | يجب أن يتم حساب الإجازات الرسمية ضمن مدة الإجازة عند التقدم بطلب إجازة |
| Hide On Dashboard | Hide On Dashboard | `hide_on_dashboard` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | لا يزال من الممكن تحديد المخصصات غير المرئية عند أخذ إجازة، ولكن لن يتم عرضها ببساطة على لوحة معلومات الإجازة. |
| Supporting Document Expected | Supporting Document Expected | `support_document` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة  | When enabled, employees will see a notice that this leave type requires a supporting document. |
| Eligible for Accrual Rate | Eligible for Accrual Rate | `elligible_for_accrual_rate` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_eligible_for_accrual_rate) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | الإجازات / التهيئة  | If checked, this time type will be taken into account for accruals computation. |
| Allow Request on Top | Allow Request on Top | `allow_request_on_top` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإجازات / التهيئة يظهر بشرط | إذا تم تحديد هذه الخانة، يمكن للمستخدمين طلب إجازة أخرى بالإضافة إلى الإجازات من هذا النوع. |
| Display Time Off in Calendar | Display Time Off in Calendar | `create_calendar_meeting` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | الإجازات / التهيئة  | If this field is checked, every leave request of this type will have a corresponding entry in the calendar application. There will be no entry if this stays unchecked. |
| Rate | Rate | `amount_rate` | رقم عشري | اختياري | 1.0 |  | يُكتب رقماً | الرواتب / احتساب  | النسبة المئوية للأجور المدفوعة. للإجازة مدفوعة الأجر القياسية عيّنها إلى 100%، وللإجازة غير مدفوعة الأجر إلى 0%، أو للأجر المضاعف إلى 200%. |
| خارجي | External Code | `external_code` | نص قصير | اختياري |  |  | يُكتب باليد | الرواتب / رمز الصادرات  | استخدم هذا الكود لتصدير بياناتك إلى طرف خارجي |
| Description | Description | `description` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الرواتب  |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| calendar_today | إجراء برمجي `action_see_days_allocated` | بحسب حالة السجل | لا | ينفذ `action_see_days_allocated`. |  (`hr_holidays/models/hr_work_entry_type.py`) |
| calendar_today | إجراء برمجي `action_see_group_leaves` | بحسب حالة السجل | لا | ينفذ `action_see_group_leaves`. |  (`hr_holidays/models/hr_work_entry_type.py`) |

#### البحث والفلاتر

- **يُبحث في:** نوع الوقت
- **فلاتر جاهزة:** وقت العمل، وقت الغياب، مؤرشف، الدولة، يعتبر
- **تجميع حسب:** الدولة، يعتبر

#### التحققات ورسائل الخطأ المحتملة

- Forbid requests on top of absences. (`_check_allow_request_on_top`)
- There should be maximum one work entry type per code, per country. (`_check_code_unicity`)
- تحقق برمجي `_check_country_id` في `hr_work_entry/models/hr_work_entry_type.py`
- Working time types always count for the accruals. (`_check_elligible_for_accrual_rate`)
- Forbid changing ``count_days_as`` once requests of the type exist. (`_check_leaves_for_count_days_as`)
- Forbid changing whether public holidays count when this year's requests overlap one. (`_check_overlapping_public_holidays`)
- Forbid changing ``requires_allocation`` once requests of the type exist. (`check_allocation_requirement_edit_validity`)
- قاعدة في قاعدة البيانات `hr_work_entry_type_check_negative`: The maximum excess amount should be greater than 0. If you want to set 0, disable the negative cap instead.

<a id="s210"></a>

### 5.44 جداول الدوام — Working Schedules

- **المسار:** الموظفون / التهيئة / الدوام / جداول الدوام
- **Path:** Employees / Configuration / Time Management / Working Schedules
- **البيانات:** فترة عمل المَورِد (`resource.calendar`، الجدول `resource_calendar`)
- **عدد السجلات في نسخة الاختبار:** 3
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** حدد ساعات العمل والجدول الزمني الذي يمكن جدولته لأعضاء المشروع
- **تعرض فقط:** السجلات التي تحقق الشرط `['\|', ('company_id', '=', False), ('company_id', 'in', allowed_company_ids)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإنتاج / المستخدم (ع)؛ الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ الموظفون / المسؤول: إدارة كافة الموظفين (ع)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإجازات / التهيئة / خطط الاستحقاق؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / تقني / المورد / جداول الدوام

> هذه القائمة تفتح الشاشة نفسها الموثقة في موضع آخر من هذه الوثيقة.

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Employees Count | Employees Count | `employees_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_employees_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| الإجازات الرسمية | Time Off Count | `associated_leaves_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_associated_leaves_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| موارد العمل | Work Resources count | `work_resources_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_work_resources_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| المواد والمعدات | Material Resources Count | `material_resources_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_material_resources_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | اختياري | مطعم الريف اليمني | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Reference Calendar | Reference Calendar | `reference_calendar_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «فترة عمل المَورِد» (resource.calendar) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   | Reference working hours used to compute the full-time equivalent. |
| Work Time Rate | Work Time Rate | `work_time_rate` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_work_time_rate) ويُحفظ | لا يُدخل (للعرض فقط) |   | Work time rate versus the full time working schedule: above 100 % when working more than the full time. |
| Calendar Type | Calendar Type | `calendar_type` | قائمة اختيارات ثابتة | إلزامي | Fixed | الخيارات: Fixed، Variable، Undefined | يُختار من القائمة المنسدلة |   | - Fixed: a weekly attendance pattern that repeats identically every week.     - Variable: attendances set on specific dates rather than a repeating weekly pattern, such as a one-off schedule or a multi-week rotation.     - Undefined: no predefined slots at all |
| Hours per Week | Hours per Week | `hours_per_week` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_hours_per_week) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |   |  |
| Average Hour per Day | Average Hour per Day | `hours_per_day` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_hours_per_day) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |   | متوسط عدد الساعات التي ينبغي أن يعملها هذا المَورِد في اليوم بهذا التقويم. |
| Days per Week | Days per Week | `days_per_week` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_days_per_week) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |   |  |
| Accrual Plan | Accrual Plan | `leave_accrual_plan_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «خطة الاستحقاق» (hr.leave.accrual.plan) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Working Time | Working Time | `attendance_ids` | جدول أسطر تابعة | اختياري |  | من «resource.calendar.attendance» (resource.calendar.attendance)؛ يُحسب آلياً (_compute_attendance_ids) ويُحفظ | «إضافة سطر» داخل الجدول |  يظهر بشرط |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط | إذا تم تحويل قيمة الحقل النشط إلى خطأ، يمكنك إخفاء وقت العمل دون إزالته. |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إنشاء نسخة وتعديلها للموظف الحالي | إجراء برمجي `action_duplicate_and_apply_to_employee` | دائماً | نعم: سيؤدي هذا إلى إنشاء نسخة جديدة من جدول ساعات العمل وإسنادها تلقائيًا إلى الموظف  | زر «إنشاء نسخة وتعديلها للموظف الحالي»: يطبق الإعدادات. | Duplicates the current calendar and automatically assigns the new duplicate to the employee passed via context from the employee form view navigation. (`hr/models/resource_calendar.py`) |
| light_mode | إجراء برمجي `action_open_public_holidays` | دائماً | لا | يفتح شاشة مرتبطة. |  (`hr_holidays/models/resource_calendar.py`) |
| travel | يفتح شاشة `103` | بحسب حالة السجل | لا | يفتح شاشة «إجازة المَورِد». |  |
| settings_applications | يفتح شاشة `101` | بحسب حالة السجل | لا | يفتح شاشة «الموارد». |  |
| person | إجراء برمجي `action_view_employees` | دائماً | لا | يعرض السجلات المرتبطة. |  (`hr/models/resource_calendar.py`) |
| settings_applications | يفتح شاشة `100` | دائماً | لا | يفتح شاشة «Material Resources». |  |

#### البحث والفلاتر

- **يُبحث في:** وقت العمل
- **فلاتر جاهزة:** مؤرشف، جداول العمل الجزئي
- **تجميع حسب:** 

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_company_id` في `hr/models/resource_calendar.py`
- تحقق برمجي `_verify_hours` في `resource/models/resource_calendar.py`

<a id="s285"></a>

### 5.45 الأقسام — Sections

- **المسار:** الموظفون / التهيئة / السيرة الذاتية / الأقسام
- **Path:** Employees / Configuration / Resume / Sections
- **البيانات:** نوع بند السيرة الذاتية (`hr.resume.line.type`، الجدول `hr_resume_line_type`)
- **عدد السجلات في نسخة الاختبار:** 3
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «نوع بند السيرة الذاتية».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)

![الأقسام: قائمة السجلات](images/m285_1.jpg)

*الصورة: الأقسام — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | الاسم | عمود | نص قصير |
| 6 | الدورة؟ | عمود | نعم / لا (مربع اختيار) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Course | Course | `is_course` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Sequence | Sequence | `sequence` | رقم صحيح | اختياري | 10 |  | يُكتب رقماً |   |  |
| Sections Properties | Sections Properties | `resume_line_type_properties_definition` | تعريف خصائص | اختياري |  |  |  |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name

<a id="s207"></a>

### 5.46 أسباب ترك العمل — Departure Reasons

- **المسار:** الموظفون / التهيئة / الموظف / أسباب ترك العمل
- **Path:** Employees / Configuration / Employee / Departure Reasons
- **البيانات:** سبب المغادرة (`hr.departure.reason`، الجدول `hr_departure_reason`)
- **عدد السجلات في نسخة الاختبار:** 4
- **طرق العرض:** list
- **الهدف:** عرض وإدارة سجلات «سبب المغادرة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('country_code', 'in', user.env.companies.mapped('country_code') + [False])]` فقط

![أسباب ترك العمل: قائمة السجلات](images/m207_1.jpg)

*الصورة: أسباب ترك العمل — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | السبب | عمود | نص قصير |

#### أعمدة القائمة

| العمود | Column | الاسم التقني | النوع | مصدر البيانات | الوظيفة |
|---|---|---|---|---|---|
| Sequence | Sequence | `sequence` | رقم صحيح |  |  |
| Reason | Reason | `name` | نص قصير |  |  |
| Country Code | Country Code | `country_code` | نص قصير | منقول آلياً من country_id.code | كود الدولة حسب المعيار الدولي أيزو المكون من حرفين. يمكنك استخدام هذا الحقل لإجراء بحث سريع. |

#### البحث والفلاتر

- **يُبحث في:** Reason

<a id="s286"></a>

### 5.47 أنواع المهارات — Skill Types

- **المسار:** الموظفون / التهيئة / الموظف / أنواع المهارات
- **Path:** Employees / Configuration / Employee / Skill Types
- **البيانات:** نوع المهارة (`hr.skill.type`، الجدول `hr_skill_type`)
- **عدد السجلات في نسخة الاختبار:** 2
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «نوع المهارة».
- **من يرى الشاشة في القائمة:** الموظفون / المسؤول: إدارة كافة الموظفين
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)

![أنواع المهارات: قائمة السجلات](images/m286_1.jpg)

*الصورة: أنواع المهارات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | أنواع المهارات | عمود | نص قصير؛ يُحسب آلياً (_compute_display_name) ولا يُحفظ |
| 6 | اللون | عمود | رقم صحيح |
| 7 | المهارات | عمود | جدول أسطر تابعة؛ من «المهارة» (hr.skill) |
| 8 | المستويات | عمود | جدول أسطر تابعة؛ من «مستوى المهارة» (hr.skill.level) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| ID | ID | `id` | رقم صحيح | اختياري |  |  | يُكتب رقماً |  يظهر بشرط |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Color | Color | `color` | رقم صحيح | اختياري | 10 |  | يُكتب رقماً |   |  |
| Certification | Certification | `is_certification` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | إذا تم تحديد الخانة، سيتحول نوع المهارة إلى نوع شهادة |
| Skills | Skills | `skill_ids` | جدول أسطر تابعة | اختياري |  | من «المهارة» (hr.skill) | «إضافة سطر» داخل الجدول |   |  |
| Levels | Levels | `skill_level_ids` | جدول أسطر تابعة | اختياري |  | من «مستوى المهارة» (hr.skill.level) | «إضافة سطر» داخل الجدول |   |  |

<!--/detail-->
**أسطر «Skills»** (المهارة): Sequence (رقم صحيح)، Name (نص قصير)

**أسطر «Levels»** (مستوى المهارة): Name (نص قصير)، level_progress (رقم صحيح)، default_level (نعم / لا (مربع اختيار))، technical_is_new_default (نعم / لا (مربع اختيار))

#### البحث والفلاتر

- **يُبحث في:** أنواع المهارات، Skills، Levels، Active
- **فلاتر جاهزة:** مؤرشف

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_no_null_skill_or_skill_level` في `hr_skills/models/hr_skill_type.py`

<a id="s205"></a>

### 5.48 أنواع الموظفين — Employee Types

- **المسار:** الموظفون / التهيئة / الموظف / أنواع الموظفين
- **Path:** Employees / Configuration / Employee / Employee Types
- **البيانات:** نوع الموظف (`hr.employee.type`، الجدول `hr_employee_type`)
- **عدد السجلات في نسخة الاختبار:** 8
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** إنشاء نوع موظف جديد
- **من يرى الشاشة في القائمة:** الموظفون / المسؤول: إدارة كافة الموظفين
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ قيد على كل المستخدمين: السجلات التي تحقق `['\|', ('country_id', '=', False), ('country_id', 'in', user.env.companies.country_id.ids)` فقط

![أنواع الموظفين: قائمة السجلات](images/m205_1.jpg)

*الصورة: أنواع الموظفين — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | الاسم | عمود | نص قصير |
| 6 | الدولة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «res.country» (res.country) |
| 7 | الموظفون | عمود | رقم صحيح؛ يُحسب آلياً (_compute_employee_count) ولا يُحفظ |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Code | Code | `code` | نص قصير | اختياري |  | يُحسب آلياً (_compute_code) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Country | Country | `country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_country_id` في `hr/models/hr_employee_type.py`

<a id="s204"></a>

### 5.49 التعيين وإنهاء الخدمة — Offboarding

- **المسار:** الموظفون / التهيئة / الموظف / التعيين وإنهاء الخدمة
- **Path:** Employees / Configuration / Employee / Onboarding / Offboarding
- **البيانات:** خطة النشاط (`mail.activity.plan`، الجدول `mail_activity_plan`)
- **عدد السجلات في نسخة الاختبار:** 2
- **طرق العرض:** list,kanban,form
- **الهدف (من نص المساعدة في الشاشة):** إنشاء خطة نشاط                                                         تُستخدَم خطط الأنشطة لإسناد قائمة من الأنشطة ببضع نقرات فقط                     (مثال: "التهيئة للعمل"، "التهيئة للمغادرة"، ...)
- **تعرض فقط:** السجلات التي تحقق الشرط `[('res_model', '=', 'hr.employee'), '\|', ('company_id', 'in', allowed_company_ids), ('company_id', '=', False)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المدير (ع)؛ الموظفون / المدير (تإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الموظفون / الأقسام

![التعيين وإنهاء الخدمة: قائمة السجلات](images/m204_1.jpg)

*الصورة: التعيين وإنهاء الخدمة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | القسم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «القسم» (hr.department)؛ يُحسب آلياً (_compute_department_id) ويُحفظ |
| 6 | عدد الخطوات | عمود | رقم صحيح؛ يُحسب آلياً (_compute_steps_count) ولا يُحفظ |

![التعيين وإنهاء الخدمة: السجل](images/m204_2.jpg)

*الصورة: التعيين وإنهاء الخدمة — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | أنشطة لإنشائها | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 2 | Name | حقل | نص قصير، إلزامي |
| 3 | Model | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: أمر التحضير، أمر التفكيك، أمر العمل، أمر شراء، إجراء الخادم، إجراء مجدول، استخدام مركز العمل، الإجازات، الحركة المخزنية، الحساب، الحساب البنكي، الدفع …؛ حدد نموذجًا إذا كان النشاط يجب أن يكون محددًا لنموذج وغير متاح عند إدارة الأنشطة الخاصة بنماذج أخرى. |
| 4 | Company | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «الشركة» (res.company) |
| 5 | Activities | حقل | جدول أسطر تابعة، اختياري؛ من «mail.activity.plan.template» (mail.activity.plan.template) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Model | Model | `res_model` | قائمة اختيارات ثابتة | إلزامي |  | الخيارات: أمر التحضير، أمر التفكيك، أمر العمل، أمر شراء، إجراء الخادم، إجراء مجدول، استخدام مركز العمل، الإجازات، الحركة المخزنية، الحساب، الحساب البنكي، الدفع  | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   | حدد نموذجًا إذا كان النشاط يجب أن يكون محددًا لنموذج وغير متاح عند إدارة الأنشطة الخاصة بنماذج أخرى. |
| Department Assignable | Department Assignable | `department_assignable` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_department_assignable) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Department | Department | `department_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department)؛ يُحسب آلياً (_compute_department_id) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Activities | Activities | `template_ids` | جدول أسطر تابعة | اختياري |  | من «mail.activity.plan.template» (mail.activity.plan.template) | «إضافة سطر» داخل الجدول | أنشطة لإنشائها  |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name
- **فلاتر جاهزة:** مؤرشف، النموذج
- **تجميع حسب:** النموذج

#### التحققات ورسائل الخطأ المحتملة

- Check that when the model is updated to a model different from employee, there are no remaining specific values to employee. (`_check_compatibility_with_model`)
- تحقق برمجي `_check_res_model_compatibility_with_templates` في `mail/models/mail_activity_plan.py`

<a id="s206"></a>

### 5.50 مواقع العمل — Work Locations

- **المسار:** الموظفون / التهيئة / الموظف / مواقع العمل
- **Path:** Employees / Configuration / Employee / Work Locations
- **البيانات:** مكان العمل (`hr.work.location`، الجدول `hr_work_location`)
- **عدد السجلات في نسخة الاختبار:** 3
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** أنشئ موقع عمل جديد
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المدير (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ المشتريات / الطلبات / الموردون

![مواقع العمل: قائمة السجلات](images/m206_1.jpg)

*الصورة: مواقع العمل — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | مكان العمل | عمود | نص قصير |
| 5 | عنوان العمل | عمود | اختيار سجل واحد من شاشة أخرى؛ من «جهة الاتصال» (res.partner) |

![مواقع العمل: السجل](images/m206_2.jpg)

*الصورة: مواقع العمل — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Work Location | حقل | نص قصير، إلزامي |
| 2 | Location Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: المنزل، المكتب، غير ذلك |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Work Location | Work Location | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Work Address | Work Address | `address_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط | مطعم الريف اليمني | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Location Type | Location Type | `location_type` | قائمة اختيارات ثابتة | إلزامي | المكتب | الخيارات: المنزل، المكتب، غير ذلك | يُختار من القائمة المنسدلة |   |  |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | مطعم الريف اليمني | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Work Location

<a id="s208"></a>

### 5.51 وسوم الموظفين — Tags

- **المسار:** الموظفون / التهيئة / الموظف / وسوم الموظفين
- **Path:** Employees / Configuration / Employee / Tags
- **البيانات:** فئة الموظف (`hr.employee.category`، الجدول `hr_employee_category`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** لم يتم العثور على وسوم! فلننشئها                                             استخدم الوسوم لوضع موظفيك في فئات.
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)

![وسوم الموظفين: قائمة السجلات](images/m208_1.jpg)

*الصورة: وسوم الموظفين — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اسم علامة التصنيف | عمود | نص قصير |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Tag Name | Tag Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Tag Name

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `hr_employee_category_name_uniq`: Tag name already exists!

<a id="s433"></a>

### 5.52 بنود تقييم الأداء

- **المسار:** الموظفون / التهيئة / بنود تقييم الأداء
- **Path:** Employees / Configuration / بنود تقييم الأداء
- **البيانات:** بند تقييم الأداء (`gs.hr.appraisal.criterion`، الجدول `gs_hr_appraisal_criterion`)
- **عدد السجلات في نسخة الاختبار:** 6
- **طرق العرض:** list
- **الهدف:** عرض وإدارة سجلات «بند تقييم الأداء».
- **من يرى الشاشة في القائمة:** الموظفون / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (ع)؛ الموظفون / المدير (عتإح)

![بنود تقييم الأداء: قائمة السجلات](images/m433_1.jpg)

*الصورة: بنود تقييم الأداء — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | البند | عمود | نص قصير |
| 6 | الوزن % | عمود | رقم عشري |
| 7 | Active | عمود | نعم / لا (مربع اختيار) |

#### أعمدة القائمة

| العمود | Column | الاسم التقني | النوع | مصدر البيانات | الوظيفة |
|---|---|---|---|---|---|
| Sequence | Sequence | `sequence` | رقم صحيح |  |  |
| البند |  | `name` | نص قصير |  |  |
| الوزن % |  | `weight` | رقم عشري |  |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) |  |  |

#### البحث والفلاتر

- **يُبحث في:** البند

<a id="s434"></a>

### 5.53 لائحة المخالفات

- **المسار:** الموظفون / التهيئة / لائحة المخالفات
- **Path:** Employees / Configuration / لائحة المخالفات
- **البيانات:** نوع مخالفة (`gs.hr.violation.type`، الجدول `gs_hr_violation_type`)
- **عدد السجلات في نسخة الاختبار:** 6
- **طرق العرض:** list
- **الهدف:** عرض وإدارة سجلات «نوع مخالفة».
- **من يرى الشاشة في القائمة:** الموظفون / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (ع)؛ الموظفون / المدير (عتإح)

![لائحة المخالفات: قائمة السجلات](images/m434_1.jpg)

*الصورة: لائحة المخالفات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | المخالفة | عمود | نص قصير |
| 6 | الجزاء | عمود | قائمة اختيارات ثابتة؛ الخيارات: إنذار، خصم مبلغ، خصم أيام |
| 7 | مقدار الجزاء | عمود | رقم عشري؛ المبلغ أو عدد الأيام |

#### أعمدة القائمة

| العمود | Column | الاسم التقني | النوع | مصدر البيانات | الوظيفة |
|---|---|---|---|---|---|
| Sequence | Sequence | `sequence` | رقم صحيح |  |  |
| المخالفة |  | `name` | نص قصير |  |  |
| الجزاء |  | `penalty_kind` | قائمة اختيارات ثابتة | الخيارات: إنذار، خصم مبلغ، خصم أيام |  |
| مقدار الجزاء |  | `penalty_value` | رقم عشري |  | المبلغ أو عدد الأيام |

#### البحث والفلاتر

- **يُبحث في:** المخالفة


## الموظفون / دليل الموظفين

<a id="s199"></a>

### 5.54 دليل الموظفين — Directory

- **المسار:** الموظفون / دليل الموظفين
- **Path:** Employees / Directory
- **البيانات:** موظف في القطاع العام (`hr.employee.public`، الجدول `hr_employee_public`)
- **عدد السجلات في نسخة الاختبار:** 4
- **طرق العرض:** kanban,list,form
- **الهدف (من نص المساعدة في الشاشة):** إنشاء موظف                                        استعراض كافة البيانات والمعلومات الخاصة بالموظفين
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)
- **شاشات مرتبطة:** المشتريات / الطلبات / الموردون؛ الموظفون / الأقسام؛ الموظفون / التدريب والتأهيل / حضور الدورات التدريبية؛ الموظفون / التهيئة / التوظيف / المسميات الوظيفية؛ الموظفون / التهيئة / الموظف / مواقع العمل؛ الموظفون / دليل الموظفين؛ الموظفون / شؤون الموظفين

![دليل الموظفين: قائمة السجلات](images/m199_1.jpg)

*الصورة: دليل الموظفين — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | بطاقة سجل | بطاقة | بطاقة سجل: الضغط عليها يفتح السجل. |

![دليل الموظفين: السجل](images/m199_2.jpg)

*الصورة: دليل الموظفين — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | 0س ساعات العمل الشهرية | زر إحصائي | يفتح شاشة مرتبطة. |
| 2 | 0/0 الأيام إجازة | زر إحصائي | يفتح شاشة «أيام إجازتي». |
| 3 | العمل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | السيرة الذاتية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | الشهادات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | Hr Icon Display | حقل | قائمة اختيارات ثابتة، اختياري؛ يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولكن في إجازة |
| 7 | Image | حقل | ملف أو صورة، اختياري؛ منقول آلياً من employee_id.image_1920 |
| 8 | Name | حقل | نص قصير، اختياري |
| 9 | Work Phone | حقل | نص قصير، اختياري |
| 10 | Mobile Phone | حقل | نص قصير، اختياري |
| 11 | Address | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «جهة الاتصال» (res.partner) |
| 12 | Work Location | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «مكان العمل» (hr.work.location) |
| 13 | Direct subordinates | حقل | جدول أسطر تابعة، اختياري؛ من «موظف في القطاع العام» (hr.employee.public) |

![دليل الموظفين: السجل — تبويب «السيرة الذاتية»](images/m199_2_1.jpg)

*الصورة: دليل الموظفين — السجل — تبويب «السيرة الذاتية»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | 0س ساعات العمل الشهرية | زر إحصائي | يفتح شاشة مرتبطة. |
| 2 | 0/0 الأيام إجازة | زر إحصائي | يفتح شاشة «أيام إجازتي». |
| 3 | العمل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | السيرة الذاتية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | الشهادات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | Hr Icon Display | حقل | قائمة اختيارات ثابتة، اختياري؛ يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولكن في إجازة |
| 7 | Image | حقل | ملف أو صورة، اختياري؛ منقول آلياً من employee_id.image_1920 |
| 8 | Name | حقل | نص قصير، اختياري |
| 9 | Work Phone | حقل | نص قصير، اختياري |
| 10 | Mobile Phone | حقل | نص قصير، اختياري |
| 11 | Current Employee Skill | حقل | جدول أسطر تابعة، اختياري؛ من «مستوى المهارة المطلوب للموظف» (hr.employee.skill)؛ منقول آلياً من employee_id.current_employee_skill_ids |

![دليل الموظفين: السجل — تبويب «الشهادات»](images/m199_2_2.jpg)

*الصورة: دليل الموظفين — السجل — تبويب «الشهادات»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | 0س ساعات العمل الشهرية | زر إحصائي | يفتح شاشة مرتبطة. |
| 2 | 0/0 الأيام إجازة | زر إحصائي | يفتح شاشة «أيام إجازتي». |
| 3 | العمل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | السيرة الذاتية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | الشهادات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | Hr Icon Display | حقل | قائمة اختيارات ثابتة، اختياري؛ يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولكن في إجازة |
| 7 | Image | حقل | ملف أو صورة، اختياري؛ منقول آلياً من employee_id.image_1920 |
| 8 | Name | حقل | نص قصير، اختياري |
| 9 | Work Phone | حقل | نص قصير، اختياري |
| 10 | Mobile Phone | حقل | نص قصير، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Hours Last Month | Hours Last Month | `hours_last_month` | رقم عشري | اختياري |  | منقول آلياً من employee_id.hours_last_month | لا يُدخل (للعرض فقط) |   |  |
| Hours Last Month Overtime | Hours Last Month Overtime | `hours_last_month_overtime` | رقم عشري | اختياري |  | منقول آلياً من employee_id.hours_last_month_overtime | لا يُدخل (للعرض فقط) |   |  |
| Able to see Remaining Time Off | Able to see Remaining Time Off | `show_leaves` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_show_leaves) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Allocation Remaining Display | Allocation Remaining Display | `allocation_remaining_display` | نص قصير | اختياري |  | منقول آلياً من employee_id.allocation_remaining_display | لا يُدخل (للعرض فقط) |   |  |
| Allocation Display | Allocation Display | `allocation_display` | نص قصير | اختياري |  | يُحسب آلياً (_compute_allocation_display) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Hr Icon Display | Hr Icon Display | `hr_icon_display` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولك | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Image | Image | `image_1920` | ملف أو صورة | اختياري |  | منقول آلياً من employee_id.image_1920 | لا يُدخل (للعرض فقط) |   |  |
| Show Hr Icon Display | Show Hr Icon Display | `show_hr_icon_display` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_presence_icon) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| البريد الإلكتروني للعمل | Work Email | `work_email` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Work Phone Sanitized | Work Phone Sanitized | `work_phone_sanitized` | نص قصير | اختياري |  | منقول آلياً من employee_id.work_phone_sanitized | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Work Phone Formatted | Work Phone Formatted | `work_phone_formatted` | نص قصير | اختياري |  | منقول آلياً من employee_id.work_phone_formatted | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| هاتف العمل | Work Phone | `work_phone` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Mobile Phone Sanitized | Mobile Phone Sanitized | `mobile_phone_sanitized` | نص قصير | اختياري |  | منقول آلياً من employee_id.mobile_phone_sanitized | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Mobile Phone Formatted | Mobile Phone Formatted | `mobile_phone_formatted` | نص قصير | اختياري |  | منقول آلياً من employee_id.mobile_phone_formatted | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| الهاتف المحمول للعمل | Mobile Phone | `mobile_phone` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Department | Department | `department_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / عمل  |  |
| المسمى الوظيفي | Job Title | `job_title` | نص قصير | اختياري |  |  | يُكتب باليد | العمل / عمل  |  |
| المسمى الوظيفي | Job | `job_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المسمى الوظيفي» (hr.job) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / عمل يظهر بشرط |  |
| Manager | Manager | `parent_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «موظف في القطاع العام» (hr.employee.public) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / عمل  |  |
| Address | Address | `address_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Work Location | Work Location | `work_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Direct subordinates | Direct subordinates | `child_ids` | جدول أسطر تابعة | اختياري |  | من «موظف في القطاع العام» (hr.employee.public) | «إضافة سطر» داخل الجدول | العمل  |  |
| Resume lines | Resume lines | `resume_line_ids` | جدول أسطر تابعة | اختياري |  | من «بند السيرة الذاتية لموظف» (hr.resume.line) | «إضافة سطر» داخل الجدول | السيرة الذاتية  |  |
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | السيرة الذاتية يظهر بشرط |  |
| Current Employee Skill | Current Employee Skill | `current_employee_skill_ids` | جدول أسطر تابعة | اختياري |  | من «مستوى المهارة المطلوب للموظف» (hr.employee.skill)؛ منقول آلياً من employee_id.current_employee_skill_ids | لا يُدخل (للعرض فقط) | السيرة الذاتية  |  |
| Certification | Certification | `certification_ids` | جدول أسطر تابعة | اختياري |  | من «مستوى المهارة المطلوب للموظف» (hr.employee.skill)؛ منقول آلياً من employee_id.certification_ids | لا يُدخل (للعرض فقط) | الشهادات يظهر بشرط |  |
| Display Attendances | Display Attendances | `display_attendances` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من employee_id.display_attendances | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Is User | Is User | `is_user` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_user) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط |  |
| Subordinates | Subordinates | `subordinate_ids` | جدول أسطر تابعة | اختياري |  | من «الموظف» (hr.employee)؛ منقول آلياً من employee_id.subordinate_ids | لا يُدخل (للعرض فقط) |  يظهر بشرط | المرؤوسون المباشرون وغير المباشرين |

<!--/detail-->
**أسطر «Direct subordinates»** (موظف في القطاع العام): Name (نص قصير)

**أسطر «Resume lines»** (بند السيرة الذاتية لموظف): line_type_id (اختيار سجل واحد من شاشة أخرى)، Name (نص قصير)، description (نص منسق)، date_start (تاريخ)، date_end (تاريخ)، is_course (نعم / لا (مربع اختيار))، duration (رقم صحيح)، external_url (نص قصير)

**أسطر «Current Employee Skill»** (مستوى المهارة المطلوب للموظف): skill_type_id (اختيار سجل واحد من شاشة أخرى)، skill_id (اختيار سجل واحد من شاشة أخرى)، skill_level_id (اختيار سجل واحد من شاشة أخرى)، level_progress (رقم صحيح)، valid_to (تاريخ)، من (تاريخ)

**أسطر «Certification»** (مستوى المهارة المطلوب للموظف): skill_type_id (اختيار سجل واحد من شاشة أخرى)، skill_id (اختيار سجل واحد من شاشة أخرى)، skill_level_id (اختيار سجل واحد من شاشة أخرى)، level_progress (رقم صحيح)، valid_to (تاريخ)، من (تاريخ)

**أسطر «Subordinates»** (الموظف): Name (نص قصير)، date_start (تاريخ)، date_end (تاريخ)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| schedule | إجراء برمجي `action_open_last_month_attendances` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`hr_attendance/models/hr_employee_public.py`) |
| calendar_today | إجراء برمجي `action_open_time_off_calendar` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. | Open the time off calendar filtered on this employee. (`hr_holidays/models/hr_employee_public.py`) |
| calendar_today | يفتح شاشة `681` | بحسب حالة السجل | لا | يفتح شاشة «أيام إجازتي». |  |

#### البحث والفلاتر

- **يُبحث في:** الموظفون، Company، Department، المدير، Job Title، Job، Skills
- **فلاتر جاهزة:** مؤرشف، المدير، القسم، الوظيفة، الشركة
- **تجميع حسب:** المدير، القسم، الوظيفة، الشركة


## الموظفون / شؤون الموظفين

<a id="s198"></a>

### 5.55 شؤون الموظفين — Management

- **المسار:** الموظفون / شؤون الموظفين
- **Path:** Employees / Management
- **البيانات:** الموظف (`hr.employee`، الجدول `hr_employee`)
- **عدد السجلات في نسخة الاختبار:** 4
- **طرق العرض:** kanban,list,form,activity,graph,pivot
- **الهدف (من نص المساعدة في الشاشة):** إنشاء موظف                                        استعراض كافة البيانات والمعلومات الخاصة بالموظفين
- **تعرض فقط:** السجلات التي تحقق الشرط `[('company_id', 'in', allowed_company_ids)]`
- **من يرى الشاشة في القائمة:** الموظفون / المسؤول: إدارة كافة الموظفين
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ GOLDEN ERP: مدير الشركة (عتإ)؛ GOLDEN ERP: مدير الفرع (ع)؛ GOLDEN ERP: مدير الموارد البشرية (عتإ)؛ GOLDEN ERP: مراقب ومراجع (ع)؛ GOLDEN ERP: مسؤول الموارد البشرية (عتإ)؛ المنصب / المدير (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط؛ قيد على كل المستخدمين: السجلات التي تحقق `user.gs_scope_domain('hr.employee')` فقط
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / المورد / جداول الدوام؛ الصلاحيات / الأدوار؛ الفوترة / التهيئة / المحاسبة / العملات؛ المشتريات / الطلبات / الموردون؛ الموظفون / الأقسام؛ الموظفون / التدريب والتأهيل / حضور الدورات التدريبية؛ الموظفون / التدريب والتقييم / تقييم الأداء؛ الموظفون / التهيئة / التوظيف / المسميات الوظيفية

![شؤون الموظفين: قائمة السجلات](images/m198_1.jpg)

*الصورة: شؤون الموظفين — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر |  |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | بطاقة سجل | بطاقة | بطاقة سجل: الضغط عليها يفتح السجل. |

![شؤون الموظفين: السجل](images/m198_2.jpg)

*الصورة: شؤون الموظفين — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | 31‏/12‏/2026 | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 2 | Not defined Time Off | زر إحصائي | ينفذ `action_time_off_dashboard`. |
| 3 | 0 ساعة في Dec | زر إحصائي | يفتح شاشة مرتبطة. |
| 4 | السجل 1 | زر إحصائي | يفتح شاشة مرتبطة. |
| 5 | الرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | العمل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 7 | السيرة الذاتية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 8 | شخصي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 9 | الإعدادات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 10 | البدلات والرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 11 | البيانات الوظيفية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 12 | المؤهلات والخبرات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 13 | الوثائق | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 14 | العهد والمخالفات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 15 | التدريب والتقييم | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 16 | صلاحيات الكاشير | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 17 | Hr Icon Display | حقل | قائمة اختيارات ثابتة، اختياري؛ يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولكن في إجازة |
| 18 | Image | حقل | ملف أو صورة، اختياري |
| 19 | رقم الموظف | حقل | نص قصير، اختياري |
| 20 | حالة الموظف | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: على رأس العمل، موقوف عن العمل، منتهي الخدمة |
| 21 | Employee Name | حقل | نص قصير، اختياري؛ منقول آلياً من resource_id.name |
| 22 | Work Phone | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_work_contact_details) ويُحفظ |
| 23 | Work Mobile | حقل | نص قصير، اختياري |
| 24 | Tags | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «فئة الموظف» (hr.employee.category) |
| 25 | Properties | حقل | خصائص إضافية، اختياري؛ يُحسب آلياً (_compute) ويُحفظ |
| 26 | Contract Template | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «عقد الموظف» (hr.version) |
| 27 | Wage | حقل | مبلغ مالي، اختياري؛ منقول آلياً من version_id.wage؛ إجمالي المرتب الشهري للموظف. |
| 28 | Salary Structure Type | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «نوع هيكل الراتب» (hr.payroll.structure.type)؛ منقول آلياً من version_id.structure_type_id |
| 29 | Working Hours | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «فترة عمل المَورِد» (resource.calendar)؛ منقول آلياً من version_id.resource_calendar_id |
| 30 | حسب الحضور? | حقل | نعم / لا (مربع اختيار)، اختياري؛ منقول آلياً من version_id.attendance_based؛ When enabled, payslips are computed from badge records rather than the employee's work schedule. Time off is always accounted for. |

![شؤون الموظفين: السجل — تبويب «العمل»](images/m198_2_1.jpg)

*الصورة: شؤون الموظفين — السجل — تبويب «العمل»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | 31‏/12‏/2026 | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 2 | Not defined Time Off | زر إحصائي | ينفذ `action_time_off_dashboard`. |
| 3 | 0 ساعة في Dec | زر إحصائي | يفتح شاشة مرتبطة. |
| 4 | السجل 1 | زر إحصائي | يفتح شاشة مرتبطة. |
| 5 | الرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | العمل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 7 | السيرة الذاتية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 8 | شخصي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 9 | الإعدادات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 10 | البدلات والرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 11 | البيانات الوظيفية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 12 | المؤهلات والخبرات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 13 | الوثائق | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 14 | العهد والمخالفات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 15 | التدريب والتقييم | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 16 | صلاحيات الكاشير | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 17 | Hr Icon Display | حقل | قائمة اختيارات ثابتة، اختياري؛ يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولكن في إجازة |
| 18 | Image | حقل | ملف أو صورة، اختياري |
| 19 | رقم الموظف | حقل | نص قصير، اختياري |
| 20 | حالة الموظف | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: على رأس العمل، موقوف عن العمل، منتهي الخدمة |
| 21 | Employee Name | حقل | نص قصير، اختياري؛ منقول آلياً من resource_id.name |
| 22 | Work Phone | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_work_contact_details) ويُحفظ |
| 23 | Work Mobile | حقل | نص قصير، اختياري |
| 24 | Tags | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «فئة الموظف» (hr.employee.category) |
| 25 | Properties | حقل | خصائص إضافية، اختياري؛ يُحسب آلياً (_compute) ويُحفظ |
| 26 | Work Location | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «مكان العمل» (hr.work.location)؛ منقول آلياً من version_id.work_location_id |
| 27 | Direct subordinates | حقل | جدول أسطر تابعة، اختياري؛ من «الموظف» (hr.employee) |

![شؤون الموظفين: السجل — تبويب «السيرة الذاتية»](images/m198_2_2.jpg)

*الصورة: شؤون الموظفين — السجل — تبويب «السيرة الذاتية»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | 31‏/12‏/2026 | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 2 | Not defined Time Off | زر إحصائي | ينفذ `action_time_off_dashboard`. |
| 3 | 0 ساعة في Dec | زر إحصائي | يفتح شاشة مرتبطة. |
| 4 | السجل 1 | زر إحصائي | يفتح شاشة مرتبطة. |
| 5 | الرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | العمل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 7 | السيرة الذاتية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 8 | شخصي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 9 | الإعدادات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 10 | البدلات والرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 11 | البيانات الوظيفية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 12 | المؤهلات والخبرات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 13 | الوثائق | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 14 | العهد والمخالفات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 15 | التدريب والتقييم | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 16 | صلاحيات الكاشير | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 17 | Hr Icon Display | حقل | قائمة اختيارات ثابتة، اختياري؛ يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولكن في إجازة |
| 18 | Image | حقل | ملف أو صورة، اختياري |
| 19 | رقم الموظف | حقل | نص قصير، اختياري |
| 20 | حالة الموظف | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: على رأس العمل، موقوف عن العمل، منتهي الخدمة |
| 21 | Employee Name | حقل | نص قصير، اختياري؛ منقول آلياً من resource_id.name |
| 22 | Work Phone | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_work_contact_details) ويُحفظ |
| 23 | Work Mobile | حقل | نص قصير، اختياري |
| 24 | Tags | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «فئة الموظف» (hr.employee.category) |
| 25 | Properties | حقل | خصائص إضافية، اختياري؛ يُحسب آلياً (_compute) ويُحفظ |
| 26 | Current Employee Skill | حقل | جدول أسطر تابعة، اختياري؛ من «مستوى المهارة المطلوب للموظف» (hr.employee.skill)؛ يُحسب آلياً (_compute_current_employee_skill_ids) ولا يُحفظ |

![شؤون الموظفين: السجل — تبويب «شخصي»](images/m198_2_3.jpg)

*الصورة: شؤون الموظفين — السجل — تبويب «شخصي»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | 31‏/12‏/2026 | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 2 | Not defined Time Off | زر إحصائي | ينفذ `action_time_off_dashboard`. |
| 3 | 0 ساعة في Dec | زر إحصائي | يفتح شاشة مرتبطة. |
| 4 | السجل 1 | زر إحصائي | يفتح شاشة مرتبطة. |
| 5 | الرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | العمل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 7 | السيرة الذاتية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 8 | شخصي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 9 | الإعدادات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 10 | البدلات والرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 11 | البيانات الوظيفية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 12 | المؤهلات والخبرات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 13 | الوثائق | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 14 | العهد والمخالفات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 15 | التدريب والتقييم | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 16 | صلاحيات الكاشير | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 17 | Hr Icon Display | حقل | قائمة اختيارات ثابتة، اختياري؛ يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولكن في إجازة |
| 18 | Image | حقل | ملف أو صورة، اختياري |
| 19 | رقم الموظف | حقل | نص قصير، اختياري |
| 20 | حالة الموظف | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: على رأس العمل، موقوف عن العمل، منتهي الخدمة |
| 21 | Employee Name | حقل | نص قصير، اختياري؛ منقول آلياً من resource_id.name |
| 22 | Work Phone | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_work_contact_details) ويُحفظ |
| 23 | Work Mobile | حقل | نص قصير، اختياري |
| 24 | Tags | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «فئة الموظف» (hr.employee.category) |
| 25 | Properties | حقل | خصائص إضافية، اختياري؛ يُحسب آلياً (_compute) ويُحفظ |
| 26 | Private Phone | حقل | نص قصير، اختياري |
| 27 | Bank Accounts | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «res.partner.bank» (res.partner.bank)؛ حسابات الموظفين البنكية لدفع الرواتب من خلالها |
| 28 | Legal Name | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_legal_name) ويُحفظ؛ الاسم الرسمي للموظف كما هو وارد في الوثائق الحكومية أو المستندات القانونية. |
| 29 | Work Permit | حقل | ملف أو صورة، اختياري |

![شؤون الموظفين: السجل — تبويب «الإعدادات»](images/m198_2_4.jpg)

*الصورة: شؤون الموظفين — السجل — تبويب «الإعدادات»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | 31‏/12‏/2026 | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 2 | Not defined Time Off | زر إحصائي | ينفذ `action_time_off_dashboard`. |
| 3 | 0 ساعة في Dec | زر إحصائي | يفتح شاشة مرتبطة. |
| 4 | السجل 1 | زر إحصائي | يفتح شاشة مرتبطة. |
| 5 | الرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | العمل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 7 | السيرة الذاتية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 8 | شخصي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 9 | الإعدادات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 10 | البدلات والرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 11 | البيانات الوظيفية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 12 | المؤهلات والخبرات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 13 | الوثائق | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 14 | العهد والمخالفات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 15 | التدريب والتقييم | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 16 | صلاحيات الكاشير | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 17 | Hr Icon Display | حقل | قائمة اختيارات ثابتة، اختياري؛ يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولكن في إجازة |
| 18 | Image | حقل | ملف أو صورة، اختياري |
| 19 | رقم الموظف | حقل | نص قصير، اختياري |
| 20 | حالة الموظف | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: على رأس العمل، موقوف عن العمل، منتهي الخدمة |
| 21 | Employee Name | حقل | نص قصير، اختياري؛ منقول آلياً من resource_id.name |
| 22 | Work Phone | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_work_contact_details) ويُحفظ |
| 23 | Work Mobile | حقل | نص قصير، اختياري |
| 24 | Tags | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «فئة الموظف» (hr.employee.category) |
| 25 | Properties | حقل | خصائص إضافية، اختياري؛ يُحسب آلياً (_compute) ويُحفظ |
| 26 | User | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «المستخدم» (res.users)؛ منقول آلياً من resource_id.user_id؛ اسم المستخدم المرتبط بالمورد لإدارة وصوله. |
| 27 | Timezone | حقل | قائمة اختيارات ثابتة، إلزامي؛ منقول آلياً من version_id.tz؛ الخيارات: Africa/Abidjan، Africa/Accra، Africa/Addis_Ababa، Africa/Algiers، Africa/Asmara، Africa/Bamako، Africa/Bangui، Africa/Banjul، Africa/Bissau، Africa/Blantyre، Africa/Brazzaville، Africa/Bujumbura …؛ This field is used in order to d |
| 28 | HR Responsible | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «المستخدم» (res.users)؛ منقول آلياً من version_id.hr_responsible_id؛ الشخص المسؤول عن تصديق عقود الموظفين. |
| 29 | إنشاء | زر | زر «إنشاء»: ينشئ السجلات آلياً. |
| 30 | قراءة الشارة | زر | زر «قراءة الشارة»: يفتح شاشة مرتبطة. |

![شؤون الموظفين: السجل — تبويب «البدلات والرواتب»](images/m198_2_5.jpg)

*الصورة: شؤون الموظفين — السجل — تبويب «البدلات والرواتب»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | 31‏/12‏/2026 | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 2 | Not defined Time Off | زر إحصائي | ينفذ `action_time_off_dashboard`. |
| 3 | 0 ساعة في Dec | زر إحصائي | يفتح شاشة مرتبطة. |
| 4 | السجل 1 | زر إحصائي | يفتح شاشة مرتبطة. |
| 5 | الرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | العمل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 7 | السيرة الذاتية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 8 | شخصي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 9 | الإعدادات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 10 | البدلات والرواتب | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 11 | البيانات الوظيفية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 12 | المؤهلات والخبرات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 13 | الوثائق | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 14 | العهد والمخالفات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 15 | التدريب والتقييم | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 16 | صلاحيات الكاشير | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 17 | Hr Icon Display | حقل | قائمة اختيارات ثابتة، اختياري؛ يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولكن في إجازة |
| 18 | Image | حقل | ملف أو صورة، اختياري |
| 19 | رقم الموظف | حقل | نص قصير، اختياري |
| 20 | حالة الموظف | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: على رأس العمل، موقوف عن العمل، منتهي الخدمة |
| 21 | Employee Name | حقل | نص قصير، اختياري؛ منقول آلياً من resource_id.name |
| 22 | Work Phone | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_work_contact_details) ويُحفظ |
| 23 | Work Mobile | حقل | نص قصير، اختياري |
| 24 | Tags | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «فئة الموظف» (hr.employee.category) |
| 25 | Properties | حقل | خصائص إضافية، اختياري؛ يُحسب آلياً (_compute) ويُحفظ |
| 26 | بدل سكن | حقل | مبلغ مالي، اختياري |
| 27 | بدل مواصلات | حقل | مبلغ مالي، اختياري |
| 28 | بدل إعاشة | حقل | مبلغ مالي، اختياري |
| 29 | بدلات أخرى | حقل | مبلغ مالي، اختياري |
| 30 | مشترك في التأمينات | حقل | نعم / لا (مربع اختيار)، اختياري |
| 31 | معفى من ضريبة المرتبات | حقل | نعم / لا (مربع اختيار)، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| User Status | User Status | `user_state` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من user_id.state؛ الخيارات: تمت دعوته، تم التأكيد، Inactive | لا يُدخل (للعرض فقط) |   |  |
| Employee Record | Employee Record | `version_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «عقد الموظف» (hr.version)؛ يُحسب آلياً (_compute_version_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Version Revision | Version Revision | `version_revision` | نص قصير | اختياري |  | يُحسب آلياً (_compute_version_revision) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Able to see Remaining Time Off | Able to see Remaining Time Off | `show_leaves` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_show_leaves) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Absent Today | Absent Today | `is_absent` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_leave_status) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Hr Icon Display | Hr Icon Display | `hr_icon_display` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_presence_icon) ولا يُحفظ؛ الخيارات: حاضر، خارج ساعات العمل، غائب، يعمل من المنزل، في المكتب، في موقع عمل آخر، غير محدد، في إجازة، حاضر ولك | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Allocation Remaining Display | Allocation Remaining Display | `allocation_remaining_display` | نص قصير | اختياري |  | يُحسب آلياً (_compute_allocation_remaining_display) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Allocation Display | Allocation Display | `allocation_display` | نص قصير | اختياري |  | يُحسب آلياً (_compute_allocation_remaining_display) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Attendance Status | Attendance Status | `attendance_state` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_attendance_state) ولا يُحفظ؛ الخيارات: تم تسجيل الخروج، تم تسجيل الحضور | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Hours Last Month | Hours Last Month | `hours_last_month` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_hours_last_month) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Display Attendances | Display Attendances | `display_attendances` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_display_attendances) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Hours Last Month Display | Hours Last Month Display | `hours_last_month_display` | نص قصير | اختياري |  | يُحسب آلياً (_compute_hours_last_month) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Related Partners Count | Related Partners Count | `related_partners_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_related_partners_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Employee Records Count | Employee Records Count | `versions_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_versions_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Image | Image | `image_1920` | ملف أو صورة | اختياري |  |  | رفع ملف |   |  |
| Show Hr Icon Display | Show Hr Icon Display | `show_hr_icon_display` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_presence_icon) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| رقم الموظف |  | `gs_code` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |   |  |
| حالة الموظف |  | `gs_status` | قائمة اختيارات ثابتة | إلزامي | على رأس العمل | الخيارات: على رأس العمل، موقوف عن العمل، منتهي الخدمة | يُختار من القائمة المنسدلة |   |  |
| Employee Name | Employee Name | `name` | نص قصير | إلزامي |  | منقول آلياً من resource_id.name | لا يُدخل (للعرض فقط) |   |  |
| البريد الإلكتروني للعمل | Work Email | `work_email` | نص قصير | اختياري |  | يُحسب آلياً (_compute_work_contact_details) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Work Phone Sanitized | Work Phone Sanitized | `work_phone_sanitized` | نص قصير | اختياري |  | يُحسب آلياً (_compute_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Work Phone Formatted | Work Phone Formatted | `work_phone_formatted` | نص قصير | اختياري |  | يُحسب آلياً (_compute_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| هاتف العمل | Work Phone | `work_phone` | نص قصير | اختياري |  | يُحسب آلياً (_compute_work_contact_details) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Mobile Phone Sanitized | Mobile Phone Sanitized | `mobile_phone_sanitized` | نص قصير | اختياري |  | يُحسب آلياً (_compute_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Mobile Phone Formatted | Mobile Phone Formatted | `mobile_phone_formatted` | نص قصير | اختياري |  | يُحسب آلياً (_compute_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| الهاتف المحمول للعمل | Work Mobile | `mobile_phone` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Tags | Tags | `category_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «فئة الموظف» (hr.employee.category) | يُختار واحد أو أكثر من القائمة |   |  |
| Properties | Properties | `employee_properties` | خصائص إضافية | اختياري |  | يُحسب آلياً (_compute) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) | الرواتب يظهر بشرط |  |
| Contract Template | Contract Template | `contract_template_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «عقد الموظف» (hr.version) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | الرواتب  |  |
| نوع الموظف | Employee Type | `employee_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع الموظف» (hr.employee.type)؛ منقول آلياً من version_id.employee_type_id | لا يُدخل (للعرض فقط) | الرواتب  |  |
| تاريخ البدء | Contract Start Date | `contract_date_start` | تاريخ | اختياري |  | منقول آلياً من version_id.contract_date_start | لا يُدخل (للعرض فقط) | الرواتب  |  |
| تاريخ الانتهاء | Contract End Date | `contract_date_end` | تاريخ | اختياري |  | منقول آلياً من version_id.contract_date_end | لا يُدخل (للعرض فقط) | الرواتب يظهر بشرط | تاريخ انتهاء العقد (إذا كان عقدًا محدد المدة). |
| محدد المدة | Fixed Term | `fixed_term` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من version_id.fixed_term | لا يُدخل (للعرض فقط) | الرواتب يظهر بشرط |  |
| Wage | Wage | `wage` | مبلغ مالي | اختياري |  | منقول آلياً من version_id.wage | لا يُدخل (للعرض فقط) | الرواتب  | إجمالي المرتب الشهري للموظف. |
| فئة الأجر | Salary Structure Type | `structure_type_id` | اختيار سجل واحد من شاشة أخرى | اختياري | Employee | من «نوع هيكل الراتب» (hr.payroll.structure.type)؛ منقول آلياً من version_id.structure_type_id | لا يُدخل (للعرض فقط) | الرواتب  |  |
| Working Hours | Working Hours | `resource_calendar_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | 40 hours/week | من «فترة عمل المَورِد» (resource.calendar)؛ منقول آلياً من version_id.resource_calendar_id | لا يُدخل (للعرض فقط) | الرواتب / جدولة  |  |
| Attendance Based | Attendance Based | `attendance_based` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من version_id.attendance_based | لا يُدخل (للعرض فقط) | الرواتب / جدولة  | When enabled, payslips are computed from badge records rather than the employee's work schedule. Time off is always accounted for. |
| Department | Department | `department_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department)؛ منقول آلياً من version_id.department_id | لا يُدخل (للعرض فقط) | العمل / عمل  |  |
| المسمى الوظيفي | Job | `job_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المسمى الوظيفي» (hr.job)؛ منقول آلياً من version_id.job_id | لا يُدخل (للعرض فقط) | العمل / عمل  |  |
| Job Title | Job Title | `job_title` | نص قصير | اختياري |  | منقول آلياً من version_id.job_title | لا يُدخل (للعرض فقط) | العمل / عمل  |  |
| Manager | Manager | `parent_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / عمل  |  |
| Work Address | Work Address | `address_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner)؛ منقول آلياً من version_id.address_id | لا يُدخل (للعرض فقط) | العمل / الموقع يظهر بشرط |  |
| مكان العمل المعتاد | Work Location | `work_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location)؛ منقول آلياً من version_id.work_location_id | لا يُدخل (للعرض فقط) | العمل / الموقع  |  |
| Monday | Monday | `monday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Tuesday | Tuesday | `tuesday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Wednesday | Wednesday | `wednesday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Thursday | Thursday | `thursday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Friday | Friday | `friday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Saturday | Saturday | `saturday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Sunday | Sunday | `sunday_location_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مكان العمل» (hr.work.location) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | العمل / الموقع  |  |
| Additional Note | Additional Note | `additional_note` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | العمل / الملاحظات  |  |
| Direct subordinates | Direct subordinates | `child_ids` | جدول أسطر تابعة | اختياري |  | من «الموظف» (hr.employee) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | العمل  |  |
| Employee | Employee | `employee_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الموظف» (hr.employee)؛ منقول آلياً من version_id.employee_id | لا يُدخل (للعرض فقط) | السيرة الذاتية يظهر بشرط |  |
| Resume lines | Resume lines | `resume_line_ids` | جدول أسطر تابعة | اختياري |  | من «بند السيرة الذاتية لموظف» (hr.resume.line) | «إضافة سطر» داخل الجدول | السيرة الذاتية  |  |
| Current Employee Skill | Current Employee Skill | `current_employee_skill_ids` | جدول أسطر تابعة | اختياري |  | من «مستوى المهارة المطلوب للموظف» (hr.employee.skill)؛ يُحسب آلياً (_compute_current_employee_skill_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) | السيرة الذاتية  |  |
| Certification | Certification | `certification_ids` | جدول أسطر تابعة | اختياري |  | من «مستوى المهارة المطلوب للموظف» (hr.employee.skill)؛ يُحسب آلياً (_compute_certification_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) | الشهادات  |  |
| البريد الإلكتروني | Private Email | `private_email` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / جهة اتصال خاصة  |  |
| Private Phone Sanitized | Private Phone Sanitized | `private_phone_sanitized` | نص قصير | اختياري |  | يُحسب آلياً (_compute_restricted_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة اتصال خاصة يظهر بشرط |  |
| Private Phone Formatted | Private Phone Formatted | `private_phone_formatted` | نص قصير | اختياري |  | يُحسب آلياً (_compute_restricted_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة اتصال خاصة يظهر بشرط |  |
| رقم الهاتف | Private Phone | `private_phone` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / جهة اتصال خاصة  |  |
| Has Multiple Bank Accounts | Has Multiple Bank Accounts | `has_multiple_bank_accounts` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_has_multiple_bank_accounts) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة اتصال خاصة يظهر بشرط |  |
| Is Trusted Bank Account | Is Trusted Bank Account | `is_trusted_bank_account` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_trusted_bank_account) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة اتصال خاصة يظهر بشرط |  |
| Bank Accounts | Bank Accounts | `bank_account_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «res.partner.bank» (res.partner.bank) | يُختار واحد أو أكثر من القائمة | شخصي / جهة اتصال خاصة يظهر بشرط | حسابات الموظفين البنكية لدفع الرواتب من خلالها |
| Legal Name | Legal Name | `legal_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_legal_name) ويُحفظ | لا يُدخل (للعرض فقط) | شخصي / المعلومات الشخصية يظهر بشرط | الاسم الرسمي للموظف كما هو وارد في الوثائق الحكومية أو المستندات القانونية. |
| Birthday | Birthday | `birthday` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | شخصي / المعلومات الشخصية  |  |
| Show Birthday To Employees | Show Birthday To Employees | `birthday_public_display` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | شخصي / المعلومات الشخصية يظهر بشرط |  |
| Place of Birth | Place of Birth | `place_of_birth` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / المعلومات الشخصية  |  |
| Country of Birth | Country of Birth | `country_of_birth` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | شخصي / المعلومات الشخصية  |  |
| Sex | Sex | `sex` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من version_id.sex؛ الخيارات: ذكر، أنثى | لا يُدخل (للعرض فقط) | شخصي / المعلومات الشخصية  | هذا هو الجنس القانوني المعتمد رسميًا لدى الدولة، ويُستخدم للأغراض الرسمية والتنظيمية. |
| Nationality (Country) | Nationality (Country) | `country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country)؛ منقول آلياً من version_id.country_id | لا يُدخل (للعرض فقط) | شخصي / الجنسية  |  |
| Identification No | Identification No | `identification_id` | نص قصير | اختياري |  | منقول آلياً من version_id.identification_id | لا يُدخل (للعرض فقط) | شخصي / الجنسية  | أدخل رقم الهوية الوطنية للموظف الصادر عن الحكومة (مثل Aadhaar أو SIN أو NIN). يُستخدم هذا الرقم في السجلات الرسمية والامتثال القانوني. |
| Passport No | Passport No | `passport_id` | نص قصير | اختياري |  | منقول آلياً من version_id.passport_id | لا يُدخل (للعرض فقط) | شخصي / الجنسية  |  |
| Passport Expiration Date | Passport Expiration Date | `passport_expiration_date` | تاريخ | اختياري |  | منقول آلياً من version_id.passport_expiration_date | لا يُدخل (للعرض فقط) | شخصي / الجنسية يظهر بشرط |  |
| Visa No | Visa No | `visa_no` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / التأشيرة وتصريح العمل  |  |
| Visa Expiration Date | Visa Expiration Date | `visa_expire` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | شخصي / التأشيرة وتصريح العمل يظهر بشرط |  |
| Work Permit No | Work Permit No | `permit_no` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / التأشيرة وتصريح العمل  |  |
| Work Permit Expiration Date | Work Permit Expiration Date | `work_permit_expiration_date` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | شخصي / التأشيرة وتصريح العمل يظهر بشرط |  |
| work_permit_name | work_permit_name | `work_permit_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_work_permit_name) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / التأشيرة وتصريح العمل يظهر بشرط |  |
| المستند | Work Permit | `has_work_permit` | ملف أو صورة | اختياري |  |  | رفع ملف | شخصي / التأشيرة وتصريح العمل  |  |
| اسم جهة الاتصال | Emergency Contact | `emergency_contact` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / جهة الاتصال في حالات الطوارئ  |  |
| Emergency Phone Sanitized | Emergency Phone Sanitized | `emergency_phone_sanitized` | نص قصير | اختياري |  | يُحسب آلياً (_compute_restricted_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة الاتصال في حالات الطوارئ يظهر بشرط |  |
| Emergency Phone Formatted | Emergency Phone Formatted | `emergency_phone_formatted` | نص قصير | اختياري |  | يُحسب آلياً (_compute_restricted_phone_companion_fields) ولا يُحفظ | لا يُدخل (للعرض فقط) | شخصي / جهة الاتصال في حالات الطوارئ يظهر بشرط |  |
| رقم الهاتف | Emergency Phone | `emergency_phone` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / جهة الاتصال في حالات الطوارئ  |  |
| Private Street | Private Street | `private_street` | نص قصير | اختياري |  | منقول آلياً من version_id.private_street | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Private Street2 | Private Street2 | `private_street2` | نص قصير | اختياري |  | منقول آلياً من version_id.private_street2 | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Private City | Private City | `private_city` | نص قصير | اختياري |  | منقول آلياً من version_id.private_city | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Private State | Private State | `private_state_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country.state» (res.country.state)؛ منقول آلياً من version_id.private_state_id | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Private Zip | Private Zip | `private_zip` | نص قصير | اختياري |  | منقول آلياً من version_id.private_zip | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Private Country | Private Country | `private_country_id` | اختيار سجل واحد من شاشة أخرى | اختياري | اليمن | من «res.country» (res.country)؛ منقول آلياً من version_id.private_country_id | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Home-Work Distance | Home-Work Distance | `distance_home_work` | رقم صحيح | اختياري |  | منقول آلياً من version_id.distance_home_work | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Home-Work Distance unit | Home-Work Distance unit | `distance_home_work_unit` | قائمة اختيارات ثابتة | إلزامي | كم | منقول آلياً من version_id.distance_home_work_unit؛ الخيارات: كم، ميل | لا يُدخل (للعرض فقط) | شخصي / الموقع  |  |
| Marital Status | Marital Status | `marital` | قائمة اختيارات ثابتة | إلزامي | أعزب | منقول آلياً من version_id.marital؛ الخيارات: أعزب، متزوج، مقيم قانوني، أرمل، مطلّق | لا يُدخل (للعرض فقط) | شخصي / العائلة  |  |
| Spouse Legal Name | Spouse Legal Name | `spouse_complete_name` | نص قصير | اختياري |  | منقول آلياً من version_id.spouse_complete_name | لا يُدخل (للعرض فقط) | شخصي / العائلة يظهر بشرط |  |
| Spouse Birthdate | Spouse Birthdate | `spouse_birthdate` | تاريخ | اختياري |  | منقول آلياً من version_id.spouse_birthdate | لا يُدخل (للعرض فقط) | شخصي / العائلة يظهر بشرط |  |
| Dependent Children | Dependent Children | `children` | رقم صحيح | اختياري |  | منقول آلياً من version_id.children | لا يُدخل (للعرض فقط) | شخصي / العائلة  |  |
| Certificate Level | Certificate Level | `certificate` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: خريج، البكالوريوس، ماجستير، دكتور، غير ذلك | يُختار من القائمة المنسدلة | شخصي / التعليم  |  |
| Field of Study | Field of Study | `study_field` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / التعليم  |  |
| Id Card Name | Id Card Name | `id_card_name` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / المستندات يظهر بشرط |  |
| Driving License Name | Driving License Name | `driving_license_name` | نص قصير | اختياري |  |  | يُكتب باليد | شخصي / المستندات يظهر بشرط |  |
| ID Card Copy | ID Card Copy | `id_card` | ملف أو صورة | اختياري |  |  | رفع ملف | شخصي / المستندات  |  |
| Driving License | Driving License | `driving_license` | ملف أو صورة | اختياري |  |  | رفع ملف | شخصي / المستندات  |  |
| Apply Date | Apply Date | `departure_apply_date` | تاريخ | اختياري |  | منقول آلياً من version_id.departure_apply_date | لا يُدخل (للعرض فقط) | إنهاء التعاون  |  |
| End Reason | End Reason | `departure_reason_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «سبب المغادرة» (hr.departure.reason)؛ منقول آلياً من version_id.departure_reason_id | لا يُدخل (للعرض فقط) | إنهاء التعاون  |  |
| Dismissal Date | Dismissal Date | `dismissal_date` | تاريخ | اختياري |  | منقول آلياً من version_id.dismissal_date | لا يُدخل (للعرض فقط) | إنهاء التعاون  | تاريخ بدء إجراءات المغادرة وإخلاء الطرف. |
| السبب | Additional Information | `departure_description` | نص منسق | اختياري |  | منقول آلياً من version_id.departure_description | لا يُدخل (للعرض فقط) | إنهاء التعاون  |  |
| أرشفة الموظف في | Archive Employee On | `departure_action_date` | تاريخ | اختياري |  | منقول آلياً من version_id.departure_action_date | لا يُدخل (للعرض فقط) | إنهاء التعاون  | التاريخ الذي تُؤرشف فيه بطاقة الموظف (وحساب المستخدم المرتبط به، ما لم يكن مرتبطًا بموظف نشط آخر)، ويكون افتراضيًا في اليوم التالي لتاريخ المغادرة. إذا كان هذا التاريخ يوافق اليوم أو تاريخًا سابقًا، تُطبّق المغادرة فور التأكيد؛ وإلا فتُجدول لتنفيذها في ذلك الت |
| المستخدم | User | `user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users)؛ منقول آلياً من resource_id.user_id | لا يُدخل (للعرض فقط) | الإعدادات / المستخدم  | اسم المستخدم المرتبط بالمورد لإدارة وصوله. |
| Timezone | Timezone | `tz` | قائمة اختيارات ثابتة | إلزامي بشرط | UTC | منقول آلياً من version_id.tz؛ الخيارات: Africa/Abidjan، Africa/Accra، Africa/Addis_Ababa، Africa/Algiers، Africa/Asmara، Africa/Bamako، Africa/Bangui، Africa/Ba | لا يُدخل (للعرض فقط) | الإعدادات / المستخدم  | This field is used in order to define in which timezone the resources will work. |
| HR Responsible | HR Responsible | `hr_responsible_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «المستخدم» (res.users)؛ منقول آلياً من version_id.hr_responsible_id | لا يُدخل (للعرض فقط) | الإعدادات / المعتمِدون  | الشخص المسؤول عن تصديق عقود الموظفين. |
| الإجازات | Time Off Approver | `leave_manager_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users)؛ يُحسب آلياً (_compute_leave_manager) ويُحفظ | لا يُدخل (للعرض فقط) | الإعدادات / المعتمِدون  | قم بتحديد المستخدم المسؤول عن الموافقة على "إجازات" هذا الموظف.  إذا كان فارغاً، تتم الموافقة بواسطة مدير أو مانح الموافقة (يحدد في الإعدادات/المستخدمين). |
| الحضور | Attendance Approver | `attendance_manager_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users)؛ يُحسب آلياً (_compute_attendance_manager) ويُحفظ | لا يُدخل (للعرض فقط) | الإعدادات / المعتمِدون  | سيتمكن المستخدم الذي تم تعيينه في الحضور من الوصول إلى حضور الموظف من خلال التطبيق المخصص وسيتمكن من تعديله. |
| Hourly Cost | Hourly Cost | `hourly_cost` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل | الإعدادات / إعدادات التطبيق  |  |
| رمز PIN | PIN | `pin` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات / الحضور/نقطة البيع  | رمز PIN يُستخدم لتسجيل الدخول/الخروج في وضع Kiosk في تطبيق الحضور (إذا تم تمكينه في التهيئة) ولتغيير الكاشير في تطبيق نقطة البيع. |
| نوع البيع الافتراضي في الكاشير |  | `gs_pos_preset_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «تمكن من تحميل مجموعة من خيارات التهيئة بسهولة» (pos.preset) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | الإعدادات / الحضور/نقطة البيع  | يبدأ منه هذا الكاشير ويعود إليه بعد كل دفع. اتركه فارغاً ليأخذ نوع البيع الافتراضي لنقطة البيع. |
| رقم بطاقة الموظف | Badge ID | `barcode` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات / الحضور/نقطة البيع  | بطاقة الهوية المستخدمة للتعرف على الموظف. |
| External Code | External Code | `external_code` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات / تصدير  | استخدم هذا الكود لتصدير بياناتك إلى طرف خارجي |
| Currency | Currency | `gs_currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) | البدلات والرواتب / البدلات الشهرية يظهر بشرط |  |
| بدل سكن |  | `gs_allowance_housing` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل | البدلات والرواتب / البدلات الشهرية  |  |
| بدل مواصلات |  | `gs_allowance_transport` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل | البدلات والرواتب / البدلات الشهرية  |  |
| بدل إعاشة |  | `gs_allowance_food` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل | البدلات والرواتب / البدلات الشهرية  |  |
| بدلات أخرى |  | `gs_allowance_other` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل | البدلات والرواتب / البدلات الشهرية  |  |
| مشترك في التأمينات |  | `gs_si_enrolled` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | البدلات والرواتب / الاستقطاعات  |  |
| معفى من ضريبة المرتبات |  | `gs_tax_exempt` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | البدلات والرواتب / الاستقطاعات  |  |
| الاسم الأول |  | `gs_name_first` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الاسم الرباعي  |  |
| الاسم الثاني |  | `gs_name_second` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الاسم الرباعي  |  |
| الاسم الثالث |  | `gs_name_third` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الاسم الرباعي  |  |
| اللقب |  | `gs_name_family` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الاسم الرباعي  |  |
| تاريخ التعيين |  | `gs_hire_date` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | البيانات الوظيفية / التعيين  |  |
| نهاية الفترة التجريبية |  | `gs_probation_end` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | البيانات الوظيفية / التعيين  |  |
| تاريخ التثبيت |  | `gs_confirm_date` | تاريخ | اختياري |  |  | من التقويم أو يُكتب | البيانات الوظيفية / التعيين  |  |
| الدرجة الوظيفية |  | `gs_grade` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / التعيين  |  |
| رقم البصمة |  | `gs_fingerprint_id` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / التعيين  |  |
| الضامن |  | `gs_guarantor` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الضامن  |  |
| هاتف الضامن |  | `gs_guarantor_phone` | نص قصير | اختياري |  |  | يُكتب باليد | البيانات الوظيفية / الضامن  |  |
| المؤهلات والخبرات |  | `gs_qualification_ids` | جدول أسطر تابعة | اختياري |  | من «مؤهل أو خبرة» (gs.hr.qualification) | «إضافة سطر» داخل الجدول | المؤهلات والخبرات  |  |
| الوثائق |  | `gs_document_ids` | جدول أسطر تابعة | اختياري |  | من «وثيقة موظف» (gs.hr.document) | «إضافة سطر» داخل الجدول | الوثائق  |  |
| العهد |  | `gs_custody_ids` | جدول أسطر تابعة | اختياري |  | من «عهدة موظف» (gs.hr.custody) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | العهد والمخالفات  |  |
| المخالفات |  | `gs_violation_ids` | جدول أسطر تابعة | اختياري |  | من «مخالفة وجزاء» (gs.hr.violation) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | العهد والمخالفات  |  |
| الدورات |  | `gs_training_line_ids` | جدول أسطر تابعة | اختياري |  | من «متدرب في دورة» (gs.hr.training.line) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | التدريب والتقييم  |  |
| التقييمات |  | `gs_appraisal_ids` | جدول أسطر تابعة | اختياري |  | من «تقييم أداء موظف» (gs.hr.appraisal) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | التدريب والتقييم  |  |
| المخالصات |  | `gs_settlement_ids` | جدول أسطر تابعة | اختياري |  | من «نهاية الخدمة والمخالصة» (gs.hr.settlement) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | نهاية الخدمة  |  |
| دوره في الكاشير |  | `gs_pos_role_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «GOLDEN ERP role» (gs.role) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | صلاحيات الكاشير  | لموظف الكاشير الذي يدخل برقمه السري دون حساب مستخدم. إن كان للموظف حساب مستخدم تُضاف أدوار حسابه. |
| سقف خصم خاص بالموظف |  | `gs_pos_discount_limit` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | صلاحيات الكاشير  |  |
| سقف خصمه % |  | `gs_pos_max_discount` | رقم عشري | اختياري |  |  | يُكتب رقماً | صلاحيات الكاشير يظهر بشرط | يُطبَّق الأقل بين هذا وسقف دوره. |
| الصالات المسموحة |  | `gs_pos_floor_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «صالة المطعم» (restaurant.floor) | يُختار واحد أو أكثر من القائمة | صلاحيات الكاشير  | فارغ = كل الصالات. |
| القبض |  | `gs_pos_pay` | قائمة اختيارات ثابتة | إلزامي | حسب دوره | الخيارات: حسب دوره، مسموح، ممنوع | يُختار من القائمة المنسدلة | صلاحيات الكاشير  | الدفع وإيداع وسحب النقد في الكاشير. |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | مطعم الريف اليمني | من «الشركة» (res.company)؛ منقول آلياً من resource_id.company_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Total number of allocations | Total number of allocations | `allocations_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_allocation_count) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True | منقول آلياً من resource_id.active | لا يُدخل (للعرض فقط) |  يظهر بشرط | إذا تم تحويل قيمة الحقل النشط إلى خطأ، يمكنك إخفاء سجل مورد دون إزالته. |
| Company Country | Company Country | `company_country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country)؛ منقول آلياً من company_id.country_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Parent Company | Parent Company | `parent_company_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الشركة» (res.company)؛ منقول آلياً من company_id.parent_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Subordinates | Subordinates | `subordinate_ids` | جدول أسطر تابعة | اختياري |  | من «الموظف» (hr.employee)؛ يُحسب آلياً (_compute_subordinates) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | المرؤوسون المباشرون وغير المباشرين |
| Skills | Skills | `employee_skill_ids` | جدول أسطر تابعة | اختياري |  | من «مستوى المهارة المطلوب للموظف» (hr.employee.skill) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Display Certification Page | Display Certification Page | `display_certification_page` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_display_certification_page) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Work Contact | Work Contact | `work_contact_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Split Legal Name | Split Legal Name | `split_legal_name` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_split_legal_name) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | يُحدّد ما إذا كان الاسم القانوني مقسّمًا إلى حقلين للاسم الأول واسم العائلة بحسب دولة الموظف. |
| Allowed Country State | Allowed Country State | `allowed_country_state_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «res.country.state» (res.country.state)؛ منقول آلياً من version_id.allowed_country_state_ids | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Departure | Departure | `departure_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مغادرة الموظف / إنهاء الخدمة» (hr.employee.departure)؛ منقول آلياً من version_id.departure_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
**أسطر «Direct subordinates»** (الموظف): Employee Name (نص قصير)، Date Start (تاريخ)، Date End (تاريخ)

**أسطر «Resume lines»** (بند السيرة الذاتية لموظف): line_type_id (اختيار سجل واحد من شاشة أخرى)، Employee Name (نص قصير)، description (نص منسق)، Date Start (تاريخ)، Date End (تاريخ)، is_course (نعم / لا (مربع اختيار))، duration (رقم صحيح)، external_url (نص قصير)، certificate_file (ملف أو صورة)

**أسطر «Current Employee Skill»** (مستوى المهارة المطلوب للموظف): skill_id (اختيار سجل واحد من شاشة أخرى)، skill_level_id (اختيار سجل واحد من شاشة أخرى)، level_progress (رقم صحيح)، skill_type_id (اختيار سجل واحد من شاشة أخرى)، valid_to (تاريخ)، is_certification (نعم / لا (مربع اختيار))، من (تاريخ)، certificate_file (ملف أو صورة)

**أسطر «Certification»** (مستوى المهارة المطلوب للموظف): skill_id (اختيار سجل واحد من شاشة أخرى)، skill_level_id (اختيار سجل واحد من شاشة أخرى)، level_progress (رقم صحيح)، skill_type_id (اختيار سجل واحد من شاشة أخرى)، valid_to (تاريخ)، is_certification (نعم / لا (مربع اختيار))، من (تاريخ)، certificate_file (ملف أو صورة)

**أسطر «المؤهلات والخبرات»** (مؤهل أو خبرة): Employee Name (نص قصير)، kind (قائمة اختيارات ثابتة)، specialty (نص قصير)، institution (نص قصير)، grade (نص قصير)، date_from (تاريخ)، date_to (تاريخ)

**أسطر «الوثائق»** (وثيقة موظف): doc_type (قائمة اختيارات ثابتة)، number (نص قصير)، issuer (نص قصير)، date_issue (تاريخ)، date_expiry (تاريخ)، days_left (رقم صحيح)، alert (قائمة اختيارات ثابتة)، file (ملف أو صورة)، file_name (نص قصير)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| دعوة | إجراء برمجي `action_send_invitation` | بحسب حالة السجل | لا | زر «دعوة»: يرسل السجل (بريد أو رسالة). | Create a user and send a password-reset (invitation) e-mail to the linked user. (`hr/models/hr_employee.py`) |
| calendar_today | إجراء برمجي `action_time_off_dashboard` | بحسب حالة السجل | لا | ينفذ `action_time_off_dashboard`. |  (`hr_holidays/models/hr_employee.py`) |
| schedule | إجراء برمجي `action_open_last_month_attendances` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`hr_attendance/models/hr_employee.py`) |
| contact_mail | إجراء برمجي `action_related_contacts` | بحسب حالة السجل | لا | ينفذ `action_related_contacts`. |  (`hr/models/hr_employee.py`) |
| contact_page | إجراء برمجي `action_open_versions` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`hr/models/hr_employee.py`) |
| تخصيص الرواتب | إجراء برمجي `action_open_allocation_wizard` | دائماً | لا | زر «تخصيص الرواتب»: يفتح شاشة مرتبطة. |  (`hr/models/hr_employee.py`) |
| الوثوق بالحساب البنكي | إجراء برمجي `action_toggle_primary_bank_account_trust` | بحسب حالة السجل | لا | زر «الوثوق بالحساب البنكي»: ينفذ الإجراء `action_toggle_primary_bank_account_trust` على «الموظف». |  (`hr/models/hr_employee.py`) |
| عدم الوثوق بالحساب البنكي | إجراء برمجي `action_toggle_primary_bank_account_trust` | بحسب حالة السجل | لا | زر «عدم الوثوق بالحساب البنكي»: ينفذ الإجراء `action_toggle_primary_bank_account_trust` على «الموظف». |  (`hr/models/hr_employee.py`) |
| إلغاء إنهاء التعاون | إجراء برمجي `action_cancel_departure` | بحسب حالة السجل | لا | زر «إلغاء إنهاء التعاون»: يلغي السجل. | Cancel the employee's departure: unarchive, restore the contract end date and delete the departure.  The contract end date saved on the departure (``last_contract_date_end``) is restored on the contract that was ended. Versions deleted when the departure was applied are not restored. (`hr/models/hr_employee.py`) |
| إنشاء | إجراء برمجي `generate_random_barcode` | بحسب حالة السجل | لا | زر «إنشاء»: ينشئ السجلات آلياً. |  (`hr/models/hr_employee.py`) |
| قراءة الشارة | إجراء برمجي `open_barcode_scanner` | بحسب حالة السجل | لا | زر «قراءة الشارة»: يفتح شاشة مرتبطة. |  (`hr_attendance/models/hr_employee.py`) |
| طباعة الشارة | يفتح شاشة `344` | بحسب حالة السجل | لا | يفتح شاشة «طباعة الشارة». |  |

#### البحث والفلاتر

- **يُبحث في:** الموظف، رقم الموظف، Department، المدير، Contract Start Date، Job، Skills، Tags
- **فلاتر جاهزة:** أنشطتي، الأنشطة المتأخرة، أنشطة اليوم، الأنشطة المستقبلية، حاضر، عقد دائم، عقد محدد المدة، فترة الإخطار، خارج العقد، بداية العقد، نهاية العقد، مؤرشف، المدير، القسم، المسمى الوظيفي، وسوم الموظفين، نوع الموظف، Today's Work Location، تاريخ المغادرة، الخصائص
- **تجميع حسب:** المدير، القسم، المسمى الوظيفي، وسوم الموظفين، نوع الموظف، Today's Work Location، بداية العقد، تاريخ المغادرة، الخصائص

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_salary_distribution` في `hr/models/hr_employee.py`
- تحقق برمجي `_verify_barcode` في `hr/models/hr_employee.py`
- تحقق برمجي `_verify_pin` في `hr/models/hr_employee.py`
- قاعدة في قاعدة البيانات `hr_employee_barcode_uniq`: The Badge ID must be unique, this one is already assigned to another employee.
- قاعدة في قاعدة البيانات `hr_employee_user_uniq`: A user cannot be linked to multiple employees in the same company.
- قاعدة في قاعدة البيانات `hr_employee_gs_code_unique`: رقم الموظف مستخدم لموظف آخر.

<a id="s425"></a>

### 5.56 الأذونات

- **المسار:** الموظفون / شؤون الموظفين / الأذونات
- **Path:** Employees / شؤون الموظفين / الأذونات
- **البيانات:** إذن مغادرة أو تأخير (`gs.hr.permission`، الجدول `gs_hr_permission`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «إذن مغادرة أو تأخير».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإ)؛ الموظفون / المدير (عتإح)؛ GOLDEN ERP: مدير الشركة (عتإح)؛ GOLDEN ERP: مدير الفرع (ع)؛ GOLDEN ERP: مدير الموارد البشرية (عتإح)؛ GOLDEN ERP: مراقب ومراجع (ع)؛ GOLDEN ERP: مسؤول الموارد البشرية (عتإ)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون؛ الموظفون / الأقسام؛ الموظفون / شؤون الموظفين

![الأذونات: قائمة السجلات](images/m425_1.jpg)

*الصورة: الأذونات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الرقم | عمود | نص قصير |
| 5 | التاريخ | عمود | تاريخ |
| 6 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 7 | القسم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «القسم» (hr.department)؛ منقول آلياً من employee_id.department_id |
| 8 | نوع الإذن | عمود | قائمة اختيارات ثابتة؛ الخيارات: تأخير عن بداية الدوام، مغادرة قبل نهاية الدوام، خروج أثناء الدوام |
| 9 | من الساعة | عمود | رقم عشري |
| 10 | إلى الساعة | عمود | رقم عشري |
| 11 | عدد الساعات | عمود | رقم عشري؛ يُحسب آلياً (_compute_hours) ويُحفظ |
| 12 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: مسودة، بانتظار الاعتماد، معتمد، مرفوض |

![الأذونات: سجل جديد (لم يُحفظ)](images/m425_2.jpg)

*الصورة: الأذونات — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | إرسال للاعتماد | زر | يرسل الإذن للاعتماد. |
| 4 | اعتماد | زر | يعتمد الإذن. |
| 5 | رفض | زر | يرفض الإذن. |
| 6 | معتمد بانتظار الاعتماد مسودة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 7 | الرقم | حقل | نص قصير، اختياري |
| 8 | الموظف | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «الموظف» (hr.employee) |
| 9 | التاريخ | حقل | تاريخ، إلزامي |
| 10 | نوع الإذن | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: تأخير عن بداية الدوام، مغادرة قبل نهاية الدوام، خروج أثناء الدوام |
| 11 | من الساعة | حقل | رقم عشري، إلزامي |
| 12 | إلى الساعة | حقل | رقم عشري، إلزامي |
| 13 | عدد الساعات | حقل | رقم عشري، اختياري؛ يُحسب آلياً (_compute_hours) ويُحفظ |
| 14 | السبب | حقل | نص طويل، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| الحالة |  | `state` | قائمة اختيارات ثابتة | إلزامي | مسودة | الخيارات: مسودة، بانتظار الاعتماد، معتمد، مرفوض | يُختار من القائمة المنسدلة |   |  |
| الرقم |  | `name` | نص قصير | اختياري | جديد |  | يُكتب باليد |   |  |
| الموظف |  | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| القسم |  | `department_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department)؛ منقول آلياً من employee_id.department_id | لا يُدخل (للعرض فقط) |   |  |
| التاريخ |  | `date` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| نوع الإذن |  | `kind` | قائمة اختيارات ثابتة | إلزامي | خروج أثناء الدوام | الخيارات: تأخير عن بداية الدوام، مغادرة قبل نهاية الدوام، خروج أثناء الدوام | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   |  |
| من الساعة |  | `hour_from` | رقم عشري | إلزامي | 9.0 |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات |   |  |
| إلى الساعة |  | `hour_to` | رقم عشري | إلزامي | 10.0 |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات |   |  |
| عدد الساعات |  | `hours` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_hours) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| اعتمده |  | `approved_by` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| السبب |  | `reason` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إرسال للاعتماد | إجراء برمجي `action_submit` | بحسب حالة السجل | لا | يرسل الإذن للاعتماد. |  (`gs_hr/models/hr_records.py`) |
| اعتماد | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | يعتمد الإذن. |  (`gs_hr/models/hr_records.py`) |
| رفض | إجراء برمجي `action_refuse` | بحسب حالة السجل | لا | يرفض الإذن. |  (`gs_hr/models/hr_records.py`) |
| إرجاع إلى مسودة | إجراء برمجي `action_draft` | بحسب حالة السجل | لا | يعيد الإذن مسودة. |  (`gs_hr/models/hr_records.py`) |

#### حالات السجل

مسودة ← بانتظار الاعتماد ← معتمد ← مرفوض

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** الموظف، الرقم
- **فلاتر جاهزة:** بانتظار الاعتماد، هذا الشهر، الموظف
- **تجميع حسب:** الموظف

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_hours` في `gs_hr/models/hr_records.py`

<a id="s426"></a>

### 5.57 العهد

- **المسار:** الموظفون / شؤون الموظفين / العهد
- **Path:** Employees / شؤون الموظفين / العهد
- **البيانات:** عهدة موظف (`gs.hr.custody`، الجدول `gs_hr_custody`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «عهدة موظف».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإ)؛ الموظفون / المدير (عتإح)؛ GOLDEN ERP: مدير الشركة (عتإح)؛ GOLDEN ERP: مدير الفرع (ع)؛ GOLDEN ERP: مدير الموارد البشرية (عتإح)؛ GOLDEN ERP: مراقب ومراجع (ع)؛ GOLDEN ERP: مسؤول الموارد البشرية (عتإ)
- **شاشات مرتبطة:** المخزون / التقارير / المخزون؛ الموظفون / شؤون الموظفين؛ الموظفون / شؤون الموظفين / المخالفات والجزاءات

![العهد: قائمة السجلات](images/m426_1.jpg)

*الصورة: العهد — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 5 | العهدة | عمود | نص قصير |
| 6 | الرقم التسلسلي | عمود | نص قصير |
| 7 | الكمية | عمود | رقم عشري |
| 8 | القيمة | عمود | مبلغ مالي |
| 9 | تاريخ التسليم | عمود | تاريخ |
| 10 | تاريخ الاستلام | عمود | تاريخ |
| 11 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: لدى الموظف، مستلمة، مفقودة أو تالفة |

![العهد: سجل جديد (لم يُحفظ)](images/m426_2.jpg)

*الصورة: العهد — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | استلام العهدة | زر | يسجل استلام العهدة من الموظف. |
| 4 | مفقودة أو تالفة | زر | عهدة مفقودة أو تالفة: يُنشئ جزاءً بقيمتها يُعتمد ثم يُخصم من الراتب. |
| 5 | مفقودة أو تالفة مستلمة لدى الموظف | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 6 | مثال: جوال، مفتاح المخزن، زي العمل | حقل | نص قصير، إلزامي |
| 7 | الموظف | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «الموظف» (hr.employee) |
| 8 | الصنف | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «متغير الصنف» (product.product) |
| 9 | الرقم التسلسلي | حقل | نص قصير، اختياري |
| 10 | الكمية | حقل | رقم عشري، اختياري |
| 11 | القيمة | حقل | مبلغ مالي، اختياري |
| 12 | تاريخ التسليم | حقل | تاريخ، إلزامي |
| 13 | ملاحظات | حقل | نص طويل، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| الحالة |  | `state` | قائمة اختيارات ثابتة | إلزامي | لدى الموظف | الخيارات: لدى الموظف، مستلمة، مفقودة أو تالفة | يُختار من القائمة المنسدلة |   |  |
| العهدة |  | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| الموظف |  | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| الصنف |  | `product_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «متغير الصنف» (product.product) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| الرقم التسلسلي |  | `serial` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| الكمية |  | `quantity` | رقم عشري | اختياري | 1.0 |  | يُكتب رقماً |   |  |
| القيمة |  | `value` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل |   |  |
| تاريخ التسليم |  | `date_delivered` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب |   |  |
| تاريخ الاستلام |  | `date_returned` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |  يظهر بشرط |  |
| الجزاء |  | `violation_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مخالفة وجزاء» (gs.hr.violation) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| ملاحظات |  | `note` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| استلام العهدة | إجراء برمجي `action_return` | بحسب حالة السجل | لا | يسجل استلام العهدة من الموظف. |  (`gs_hr/models/hr_records.py`) |
| مفقودة أو تالفة | إجراء برمجي `action_lost` | بحسب حالة السجل | نعم: ستُسجَّل مخالفة بقيمة العهدة للخصم من الراتب بعد اعتمادها. متابعة؟ | عهدة مفقودة أو تالفة: يُنشئ جزاءً بقيمتها يُعتمد ثم يُخصم من الراتب. | Lost or damaged: a penalty of its value, to be approved, then deducted in the payroll. (`gs_hr/models/hr_records.py`) |

#### حالات السجل

لدى الموظف ← مستلمة ← مفقودة أو تالفة

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** الموظف، العهدة
- **فلاتر جاهزة:** لدى الموظفين، الموظف
- **تجميع حسب:** الموظف

<a id="s427"></a>

### 5.58 المخالفات والجزاءات

- **المسار:** الموظفون / شؤون الموظفين / المخالفات والجزاءات
- **Path:** Employees / شؤون الموظفين / المخالفات والجزاءات
- **البيانات:** مخالفة وجزاء (`gs.hr.violation`، الجدول `gs_hr_violation`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «مخالفة وجزاء».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإ)؛ الموظفون / المدير (عتإح)؛ GOLDEN ERP: مدير الشركة (عتإح)؛ GOLDEN ERP: مدير الفرع (ع)؛ GOLDEN ERP: مدير الموارد البشرية (عتإح)؛ GOLDEN ERP: مراقب ومراجع (ع)؛ GOLDEN ERP: مسؤول الموارد البشرية (عتإ)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون؛ الرواتب / قسائم الرواتب؛ الموظفون / التهيئة / لائحة المخالفات؛ الموظفون / شؤون الموظفين

![المخالفات والجزاءات: قائمة السجلات](images/m427_1.jpg)

*الصورة: المخالفات والجزاءات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الرقم | عمود | نص قصير |
| 5 | التاريخ | عمود | تاريخ |
| 6 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 7 | المخالفة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نوع مخالفة» (gs.hr.violation.type) |
| 8 | الجزاء | عمود | قائمة اختيارات ثابتة؛ الخيارات: إنذار، خصم مبلغ، خصم أيام |
| 9 | مقدار الجزاء | عمود | رقم عشري |
| 10 | مبلغ الخصم | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_amount) ويُحفظ |
| 11 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: مسودة، بانتظار الاعتماد، معتمد، مرفوض، خُصم في الراتب |

![المخالفات والجزاءات: سجل جديد (لم يُحفظ)](images/m427_2.jpg)

*الصورة: المخالفات والجزاءات — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | إرسال للاعتماد | زر | يرسل المخالفة للاعتماد. |
| 4 | اعتماد | زر | يعتمد المخالفة، فيُخصم جزاؤها في الراتب التالي. |
| 5 | رفض | زر | يرفض المخالفة. |
| 6 | خُصم في الراتب معتمد بانتظار الاعتماد مسودة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 7 | الرقم | حقل | نص قصير، اختياري |
| 8 | الموظف | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «الموظف» (hr.employee) |
| 9 | التاريخ | حقل | تاريخ، إلزامي |
| 10 | المخالفة | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «نوع مخالفة» (gs.hr.violation.type) |
| 11 | الجزاء | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: إنذار، خصم مبلغ، خصم أيام |
| 12 | الوصف | حقل | نص طويل، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| الحالة |  | `state` | قائمة اختيارات ثابتة | إلزامي | مسودة | الخيارات: مسودة، بانتظار الاعتماد، معتمد، مرفوض، خُصم في الراتب | يُختار من القائمة المنسدلة |   |  |
| الرقم |  | `name` | نص قصير | اختياري | جديد |  | يُكتب باليد |   |  |
| الموظف |  | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| التاريخ |  | `date` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات |   |  |
| المخالفة |  | `type_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نوع مخالفة» (gs.hr.violation.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| الجزاء |  | `penalty_kind` | قائمة اختيارات ثابتة | إلزامي | إنذار | الخيارات: إنذار، خصم مبلغ، خصم أيام | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   |  |
| مقدار الجزاء |  | `penalty_value` | رقم عشري | اختياري |  |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| مبلغ الخصم |  | `amount` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amount) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| قسيمة الراتب |  | `payslip_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «Payslip» (gs.payslip) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| اعتمده |  | `approved_by` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| الوصف |  | `description` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إرسال للاعتماد | إجراء برمجي `action_submit` | بحسب حالة السجل | لا | يرسل المخالفة للاعتماد. |  (`gs_hr/models/hr_records.py`) |
| اعتماد | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | يعتمد المخالفة، فيُخصم جزاؤها في الراتب التالي. |  (`gs_hr/models/hr_records.py`) |
| رفض | إجراء برمجي `action_refuse` | بحسب حالة السجل | لا | يرفض المخالفة. |  (`gs_hr/models/hr_records.py`) |
| إرجاع إلى مسودة | إجراء برمجي `action_draft` | بحسب حالة السجل | لا | يعيد المخالفة مسودة. |  (`gs_hr/models/hr_records.py`) |

#### حالات السجل

مسودة ← بانتظار الاعتماد ← معتمد ← مرفوض ← خُصم في الراتب

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** الموظف، الرقم
- **فلاتر جاهزة:** بانتظار الاعتماد، معتمدة لم تُخصم، الموظف
- **تجميع حسب:** الموظف

<a id="s429"></a>

### 5.59 نهاية الخدمة والمخالصة

- **المسار:** الموظفون / شؤون الموظفين / نهاية الخدمة والمخالصة
- **Path:** Employees / شؤون الموظفين / نهاية الخدمة والمخالصة
- **البيانات:** نهاية الخدمة والمخالصة (`gs.hr.settlement`، الجدول `gs_hr_settlement`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** أنشئ مخالصة لموظف انتهت خدمته               يحسب النظام مكافأة نهاية الخدمة وبدل الإجازة وأجر الأيام الأخيرة والإنذار، ويخصم السلف والعهد والجزاءات.
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإ)؛ الموظفون / المدير (عتإح)؛ GOLDEN ERP: مدير الشركة (عتإح)؛ GOLDEN ERP: مدير الفرع (ع)؛ GOLDEN ERP: مدير الموارد البشرية (عتإح)؛ GOLDEN ERP: مراقب ومراجع (ع)؛ GOLDEN ERP: مسؤول الموارد البشرية (عتإ)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون؛ الفوترة / التهيئة / المحاسبة / العملات؛ الفوترة / العملاء / فواتير العملاء؛ الفوترة / لوحة المتابعة؛ الموظفون / الأقسام؛ الموظفون / شؤون الموظفين

![نهاية الخدمة والمخالصة: قائمة السجلات](images/m429_1.jpg)

*الصورة: نهاية الخدمة والمخالصة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الرقم | عمود | نص قصير |
| 5 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 6 | القسم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «القسم» (hr.department)؛ منقول آلياً من employee_id.department_id |
| 7 | آخر يوم عمل | عمود | تاريخ |
| 8 | سبب انتهاء الخدمة | عمود | قائمة اختيارات ثابتة؛ الخيارات: استقالة، انتهاء مدة العقد، إنهاء الخدمة من المنشأة، فصل بدون إنذار (المادة 35)، فصل تعسفي (المادة 39)، بلوغ سن التقاعد، وفاة |
| 9 | مدة الخدمة | عمود | نص قصير؛ يُحسب آلياً (_compute_service) ويُحفظ |
| 10 | إجمالي المستحقات | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_totals) ويُحفظ |
| 11 | إجمالي الخصومات | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_totals) ويُحفظ |
| 12 | الصافي المستحق | عمود | مبلغ مالي؛ يُحسب آلياً (_compute_totals) ويُحفظ |
| 13 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: مسودة، معتمدة، مرحّلة، مصروفة، ملغاة |

![نهاية الخدمة والمخالصة: سجل جديد (لم يُحفظ)](images/m429_2.jpg)

*الصورة: نهاية الخدمة والمخالصة — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | إعادة الحساب من ملف الموظف | زر | يعيد قراءة أرقام الموظف بعد تصحيح ملفه. |
| 4 | اعتماد | زر | يعتمد المخالصة. |
| 5 | طباعة المخالصة | زر | يطبع المخالصة. |
| 6 | إلغاء | زر | يلغي المخالصة. |
| 7 | مصروفة مرحّلة معتمدة مسودة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 8 | الرقم | حقل | نص قصير، اختياري |
| 9 | الموظف | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «الموظف» (hr.employee) |
| 10 | تاريخ التعيين | حقل | تاريخ، اختياري؛ يُحسب آلياً (_compute_hire_date) ويُحفظ |
| 11 | آخر يوم عمل | حقل | تاريخ، إلزامي |
| 12 | سبب انتهاء الخدمة | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: استقالة، انتهاء مدة العقد، إنهاء الخدمة من المنشأة، فصل بدون إنذار (المادة 35)، فصل تعسفي (المادة 39)، بلوغ سن التقاعد، وفاة |
| 13 | أُعطي الإنذار في وقته | حقل | نعم / لا (مربع اختيار)، اختياري |
| 14 | الأجر المعتمد | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: الأجر الكامل (الأساسي والبدلات)، الراتب الأساسي |
| 15 | الأجر الشهري | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_wage) ويُحفظ |
| 16 | أجر اليوم | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_wage) ويُحفظ |
| 17 | مشترك في التأمينات | حقل | نعم / لا (مربع اختيار)، اختياري؛ يُحسب آلياً (_compute_insured) ويُحفظ |
| 18 | أجر أشهر عن كل سنة? | حقل | رقم عشري، اختياري؛ القانون: شهر واحد على الأقل عن كل سنة خدمة. |
| 19 | مكافأة نهاية الخدمة | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 20 | رصيد الإجازة السنوية (يوم) | حقل | رقم عشري، اختياري؛ يُحسب آلياً (_compute_leave_days) ويُحفظ |
| 21 | بدل الإجازة غير المستخدمة | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 22 | أيام عمل لم يُصرف أجرها | حقل | رقم عشري، اختياري؛ يُحسب آلياً (_compute_salary_days) ويُحفظ |
| 23 | أجر الأيام الأخيرة | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 24 | مستحقات أخرى | حقل | مبلغ مالي، اختياري |
| 25 | السلف المتبقية | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_deductions) ويُحفظ |
| 26 | قيمة العهد غير المسلّمة | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_deductions) ويُحفظ |
| 27 | جزاءات معتمدة لم تُخصم | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_deductions) ويُحفظ |
| 28 | خصم مدة الإنذار | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_amounts) ويُحفظ |
| 29 | خصومات أخرى | حقل | مبلغ مالي، اختياري |
| 30 | إجمالي المستحقات | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_totals) ويُحفظ |
| 31 | إجمالي الخصومات | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_totals) ويُحفظ |
| 32 | الصافي المستحق | حقل | مبلغ مالي، اختياري؛ يُحسب آلياً (_compute_totals) ويُحفظ |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| الحالة |  | `state` | قائمة اختيارات ثابتة | إلزامي | مسودة | الخيارات: مسودة، معتمدة، مرحّلة، مصروفة، ملغاة | يُختار من القائمة المنسدلة |   |  |
| الرقم |  | `name` | نص قصير | اختياري | جديد |  | يُكتب باليد |   |  |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| الموظف |  | `employee_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «الموظف» (hr.employee) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات | الموظف  |  |
| القسم |  | `department_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القسم» (hr.department)؛ منقول آلياً من employee_id.department_id | لا يُدخل (للعرض فقط) | الموظف  |  |
| الوظيفة |  | `job_title` | نص قصير | اختياري |  | منقول آلياً من employee_id.job_title | لا يُدخل (للعرض فقط) | الموظف  |  |
| تاريخ التعيين |  | `hire_date` | تاريخ | اختياري |  | يُحسب آلياً (_compute_hire_date) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | الموظف  |  |
| آخر يوم عمل |  | `last_day` | تاريخ | إلزامي | 2026-12-31 |  | من التقويم أو يُكتب، وللقراءة فقط في بعض الحالات | الموظف  |  |
| مدة الخدمة |  | `service_text` | نص قصير | اختياري |  | يُحسب آلياً (_compute_service) ويُحفظ | لا يُدخل (للعرض فقط) | الموظف  |  |
| سبب انتهاء الخدمة |  | `reason` | قائمة اختيارات ثابتة | إلزامي | استقالة | الخيارات: استقالة، انتهاء مدة العقد، إنهاء الخدمة من المنشأة، فصل بدون إنذار (المادة 35)، فصل تعسفي (المادة 39)، بلوغ سن التقاعد، وفاة | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات | انتهاء الخدمة  |  |
| أُعطي الإنذار في وقته |  | `notice_given` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات | انتهاء الخدمة يظهر بشرط |  |
| مدة الإنذار (يوم) |  | `notice_days` | رقم صحيح | اختياري | 30 |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات | انتهاء الخدمة يظهر بشرط |  |
| الأجر المعتمد |  | `wage_base` | قائمة اختيارات ثابتة | إلزامي | الأجر الكامل (الأساسي والبدلات) | الخيارات: الأجر الكامل (الأساسي والبدلات)، الراتب الأساسي | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات | انتهاء الخدمة  |  |
| الأجر الشهري |  | `monthly_wage` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_wage) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | انتهاء الخدمة  |  |
| أجر اليوم |  | `daily_wage` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_wage) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | انتهاء الخدمة  |  |
| مشترك في التأمينات |  | `insured` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_insured) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | انتهاء الخدمة  |  |
| تمنح المنشأة المكافأة مع التأمينات |  | `grant_gratuity` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات | انتهاء الخدمة يظهر بشرط | المشترك في التأمينات يأخذ مكافأته من التأمينات (المادة 120)، إلا إذا منحته المنشأة مكافأة أيضاً. |
| أجر أشهر عن كل سنة |  | `gratuity_rate` | رقم عشري | اختياري | 1.0 |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات | انتهاء الخدمة  | القانون: شهر واحد على الأقل عن كل سنة خدمة. |
| مكافأة نهاية الخدمة |  | `gratuity` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | المستحقات  |  |
| رصيد الإجازة السنوية (يوم) |  | `leave_days` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_leave_days) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | المستحقات  |  |
| بدل الإجازة غير المستخدمة |  | `leave_pay` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | المستحقات  |  |
| أيام عمل لم يُصرف أجرها |  | `salary_days` | رقم عشري | اختياري |  | يُحسب آلياً (_compute_salary_days) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | المستحقات  |  |
| أجر الأيام الأخيرة |  | `salary_pay` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | المستحقات  |  |
| بدل الإنذار |  | `notice_pay` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | المستحقات يظهر بشرط |  |
| تعويض الفصل التعسفي |  | `compensation` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل، وللقراءة فقط في بعض الحالات | المستحقات يظهر بشرط | تحدده الجهة المختصة، وحده الأعلى أجر ستة أشهر (المادة 39). |
| مستحقات أخرى |  | `other_due` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل، وللقراءة فقط في بعض الحالات | المستحقات  |  |
| السلف المتبقية |  | `advance_due` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_deductions) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | الخصومات  |  |
| قيمة العهد غير المسلّمة |  | `custody_due` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_deductions) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | الخصومات  |  |
| جزاءات معتمدة لم تُخصم |  | `penalty_due` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_deductions) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | الخصومات  |  |
| خصم مدة الإنذار |  | `notice_deduction` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_amounts) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | الخصومات يظهر بشرط |  |
| خصومات أخرى |  | `other_deduction` | مبلغ مالي | اختياري |  |  | يُكتب مبلغاً بعملة السجل، وللقراءة فقط في بعض الحالات | الخصومات  |  |
| إجمالي المستحقات |  | `total_due` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_totals) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| إجمالي الخصومات |  | `total_deduction` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_totals) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| الصافي المستحق |  | `net` | مبلغ مالي | اختياري |  | يُحسب آلياً (_compute_totals) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| الصافي كتابةً |  | `net_words` | نص قصير | اختياري |  | يُحسب آلياً (_compute_totals) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| الصرف من |  | `payment_journal_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «دفتر اليومية» (account.journal) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| قيد الاستحقاق |  | `move_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «قيد اليومية» (account.move) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| قيد الصرف |  | `payment_move_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «قيد اليومية» (account.move) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| اعتمدها |  | `approved_by` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| ملاحظات |  | `note` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر)، وللقراءة فقط في بعض الحالات |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إعادة الحساب من ملف الموظف | إجراء برمجي `action_recompute` | بحسب حالة السجل | لا | يعيد قراءة أرقام الموظف بعد تصحيح ملفه. | Read the employee's figures again (after a correction in his file). (`gs_hr/models/hr_phase2.py`) |
| اعتماد | إجراء برمجي `action_approve` | بحسب حالة السجل | لا | يعتمد المخالصة. |  (`gs_hr/models/hr_phase2.py`) |
| ترحيل القيد | إجراء برمجي `action_post` | بحسب حالة السجل | لا | يرحّل قيد مستحقات نهاية الخدمة. |  (`gs_hr/models/hr_phase2.py`) |
| صرف الصافي | إجراء برمجي `action_pay` | بحسب حالة السجل | لا | يصرف المستحقات من الصندوق أو البنك. |  (`gs_hr/models/hr_phase2.py`) |
| طباعة المخالصة | إجراء برمجي `action_print` | بحسب حالة السجل | لا | يطبع المخالصة. |  (`gs_hr/models/hr_phase2.py`) |
| إرجاع إلى مسودة | إجراء برمجي `action_draft` | بحسب حالة السجل | لا | يعيد المخالصة مسودة. |  (`gs_hr/models/hr_phase2.py`) |
| إلغاء | إجراء برمجي `action_cancel` | بحسب حالة السجل | لا | يلغي المخالصة. |  (`gs_hr/models/hr_phase2.py`) |

#### حالات السجل

مسودة ← معتمدة ← مرحّلة ← مصروفة ← ملغاة

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** الموظف، الرقم
- **فلاتر جاهزة:** مسودة، لم تُصرف، السبب، القسم
- **تجميع حسب:** السبب، القسم

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_compensation` في `gs_hr/models/hr_phase2.py`
- تحقق برمجي `_check_dates` في `gs_hr/models/hr_phase2.py`

<a id="s428"></a>

### 5.60 وثائق الموظفين

- **المسار:** الموظفون / شؤون الموظفين / وثائق الموظفين
- **Path:** Employees / شؤون الموظفين / وثائق الموظفين
- **البيانات:** وثيقة موظف (`gs.hr.document`، الجدول `gs_hr_document`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list
- **الهدف:** عرض وإدارة سجلات «وثيقة موظف».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)

![وثائق الموظفين: قائمة السجلات](images/m428_1.jpg)

*الصورة: وثائق الموظفين — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الموظف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الموظف» (hr.employee) |
| 5 | نوع الوثيقة | عمود | قائمة اختيارات ثابتة؛ الخيارات: البطاقة الشخصية، جواز السفر، الإقامة، عقد العمل، الشهادة الصحية، رخصة القيادة، شهادة، أخرى |
| 6 | الرقم | عمود | نص قصير |
| 7 | تاريخ الانتهاء | عمود | تاريخ |
| 8 | الأيام المتبقية | عمود | رقم صحيح؛ يُحسب آلياً (_compute_alert) ولا يُحفظ |
| 9 | الحالة | عمود | قائمة اختيارات ثابتة؛ يُحسب آلياً (_compute_alert) ولا يُحفظ؛ الخيارات: سارية، تنتهي قريباً، منتهية، بلا تاريخ |

![وثائق الموظفين: سجل جديد (لم يُحفظ)](images/m428_2.jpg)

*الصورة: وثائق الموظفين — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | الموظف | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «الموظف» (hr.employee) |
| 4 | نوع الوثيقة | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: البطاقة الشخصية، جواز السفر، الإقامة، عقد العمل، الشهادة الصحية، رخصة القيادة، شهادة، أخرى |
| 5 | جهة الإصدار | حقل | نص قصير، اختياري |
| 6 | تاريخ الانتهاء | حقل | تاريخ، اختياري |
| 7 | File Name | حقل | نص قصير، اختياري |
| 8 | الحالة | حقل | قائمة اختيارات ثابتة، اختياري؛ يُحسب آلياً (_compute_alert) ولا يُحفظ؛ الخيارات: سارية، تنتهي قريباً، منتهية، بلا تاريخ |
| 9 | الرقم | حقل | نص قصير، اختياري |
| 10 | تاريخ الإصدار | حقل | تاريخ، اختياري |
| 11 | صورة الوثيقة | حقل | ملف أو صورة، اختياري |
| 12 | الأيام المتبقية | حقل | رقم صحيح، اختياري؛ يُحسب آلياً (_compute_alert) ولا يُحفظ |
| 13 | Reminded | حقل | نعم / لا (مربع اختيار)، اختياري |

#### أعمدة القائمة

| العمود | Column | الاسم التقني | النوع | مصدر البيانات | الوظيفة |
|---|---|---|---|---|---|
| الموظف |  | `employee_id` | اختيار سجل واحد من شاشة أخرى | من «الموظف» (hr.employee) |  |
| نوع الوثيقة |  | `doc_type` | قائمة اختيارات ثابتة | الخيارات: البطاقة الشخصية، جواز السفر، الإقامة، عقد العمل، الشهادة الصحية، رخصة القيادة، شهادة، أخرى |  |
| الرقم |  | `number` | نص قصير |  |  |
| تاريخ الانتهاء |  | `date_expiry` | تاريخ |  |  |
| الأيام المتبقية |  | `days_left` | رقم صحيح | يُحسب آلياً (_compute_alert) ولا يُحفظ |  |
| الحالة |  | `alert` | قائمة اختيارات ثابتة | يُحسب آلياً (_compute_alert) ولا يُحفظ؛ الخيارات: سارية، تنتهي قريباً، منتهية، بلا تاريخ |  |

#### البحث والفلاتر

- **يُبحث في:** الموظف
- **فلاتر جاهزة:** منتهية أو تنتهي خلال 30 يوماً، نوع الوثيقة
- **تجميع حسب:** نوع الوثيقة

