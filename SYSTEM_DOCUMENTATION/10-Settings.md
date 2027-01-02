# الإعدادات — Settings

## أين توجد الإعدادات

- **«الإعدادات» في الشاشة الرئيسية:** إعدادات النظام في تبويبات (الشركة، نقاط البيع، المخزون، المحاسبة، الموارد البشرية...)، جمعها `gs_restaurant` في شاشة واحدة.
- **نقاط البيع في الإعدادات:** نوع البيع (محلي، سفري، توصيل)، والنوع الافتراضي، والأنواع المتاحة، وتصميم الفاتورة، والطابعات، وطرق الدفع، والعملات المقبولة نقداً.
- **الطابعات:** شاشة خاصة لطابعات المطبخ والفاتورة: النوع شبكي أو ويندوز، والعنوان والمنفذ أو اسم الطابعة في ويندوز، والمجموعات التي تطبعها، ونقاط البيع المرتبطة، وزر الطباعة التجريبية. والطابعة الافتراضية في ويندوز تُقرأ من إعداد المستخدم في ويندوز.
- **إعدادات الرواتب:** نسب التأمينات وشرائح الضريبة والحسابات ودفتر الرواتب. يحفظها مدير الموارد البشرية دون صلاحية تعديل الشركة نفسها.
- **الترخيص:** يُدخل مفتاح الترخيص (`GS1.<البيانات>.<التوقيع>`)، المرتبط بقاعدة البيانات وتاريخ الانتهاء وعدد نقاط البيع.
- **لوحة المطور** (لمدير النظام فقط):
  - **الشاشات:** إخفاء أو إظهار أو إعادة تسمية أي حقل أو عمود، وجعله إلزامياً أو للقراءة فقط، وإضافة حقول جديدة. كل تعديل يمكن التراجع عنه بـ «استعادة الشكل الأصلي».
  - **الفواتير والتقارير:** تصميم فاتورة الكاشير، وترويسة مستندات A4، وقوالب الطباعة.
  - **وضع المطور الكامل.**
- **سياسات فصل المهام:** لكل شركة ونوع مستند (الفصل 6).
- **الشركة والفروع:** الاسم والشعار والعنوان والرقم الضريبي والعملة. ولكل مستخدم أدوار لكل فرع. وبلا شعار تظهر «Your logo» في شاشة فتح الكاشير.

## الإعدادات التي يضبطها التثبيت

- **الشركة:** اللغة العربية، والعملة الريال اليمني، والريال السعودي والدولار مقبولان نقداً في الكاشير.
- **قواعد البيانات:** مدير قواعد البيانات في Odoo موقوف (`list_db = False`).
- **الخدمة في ويندوز:** متغيرات `ODOO_HTTP_SOCKET_TIMEOUT=20` و`ODOO_MAX_HTTP_THREADS=48`، حتى لا تتعطل الطباعة.
- **المطبوعات:** مخطط المستندات القياسي مضبوط لكل شركة، فلا تتوقف أول طباعة عند نافذة «قم بتهيئة مخطط مستندك».


## الشاشات (84)


## الإعدادات / إعدادات النظام

<a id="s457"></a>

### 10.1 إعدادات النظام — Config Settings

- **المسار:** الإعدادات / إعدادات النظام
- **Path:** Settings / إعدادات النظام
- **البيانات:** تهيئة الإعدادات (`res.config.settings`، الجدول `res_config_settings`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «تهيئة الإعدادات».
- **من يرى الشاشة في القائمة:** المنصب / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإ)
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإعدادات / الترجمات / اللغات؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / البريد الإلكتروني / رسائل البريد الإلكتروني الموجزة؛ الإعدادات / تقني / البريد الإلكتروني / نطاقات الألقاب؛ الإعدادات / تقني / المورد / جداول الدوام؛ الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / قوالب الرسائل النصية القصيرة؛ الإعدادات / تقني / هيكل قاعدة البيانات / المرفقات؛ الإعدادات / تقني / واجهة المستخدم / أدوات العرض

![إعدادات النظام: السجل](images/m457_1.jpg)

*الصورة: إعدادات النظام — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر |  |
| 2 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 3 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 4 | حفظ الإعدادات | زر |  |
| 5 | تراجع | زر |  |
| 6 | الإعدادات العامة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 7 | إعدادات الحسابات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 8 | إعدادات المخازن | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 9 | إعدادات المشتريات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 10 | إعدادات نقاط البيع | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 11 | إعدادات الموارد البشرية | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 12 | خيارات الطباعة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 13 | استخدام وحدات القياس المتعددة (كرتون، حبة، كيلو) | حقل | نعم / لا (مربع اختيار)، اختياري |
| 14 | استخدام متغيرات الأصناف (الحجم، اللون) | حقل | نعم / لا (مربع اختيار)، اختياري |
| 15 | استخدام قوائم الأسعار | حقل | نعم / لا (مربع اختيار)، اختياري |
| 16 | التعامل بأكثر من عملة? | حقل | نعم / لا (مربع اختيار)، اختياري؛ يتيح لك العمل في بيئة متعددة العملات |
| 17 | إظهار سعر الوحدة الأساسية | حقل | نعم / لا (مربع اختيار)، اختياري |
| 18 | Currency | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «العملة» (res.currency)؛ منقول آلياً من company_id.currency_id؛ العملة الرئيسية للشركة. |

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


## الإعدادات / الإعدادات العامة

<a id="s68"></a>

### 10.2 الإعدادات العامة — General Settings

- **المسار:** الإعدادات / الإعدادات العامة
- **Path:** Settings / General Settings
- **البيانات:** تهيئة الإعدادات (`res.config.settings`، الجدول `res_config_settings`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «تهيئة الإعدادات».
- **من يرى الشاشة في القائمة:** المنصب / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإ)
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإعدادات / الترجمات / اللغات؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / البريد الإلكتروني / رسائل البريد الإلكتروني الموجزة؛ الإعدادات / تقني / البريد الإلكتروني / نطاقات الألقاب؛ الإعدادات / تقني / المورد / جداول الدوام؛ الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / قوالب الرسائل النصية القصيرة؛ الإعدادات / تقني / هيكل قاعدة البيانات / المرفقات؛ الإعدادات / تقني / واجهة المستخدم / أدوات العرض

![الإعدادات العامة: السجل](images/m68_1.jpg)

*الصورة: الإعدادات العامة — السجل*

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


## الإعدادات / الترجمات

<a id="s17"></a>

### 10.3 استيراد ترجمة — Import Translation

- **المسار:** الإعدادات / الترجمات / استيراد / تصدير / استيراد ترجمة
- **Path:** Settings / Translations / Import / Export / Import Translation
- **البيانات:** استيراد لغة (`base.language.import`، الجدول `base_language_import`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «استيراد لغة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإ)

![استيراد ترجمة: السجل](images/m17_1.jpg)

*الصورة: استيراد ترجمة — السجل*

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Language Name | Language Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| رمز | ISO Code | `code` | نص قصير | إلزامي |  |  | يُكتب باليد |   | لغة ISO ورمز الدولة، مثال: en_US |
| File | File | `data` | ملف أو صورة | إلزامي |  |  | رفع ملف |   |  |
| File Name | File Name | `filename` | نص قصير | إلزامي |  |  | يُكتب باليد |  يظهر بشرط |  |
| Overwrite Existing Terms | Overwrite Existing Terms | `overwrite` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط | إذا قمت بتمكين هذا الخيار، ستتم الكتابة فوق الترجمات الموجودة (بالإضافة إلى الترجمات المخصصة) واستبدالها بالترجمات الموجود في هذا الملف |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| استيراد | إجراء برمجي `import_lang` | دائماً | لا | زر «استيراد»: يستورد. |  (`base/wizard/base_import_language.py`) |

#### البحث والفلاتر

- **يُبحث في:** Language Name

<a id="s18"></a>

### 10.4 تصدير ترجمة — Export Translation

- **المسار:** الإعدادات / الترجمات / استيراد / تصدير / تصدير ترجمة
- **Path:** Settings / Translations / Import / Export / Export Translation
- **البيانات:** تصدير اللغة (`base.language.export`، الجدول `base_language_export`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «تصدير اللغة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (عتإ)
- **شاشات مرتبطة:** الإعدادات / تقني / هيكل قاعدة البيانات / النماذج؛ التطبيقات / التطبيقات / التطبيقات الرئيسية

![تصدير ترجمة: السجل](images/m18_1.jpg)

*الصورة: تصدير ترجمة — السجل*

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| File Name | File Name | `name` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط |  |
| Language | Language | `lang` | قائمة اختيارات ثابتة | إلزامي | لغة جديدة (قالب ترجمة خالي) | الخيارات: لغة جديدة (قالب ترجمة خالي)، Arabic / الْعَرَبيّة | يُختار من القائمة المنسدلة | إعدادات التصدير  |  |
| File Format | File Format | `format` | قائمة اختيارات ثابتة | إلزامي | ملف PO | الخيارات: ملف CSV، ملف PO، أرشيف TGZ | يُختار من القائمة المنسدلة | إعدادات التصدير  |  |
| Export Type | Export Type | `export_type` | قائمة اختيارات ثابتة | إلزامي | التطبيق | الخيارات: التطبيق، النموذج | يُختار من القائمة المنسدلة | إعدادات التصدير  |  |
| Apps To Export | Apps To Export | `modules` | اختيار عدة سجلات (وسوم) | اختياري |  | من «التطبيق» (ir.module.module) | يُختار واحد أو أكثر من القائمة | إعدادات التصدير يظهر بشرط |  |
| Model to Export | Model to Export | `model_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | إعدادات التصدير يظهر بشرط |  |
| Model Name | Model Name | `model_name` | نص قصير | اختياري |  | منقول آلياً من model_id.model | لا يُدخل (للعرض فقط) | إعدادات التصدير يظهر بشرط |  |
| Model Domain | Model Domain | `domain` | نص قصير | اختياري | [] |  | يُكتب باليد | إعدادات التصدير يظهر بشرط |  |
| File | File | `data` | ملف أو صورة | اختياري |  |  | رفع ملف |   |  |
| State | State | `state` | قائمة اختيارات ثابتة | اختياري | اختر | الخيارات: اختر، احصل على | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| تصدير | إجراء برمجي `act_getfile` | دائماً | لا | زر «تصدير»: ينفذ الإجراء `act_getfile` على «تصدير اللغة». |  (`base/wizard/base_export_language.py`) |
| إغلاق | إجراء برمجي `` | دائماً | لا | زر «إغلاق»: ينفذ الإجراء `None` على «تصدير اللغة». |  |

#### حالات السجل

اختر ← احصل على

#### البحث والفلاتر

- **يُبحث في:** File Name

<a id="s15"></a>

### 10.5 اللغات — Languages

- **المسار:** الإعدادات / الترجمات / اللغات
- **Path:** Settings / Translations / Languages
- **البيانات:** اللغة (`res.lang`، الجدول `res_lang`)
- **عدد السجلات في نسخة الاختبار:** 1
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «اللغة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / الجميع (ع)؛ المنصب / المدير (عت)

![اللغات: قائمة السجلات](images/m15_1.jpg)

*الصورة: اللغات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | الاسم | عمود | نص قصير |
| 4 | نشط | عمود | نعم / لا (مربع اختيار) |

![اللغات: السجل](images/m15_2.jpg)

*الصورة: اللغات — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | تفعيل وترجمة | زر إحصائي | يفتح شاشة «إضافة لغات». |
| 2 | Image | حقل | ملف أو صورة، اختياري |
| 3 | Name | حقل | نص قصير، إلزامي |
| 4 | Locale Code | حقل | نص قصير، إلزامي؛ يستخدم هذا الحقل لضبط مناطق البيانات للمستخدم أو للحصول عليها |
| 5 | ISO code | حقل | نص قصير، اختياري؛ كود ISO هو اسم ملف أمر الشراء لاستخدامه في الترجمة |
| 6 | URL Code | حقل | نص قصير، إلزامي؛ كود اللغة معروض في رابط URL |
| 7 | نشط | حقل | نعم / لا (مربع اختيار)، اختياري |
| 8 | Direction | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: من اليسار إلى اليمين، من اليمين إلى اليسار |
| 9 | Separator Format | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: التجمع الدولي، Indian Grouping؛ ستمثل خاصية التجميع الدولي الرقم 123456789 على أنه 123,456,789.00؛ وستمثل خاصية التجميع الهندي الرقم 123456789 على أنه 12,34,56,789.00 |
| 10 | Decimal Separator | حقل | نص قصير، إلزامي |
| 11 | Thousands Separator | حقل | نص قصير، اختياري |
| 12 | Date Format | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: 31/01/2026، 01/31/2026، 2026/01/31، 31-01-2026، 01-31-2026، 2026-01-31، 31.01.2026، 01.31.2026، 2026.01.31 |
| 13 | Time Format | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: 13:00:00،  1:00:00 مساءً |
| 14 | First Day of Week | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: الاثنين، الثلاثاء، الأربعاء، الخميس، الجمعة، السبت، الأحد |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Image | Image | `flag_image` | ملف أو صورة | اختياري |  |  | رفع ملف |   |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Locale Code | Locale Code | `code` | نص قصير | إلزامي |  |  | يُكتب باليد |   | يستخدم هذا الحقل لضبط مناطق البيانات للمستخدم أو للحصول عليها |
| ISO code | ISO code | `iso_code` | نص قصير | اختياري |  |  | يُكتب باليد |   | كود ISO هو اسم ملف أمر الشراء لاستخدامه في الترجمة |
| URL Code | URL Code | `url_code` | نص قصير | إلزامي |  |  | يُكتب باليد |   | كود اللغة معروض في رابط URL |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Direction | Direction | `direction` | قائمة اختيارات ثابتة | إلزامي | من اليسار إلى اليمين | الخيارات: من اليسار إلى اليمين، من اليمين إلى اليسار | يُختار من القائمة المنسدلة |   |  |
| Separator Format | Separator Format | `grouping` | قائمة اختيارات ثابتة | إلزامي | التجمع الدولي | الخيارات: التجمع الدولي، Indian Grouping | يُختار من القائمة المنسدلة |   | ستمثل خاصية التجميع الدولي الرقم 123456789 على أنه 123,456,789.00؛ وستمثل خاصية التجميع الهندي الرقم 123456789 على أنه 12,34,56,789.00 |
| Decimal Separator | Decimal Separator | `decimal_point` | نص قصير | إلزامي | . |  | يُكتب باليد |   |  |
| Thousands Separator | Thousands Separator | `thousands_sep` | نص قصير | اختياري | , |  | يُكتب باليد |   |  |
| Date Format | Date Format | `date_format` | قائمة اختيارات ثابتة | إلزامي | 01/31/2026 | الخيارات: 31/01/2026، 01/31/2026، 2026/01/31، 31-01-2026، 01-31-2026، 2026-01-31، 31.01.2026، 01.31.2026، 2026.01.31 | يُختار من القائمة المنسدلة |   |  |
| Time Format | Time Format | `time_format` | قائمة اختيارات ثابتة | إلزامي | 13:00:00 | الخيارات: 13:00:00،  1:00:00 مساءً | يُختار من القائمة المنسدلة |   |  |
| First Day of Week | First Day of Week | `week_start` | قائمة اختيارات ثابتة | إلزامي | الأحد | الخيارات: الاثنين، الثلاثاء، الأربعاء، الخميس، الجمعة، السبت، الأحد | يُختار من القائمة المنسدلة |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| refresh | يفتح شاشة `41` | دائماً | لا | يفتح شاشة «إضافة لغات». |  |

#### البحث والفلاتر

- **يُبحث في:** اللغة، Direction
- **فلاتر جاهزة:** نشط

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_active` في `base/models/res_lang.py`
- تحقق برمجي `_check_format` في `base/models/res_lang.py`
- قاعدة في قاعدة البيانات `res_lang_name_uniq`: The name of the language must be unique!
- قاعدة في قاعدة البيانات `res_lang_code_uniq`: The code of the language must be unique!
- قاعدة في قاعدة البيانات `res_lang_url_code_uniq`: The URL code of the language must be unique!


## الإعدادات / المستخدمون والشركات

<a id="s13"></a>

### 10.6 الشركات — Companies

- **المسار:** الإعدادات / المستخدمون والشركات / الشركات
- **Path:** Settings / Users & Companies / Companies
- **البيانات:** الشركة (`res.company`، الجدول `res_company`)
- **عدد السجلات في نسخة الاختبار:** 1
- **طرق العرض:** list,kanban,form
- **الهدف (من نص المساعدة في الشاشة):** إنشاء شركة جديدة                                  قم بإنشاء وإدارة الشركات التي ستتم إدارتها بواسطة النظام من هنا. يمكن إنشاء المتاجر أو الشركات التابعة والاعتناء بها من هنا.
- **تعرض فقط:** السجلات التي تحقق الشرط `[('parent_id', '=', False)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / الجميع (ع)؛ صلاحيات الوصول (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / تقني / البريد الإلكتروني / نطاقات الألقاب؛ الفوترة / التهيئة / المحاسبة / العملات؛ المشتريات / الطلبات / الموردون

![الشركات: قائمة السجلات](images/m13_1.jpg)

*الصورة: الشركات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح؛ يُستخدم لترتيب الشركات في أدات تبديل الشركات |
| 5 | Company Logo | عمود | ملف أو صورة؛ منقول آلياً من partner_id.image_1920 |
| 6 | اسم الشركة | عمود | نص قصير؛ منقول آلياً من partner_id.name |
| 7 | الشريك | عمود | اختيار سجل واحد من شاشة أخرى؛ من «جهة الاتصال» (res.partner) |
| 8 | الفروع | عمود | جدول أسطر تابعة؛ من «الشركة» (res.company) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Company Logo | Company Logo | `logo` | ملف أو صورة | اختياري | Binary(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x01\xc2 | منقول آلياً من partner_id.image_1920 | لا يُدخل (للعرض فقط) |   |  |
| Company Name | Company Name | `name` | نص قصير | إلزامي |  | منقول آلياً من partner_id.name | لا يُدخل (للعرض فقط) |   |  |
| جهة الاتصال | Partner | `partner_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات | المعلومات العامة يظهر بشرط |  |
| Street | Street | `street` | نص قصير | اختياري |  | يُحسب آلياً (_compute_address) ولا يُحفظ | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| Street2 | Street2 | `street2` | نص قصير | اختياري |  | يُحسب آلياً (_compute_address) ولا يُحفظ | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| City | City | `city` | نص قصير | اختياري |  | يُحسب آلياً (_compute_address) ولا يُحفظ | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| Fed. State | Fed. State | `state_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country.state» (res.country.state)؛ يُحسب آلياً (_compute_address) ولا يُحفظ | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| Zip | Zip | `zip` | نص قصير | اختياري |  | يُحسب آلياً (_compute_address) ولا يُحفظ | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| Country | Country | `country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country)؛ يُحسب آلياً (_compute_address) ولا يُحفظ | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| l10n-used countries | l10n-used countries | `account_enabled_tax_country_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «res.country» (res.country)؛ يُحسب آلياً (_compute_account_enabled_tax_country_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) | المعلومات العامة يظهر بشرط | حقل تقني يحتوي على الدول التي تستخدم هذه الشركة خصائص متعلقة بالضرائب من أجلها (وبالتالي، التي تحتاج تطبيقات l10n إظهار حقول متعلقة بالضرائب من أجلها). |
| Company Vat Placeholder | Company Vat Placeholder | `company_vat_placeholder` | نص قصير | اختياري |  | يُحسب آلياً (_compute_company_vat_placeholder) ولا يُحفظ | لا يُدخل (للعرض فقط) | المعلومات العامة يظهر بشرط |  |
| Tax ID | Tax ID | `vat` | نص قصير | اختياري |  | منقول آلياً من partner_id.vat | لا يُدخل (للعرض فقط) | المعلومات العامة  | يمكنك إدخال '/' للإشارة إلى أن العميل لا يمتلك رقمًا ضريبيًا. |
| Enrich Done | Enrich Done | `iap_enrich_auto_done` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | المعلومات العامة يظهر بشرط |  |
| Additional Identifiers | Additional Identifiers | `additional_identifiers` | بيانات JSON | اختياري |  | منقول آلياً من partner_id.additional_identifiers | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| Currency | Currency | `currency_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | YER | من «العملة» (res.currency) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات | المعلومات العامة  |  |
| External Code | External Code | `external_code` | نص قصير | اختياري |  |  | يُكتب باليد | المعلومات العامة  | استخدم هذا الكود لتصدير بياناتك إلى طرف خارجي |
| Timezone | Timezone | `tz` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_tz) ويُحفظ؛ الخيارات: Africa/Abidjan، Africa/Accra، Africa/Addis_Ababa، Africa/Algiers، Africa/Asmara، Africa/Bamako، Africa/Bangui، Afric | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| Phone | Phone | `phone` | نص قصير | اختياري |  | منقول آلياً من partner_id.phone | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| Email | Email | `email` | نص قصير | اختياري |  | منقول آلياً من partner_id.email | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| الموقع الإلكتروني | Website Link | `website` | نص قصير | اختياري |  | منقول آلياً من partner_id.website | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| Parent Company | Parent Company | `parent_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | المعلومات العامة يظهر بشرط |  |
| Email Domain | Email Domain | `alias_domain_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نطاق البريد الإلكتروني» (mail.alias.domain) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | المعلومات العامة  |  |
| Bounce | Bounce | `bounce_formatted` | نص قصير | اختياري |  | يُحسب آلياً (_compute_bounce) ولا يُحفظ | لا يُدخل (للعرض فقط) | المعلومات العامة يظهر بشرط |  |
| Catchall | Catchall | `catchall_formatted` | نص قصير | اختياري |  | يُحسب آلياً (_compute_catchall) ولا يُحفظ | لا يُدخل (للعرض فقط) | المعلومات العامة يظهر بشرط |  |
| Default From | Default From | `default_from_email` | نص قصير | اختياري |  | منقول آلياً من alias_domain_id.default_from_email | لا يُدخل (للعرض فقط) | المعلومات العامة يظهر بشرط |  |
| Color | Color | `color` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_color) ولا يُحفظ | لا يُدخل (للعرض فقط) | المعلومات العامة  |  |
| Branches | Branches | `child_ids` | جدول أسطر تابعة | اختياري |  | من «الشركة» (res.company) | «إضافة سطر» داخل الجدول | الفروع  |  |
| All Child | All Child | `all_child_ids` | جدول أسطر تابعة | اختياري |  | من «الشركة» (res.company) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
**أسطر «Branches»** (الشركة): Sequence (رقم صحيح)، Company Logo (ملف أو صورة)، Company Name (نص قصير)، Partner (اختيار سجل واحد من شاشة أخرى)، Branches (جدول أسطر تابعة)، Active (نعم / لا (مربع اختيار))

**أسطر «All Child»** (الشركة): Sequence (رقم صحيح)، Company Logo (ملف أو صورة)، Company Name (نص قصير)، Partner (اختيار سجل واحد من شاشة أخرى)، Branches (جدول أسطر تابعة)، Active (نعم / لا (مربع اختيار))

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| الفروع | إجراء برمجي `action_all_company_branches` | بحسب حالة السجل | لا | زر «الفروع»: ينفذ الإجراء `action_all_company_branches` على «الشركة». |  (`base/models/res_company.py`) |

#### البحث والفلاتر

- **يُبحث في:** Company Name

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_active` في `base/models/res_company.py`
- تحقق برمجي `_check_audit_trail_restriction` في `account/models/company.py`
- تحقق برمجي `_check_country_change_holidays` في `hr_holidays/models/res_company.py`
- تحقق برمجي `_check_default_taxes_type` في `account/models/company.py`
- تحقق برمجي `_check_fiscalyear_last_day` في `account/models/company.py`
- تحقق برمجي `wrapper` في `/usr/lib/python3/dist-packages/odoo/orm/models.py`
- This constrains makes it impossible to change the relevant lock dates if some open POS session would violate them. Without that, these POS sessions could not be closed (since the closing entries violate the lock dates). (`validate_lock_dates`)
- قاعدة في قاعدة البيانات `res_company_name_uniq`: The company name must be unique!
- قاعدة في قاعدة البيانات `res_company_check_auto_check_out_specific_time_range`: Specific Time must be within a 24-hour range (0h 0m 0s to 23h 59m 59s).


## الإعدادات / ترخيص GOLDEN ERP

<a id="s72"></a>

### 10.7 ترخيص GOLDEN ERP — GOLDEN ERP license screen

- **المسار:** الإعدادات / ترخيص GOLDEN ERP
- **Path:** Settings / ترخيص GOLDEN ERP
- **البيانات:** GOLDEN ERP license screen (`gs.license.wizard`، الجدول `gs_license_wizard`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «GOLDEN ERP license screen».
- **من يرى الشاشة في القائمة:** المنصب / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)

![ترخيص GOLDEN ERP: السجل](images/m72_1.jpg)

*الصورة: ترخيص GOLDEN ERP — السجل*

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| الحالة |  | `state` | نص قصير | اختياري |  | يُحسب آلياً (_compute_info) ولا يُحفظ | لا يُدخل (للعرض فقط) | الترخيص الحالي  |  |
| العميل |  | `customer` | نص قصير | اختياري |  | يُحسب آلياً (_compute_info) ولا يُحفظ | لا يُدخل (للعرض فقط) | الترخيص الحالي يظهر بشرط |  |
| صالح حتى |  | `expires` | تاريخ | اختياري |  | يُحسب آلياً (_compute_info) ولا يُحفظ | لا يُدخل (للعرض فقط) | الترخيص الحالي  |  |
| عدد الكاشيرات |  | `terminals` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_info) ولا يُحفظ | لا يُدخل (للعرض فقط) | الترخيص الحالي  |  |
| ملاحظة |  | `message` | نص قصير | اختياري |  | يُحسب آلياً (_compute_info) ولا يُحفظ | لا يُدخل (للعرض فقط) | الترخيص الحالي يظهر بشرط |  |
| رمز الطلب |  | `request_code` | نص قصير | اختياري | GSREQ1.eyJ1IjoiZ29sZGVuLWVycC1jaS0wYjZlNGMxYSIsImMiOiLZhdi32 |  | يُكتب باليد | بيانات للطلب  |  |
| رقم قاعدة البيانات |  | `db_uuid` | نص قصير | اختياري | golden-erp-ci-0b6e4c1a |  | يُكتب باليد | بيانات للطلب  |  |
| اسم الشركة |  | `company_name` | نص قصير | اختياري | مطعم الريف اليمني |  | يُكتب باليد | بيانات للطلب  |  |
| مفتاح الترخيص الجديد |  | `key` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| تفعيل المفتاح | إجراء برمجي `action_apply` | دائماً | لا | يتحقق من مفتاح الترخيص ويحفظه. |  (`gs_license/models/gs_license.py`) |
| إغلاق |  `` | دائماً | لا | زر «إغلاق»: ينفذ الإجراء `None` على «GOLDEN ERP license screen». |  |

#### البحث والفلاتر

- **يُبحث في:** ID


## الإعدادات / تقني

<a id="s65"></a>

### 10.8 أجهزة المستخدم — User Devices

- **المسار:** الإعدادات / تقني / الأمن / أجهزة المستخدم
- **Path:** Settings / Technical / Security / User Devices
- **البيانات:** الجهاز (`res.device`، الجدول `res_device`)
- **عدد السجلات في نسخة الاختبار:** 2
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «الجهاز».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (ع)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون

![أجهزة المستخدم: قائمة السجلات](images/m65_1.jpg)

*الصورة: أجهزة المستخدم — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | المستخدم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users) |
| 4 | النشاط الأول | عمود | تاريخ ووقت |
| 5 | آخر نشاط | عمود | تاريخ ووقت |
| 6 | عنوان IP | عمود | نص قصير |
| 7 | الدولة | عمود | نص قصير |
| 8 | المدينة | عمود | نص قصير |
| 9 | المنصة | عمود | نص قصير؛ يُحسب آلياً (_compute_device_info) ولا يُحفظ |
| 10 | المتصفح | عمود | نص قصير؛ يُحسب آلياً (_compute_device_info) ولا يُحفظ |

![أجهزة المستخدم: السجل](images/m65_2.jpg)

*الصورة: أجهزة المستخدم — السجل*

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Session identifier | Session identifier | `session_identifier` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| User | User | `user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| IP Address | IP Address | `ip_address` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| User Agent | User Agent | `user_agent` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| First Activity | First Activity | `first_activity` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |   |  |
| Last Activity | Last Activity | `last_activity` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |   |  |
| Country | Country | `country` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| City | City | `city` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Platform | Platform | `platform` | نص قصير | اختياري |  | يُحسب آلياً (_compute_device_info) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Browser | Browser | `browser` | نص قصير | اختياري |  | يُحسب آلياً (_compute_device_info) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** ID

<a id="s64"></a>

### 10.9 جلسات المستخدمين — User Sessions

- **المسار:** الإعدادات / تقني / الأمن / جلسات المستخدمين
- **Path:** Settings / Technical / Security / User Sessions
- **البيانات:** الجلسة (`res.session`، الجدول `res_session`)
- **عدد السجلات في نسخة الاختبار:** 2
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «الجلسة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (ع)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / الأمن / أجهزة المستخدم

![جلسات المستخدمين: قائمة السجلات](images/m64_1.jpg)

*الصورة: جلسات المستخدمين — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | معرّف الجلسة | عمود | نص قصير |
| 4 | المستخدم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users) |
| 5 | عنوان IP | عمود | نص قصير؛ يُحسب آلياً (_compute_session_info) ولا يُحفظ |
| 6 | النشاط الأول | عمود | تاريخ ووقت؛ يُحسب آلياً (_compute_session_info) ولا يُحفظ |
| 7 | آخر نشاط | عمود | تاريخ ووقت |

![جلسات المستخدمين: السجل](images/m64_2.jpg)

*الصورة: جلسات المستخدمين — السجل*

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Session identifier | Session identifier | `session_identifier` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| User | User | `user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| First Activity | First Activity | `first_activity` | تاريخ ووقت | اختياري |  | يُحسب آلياً (_compute_session_info) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Last Activity | Last Activity | `last_activity` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |   |  |
| Device | Device | `device_ids` | جدول أسطر تابعة | اختياري |  | من «الجهاز» (res.device)؛ يُحسب آلياً (_compute_session_info) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |

<!--/detail-->
**أسطر «Device»** (الجهاز): Platform (نص قصير)، Browser (نص قصير)، Country (نص قصير)، City (نص قصير)، IP Address (نص قصير)، First Activity (تاريخ ووقت)، Last Activity (تاريخ ووقت)، User Agent (نص قصير)، Current (نعم / لا (مربع اختيار))

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إغلاق |  `` | دائماً | لا | زر «إغلاق»: ينفذ الإجراء `None` على «الجلسة». |  |

#### البحث والفلاتر

- **يُبحث في:** ID

<a id="s63"></a>

### 10.10 صلاحيات الوصول — Access Rights

- **المسار:** الإعدادات / تقني / الأمن / صلاحيات الوصول
- **Path:** Settings / Technical / Security / Access Rights
- **البيانات:** قاعدة (`ir.access`، الجدول `ir_access`)
- **عدد السجلات في نسخة الاختبار:** 1185
- **طرق العرض:** list,kanban,form
- **الهدف:** عرض وإدارة سجلات «قاعدة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): صلاحيات الوصول (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المجموعات؛ الإعدادات / تقني / هيكل قاعدة البيانات / النماذج

![صلاحيات الوصول: قائمة السجلات](images/m63_1.jpg)

*الصورة: صلاحيات الوصول — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | النموذج | عمود | اختيار سجل واحد من شاشة أخرى؛ من «النموذج» (ir.model) |
| 6 | المجموعة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «مجموعات الوصول» (res.groups) |
| 7 | إنشاء | عمود | نعم / لا (مربع اختيار)؛ يُحسب آلياً (<lambda>) ولا يُحفظ؛ يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'الإنشاء' |
| 8 | اقرأ | عمود | نعم / لا (مربع اختيار)؛ يُحسب آلياً (<lambda>) ولا يُحفظ؛ يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'القراءة' |
| 9 | تحديث | عمود | نعم / لا (مربع اختيار)؛ يُحسب آلياً (<lambda>) ولا يُحفظ؛ يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'الكتابة' |
| 10 | حذف | عمود | نعم / لا (مربع اختيار)؛ يُحسب آلياً (<lambda>) ولا يُحفظ؛ يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'إلغاء الربط' |
| 11 | النطاق | عمود | نص قصير؛ لن يُسمح بتنفيذ العمليات إلا على السجلات الواقعة ضمن هذا النطاق |
| 12 | النوع | عمود | قائمة اختيارات ثابتة؛ يُحسب آلياً (_compute_kind) ولا يُحفظ؛ الخيارات: إذن، تقييد؛ يُحدّد ما إذا كانت هذه القاعدة تمنح (إذنًا) أو تفرض (تقييدًا) للوصول إلى النموذج المحدد |

![صلاحيات الوصول: السجل](images/m63_2.jpg)

*الصورة: صلاحيات الوصول — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | تخصيص | زر | زر «تخصيص»: ينفذ الإجراء `customize` على «قاعدة». |
| 2 | العمليات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | المساعدة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الملاحظات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Name | حقل | نص قصير، إلزامي |
| 6 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model) |
| 7 | Group | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «مجموعات الوصول» (res.groups) |
| 8 | إنشاء? | حقل | نعم / لا (مربع اختيار)، اختياري؛ يُحسب آلياً (<lambda>) ولا يُحفظ؛ يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'الإنشاء' |
| 9 | اقرأ? | حقل | نعم / لا (مربع اختيار)، اختياري؛ يُحسب آلياً (<lambda>) ولا يُحفظ؛ يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'القراءة' |
| 10 | تحديث? | حقل | نعم / لا (مربع اختيار)، اختياري؛ يُحسب آلياً (<lambda>) ولا يُحفظ؛ يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'الكتابة' |
| 11 | حذف? | حقل | نعم / لا (مربع اختيار)، اختياري؛ يُحسب آلياً (<lambda>) ولا يُحفظ؛ يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'إلغاء الربط' |

![صلاحيات الوصول: السجل — تبويب «المساعدة»](images/m63_2_1.jpg)

*الصورة: صلاحيات الوصول — السجل — تبويب «المساعدة»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | تخصيص | زر | زر «تخصيص»: ينفذ الإجراء `customize` على «قاعدة». |
| 2 | العمليات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | المساعدة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الملاحظات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Name | حقل | نص قصير، إلزامي |
| 6 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model) |
| 7 | Group | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «مجموعات الوصول» (res.groups) |

![صلاحيات الوصول: السجل — تبويب «الملاحظات»](images/m63_2_2.jpg)

*الصورة: صلاحيات الوصول — السجل — تبويب «الملاحظات»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | تخصيص | زر | زر «تخصيص»: ينفذ الإجراء `customize` على «قاعدة». |
| 2 | العمليات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | المساعدة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الملاحظات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Name | حقل | نص قصير، إلزامي |
| 6 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model) |
| 7 | Group | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «مجموعات الوصول» (res.groups) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |   |  |
| Model | Model | `model_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| Group | Group | `group_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مجموعات الوصول» (res.groups) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| Create | Create | `for_create` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (<lambda>) ولا يُحفظ | لا يُدخل (للعرض فقط) | العمليات  | يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'الإنشاء' |
| Read | Read | `for_read` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (<lambda>) ولا يُحفظ | لا يُدخل (للعرض فقط) | العمليات  | يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'القراءة' |
| Update | Update | `for_write` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (<lambda>) ولا يُحفظ | لا يُدخل (للعرض فقط) | العمليات  | يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'الكتابة' |
| Delete | Delete | `for_unlink` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (<lambda>) ولا يُحفظ | لا يُدخل (للعرض فقط) | العمليات  | يُحدّد ما إذا كانت قاعدة الوصول هذه تنطبق على عملية 'إلغاء الربط' |
| Domain | Domain | `domain` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | العمليات  | لن يُسمح بتنفيذ العمليات إلا على السجلات الواقعة ضمن هذا النطاق |
| Note | Note | `note` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص | الملاحظات  |  |
| Is Standard | Is Standard | `is_standard` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_standard) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | يُحدّد ما إذا كانت قاعدة الوصول هذه معرّفة ضمن وحدة برمجية |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط | لا يُؤخذ في الاعتبار سوى قواعد الوصول النشطة عند التحقق من صلاحيات الوصول. |
| Kind | Kind | `kind` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_kind) ولا يُحفظ؛ الخيارات: إذن، تقييد | لا يُدخل (للعرض فقط) |  يظهر بشرط | يُحدّد ما إذا كانت هذه القاعدة تمنح (إذنًا) أو تفرض (تقييدًا) للوصول إلى النموذج المحدد |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| تخصيص | إجراء برمجي `customize` | بحسب حالة السجل | لا | زر «تخصيص»: ينفذ الإجراء `customize` على «قاعدة». | Customize some access.  If the access comes from a module, deactivate it and edit a copy. (`base/models/ir_access.py`) |

#### البحث والفلاتر

- **يُبحث في:** صلاحية الوصول، Model، Group
- **فلاتر جاهزة:** العمليات، صلاحية كاملة، إنشاء، اقرأ، تحديث، حذف، مُخصص، مؤرشف، المجموعة، النموذج، النوع
- **تجميع حسب:** المجموعة، النموذج، النوع

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_domain` في `base/models/ir_access.py`
- تحقق برمجي `_check_model_name` في `base/models/ir_access.py`

<a id="s121"></a>

### 10.11 أنواع الأنشطة — Activity Types

- **المسار:** الإعدادات / تقني / الأنشطة / أنواع الأنشطة
- **Path:** Settings / Technical / Activities / Activity Types
- **البيانات:** نوع النشاط (`mail.activity.type`، الجدول `mail_activity_type`)
- **عدد السجلات في نسخة الاختبار:** 10
- **طرق العرض:** list,kanban,form
- **الهدف:** عرض وإدارة سجلات «نوع النشاط».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / المدير (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الأنشطة؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / البريد الإلكتروني / قوالب البريد الإلكتروني؛ المحادثات / التهيئة / الأدوار

![أنواع الأنشطة: قائمة السجلات](images/m121_1.jpg)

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
| 9 | النموذج | عمود | قائمة اختيارات ثابتة؛ الخيارات: Mixin لاحتساب الوقت الذي يستغرقه السجل في كل قيمة يمكن لحقل من نوع متعدد إلى واحد أن يحتويها، Thread with suggested subject، أمر التحضير، أمر التفكيك، أمر العمل، أمر شراء، إجراء الخادم، إجراء مجدول، إدارة المرفق الرئيسي للبريد الإلكتروني، إذن مغادرة أو تأخير، استخدام  |
| 10 | المستخدم الافتراضي | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users) |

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

<a id="s122"></a>

### 10.12 خطط النشاط — Activity Plans

- **المسار:** الإعدادات / تقني / الأنشطة / خطط النشاط
- **Path:** Settings / Technical / Activities / Activity Plans
- **البيانات:** خطة النشاط (`mail.activity.plan`، الجدول `mail_activity_plan`)
- **عدد السجلات في نسخة الاختبار:** 2
- **طرق العرض:** list,kanban,form
- **الهدف (من نص المساعدة في الشاشة):** إنشاء خطة نشاط                                                         تُستخدَم خطط الأنشطة لإسناد قائمة من الأنشطة ببضع نقرات فقط                     (مثال: "التهيئة للعمل"، "المتابعة مع الملاء المتوقعين"، "اجتماع بشأن مؤشرات تقدم المشروع"، ...)
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الموظفون / المدير (ع)؛ الموظفون / المدير (تإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الموظفون / الأقسام

![خطط النشاط: قائمة السجلات](images/m122_1.jpg)

*الصورة: خطط النشاط — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | ينطبق على | عمود | اختيار سجل واحد من شاشة أخرى؛ من «النموذج» (ir.model)؛ يُحسب آلياً (_compute_res_model_id) ويُحفظ |
| 6 | عدد الخطوات | عمود | رقم صحيح؛ يُحسب آلياً (_compute_steps_count) ولا يُحفظ |

![خطط النشاط: السجل](images/m122_2.jpg)

*الصورة: خطط النشاط — السجل*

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
| Model | Model | `res_model` | قائمة اختيارات ثابتة | إلزامي |  | الخيارات: أمر التحضير، أمر التفكيك، أمر العمل، أمر شراء، إجراء الخادم، إجراء مجدول، استخدام مركز العمل، الإجازات، الحركة المخزنية، الحساب، الحساب البنكي، الدفع  | يُختار من القائمة المنسدلة |   | حدد نموذجًا إذا كان النشاط يجب أن يكون محددًا لنموذج وغير متاح عند إدارة الأنشطة الخاصة بنماذج أخرى. |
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

<a id="s120"></a>

### 10.13 نظرة عامة على النشاط — Activity Overview

- **المسار:** الإعدادات / تقني / الأنشطة / نظرة عامة على النشاط
- **Path:** Settings / Technical / Activities / Activity Overview
- **البيانات:** النشاط (`mail.activity`، الجدول `mail_activity`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «النشاط».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ الدور / مستخدم بصلاحيات محدودة (تح)؛ الدور / مستخدم بصلاحيات محدودة (ت)؛ الدور / مستخدم بصلاحيات محدودة (إ)؛ الدور / مستخدم بصلاحيات محدودة (ح)
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الأنشطة؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / هيكل قاعدة البيانات / النماذج؛ المحادثات / التهيئة / الأدوار

![نظرة عامة على النشاط: قائمة السجلات](images/m120_1.jpg)

*الصورة: نظرة عامة على النشاط — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الملخص | عمود | نص قصير؛ يُحسب آلياً (_compute_summary) ويُحفظ |
| 5 | المستند | عمود | نص قصير؛ يُحسب آلياً (_compute_res_name) ويُحفظ |
| 6 | تم إسنادها إلى | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users)؛ يُحسب آلياً (_compute_user_id) ويُحفظ |
| 7 | الدور | عمود | اختيار سجل واحد من شاشة أخرى؛ من «يُمثّل الدور في النظام الذي يُستخدم لتصنيف المستخدمين. لكل دور اسم فريد ويمكن ربطه بعدة مستخدمين. يمكن ذكر الأدوار في الرسائل لإعلام كافة المستخدمين المرتبطين.» (res.role)؛ يُحسب آلياً (_compute_role_id) ويُحفظ |
| 8 | تاريخ الاستحقاق | عمود | تاريخ؛ يُحسب آلياً (_compute_date_deadline) ويُحفظ |

![نظرة عامة على النشاط: سجل جديد (لم يُحفظ)](images/m120_2.jpg)

*الصورة: نظرة عامة على النشاط — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | Activity Type | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «نوع النشاط» (mail.activity.type) |
| 4 | الملخص | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_summary) ويُحفظ |
| 5 | Due Date | حقل | تاريخ، إلزامي؛ يُحسب آلياً (_compute_date_deadline) ويُحفظ |
| 6 | تم إسنادها إلى | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «المستخدم» (res.users)؛ يُحسب آلياً (_compute_user_id) ويُحفظ |
| 7 | الدور | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «يُمثّل الدور في النظام الذي يُستخدم لتصنيف المستخدمين. لكل دور اسم فريد ويمكن ربطه بعدة مستخدمين. يمكن ذكر الأدوار في الرسائل لإعلام كافة المستخدمين المرتبطين.» (res.role)؛ يُحسب آلياً (_compute_role_id) ويُحفظ |
| 8 | Note | حقل | نص منسق، اختياري؛ يُحسب آلياً (_compute_note) ويُحفظ |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Action | Action | `activity_category` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من activity_type_id.category؛ الخيارات: لا شيء، رفع المستند، مكالمة هاتفية، الاجتماع | لا يُدخل (للعرض فقط) |  يظهر بشرط | قد تؤدي الإجراءات إلى سلوك معين مثل فتح طريقة عرض التقويم أو وضع علامة "تم" تلقائياً عند تحميل مستند |
| Related Document Model | Related Document Model | `res_model` | نص قصير | اختياري |  | منقول آلياً من res_model_id.model | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Document Model | Document Model | `res_model_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Related Document ID | Related Document ID | `res_id` | مرجع | اختياري |  |  |  |  يظهر بشرط |  |
| المستند | Document Name | `res_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_res_name) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Activity Type | Activity Type | `activity_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | قائمة المهام | من «نوع النشاط» (mail.activity.type) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Summary | Summary | `summary` | نص قصير | اختياري |  | يُحسب آلياً (_compute_summary) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Phone | Phone | `phone` | نص قصير | اختياري |  | يُحسب آلياً (_compute_phone) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Due Date | Due Date | `date_deadline` | تاريخ | إلزامي |  | يُحسب آلياً (_compute_date_deadline) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Assigned to | Assigned to | `user_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «المستخدم» (res.users)؛ يُحسب آلياً (_compute_user_id) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Role | Role | `role_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «يُمثّل الدور في النظام الذي يُستخدم لتصنيف المستخدمين. لكل دور اسم فريد ويمكن ربطه بعدة مستخدمين. يمكن ذكر الأدوار في الرسائل لإعلام كافة المستخدمين المرتبط | لا يُدخل (للعرض فقط) |   |  |
| Note | Note | `note` | نص منسق | اختياري |  | يُحسب آلياً (_compute_note) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| article | إجراء برمجي `action_open_document` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. | Opens the related record based on the model and ID, or activity if user has no access to the related record. (`mail/models/mail_activity.py`) |

#### حالات السجل

متأخر ← اليوم ← المخطط له ← منتهي

#### البحث والفلاتر

- **يُبحث في:** الاسم، Assigned to، Activity Type
- **فلاتر جاهزة:** أنشطتي، To Assign، My Requests، الأنشطة التي لم يتم إسنادها، منتهي، متأخر، اليوم، غدًا، هذا الأسبوع، المستقبل، الموعد النهائي، نموذج المستند، مُسنَد إلى، أنشئ بواسطة، نوع النشاط
- **تجميع حسب:** الموعد النهائي، نموذج المستند، مُسنَد إلى، أنشئ بواسطة، نوع النشاط

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `mail_activity_check_res_id_is_set_if_model`: Activities have to be linked to records with a not null res_id.
- قاعدة في قاعدة البيانات `mail_activity_check_user_id_is_set_if_model`: Activities must be assigned if not attached to a document.
- قاعدة في قاعدة البيانات `mail_activity_unassigned_role_idx`: 

<a id="s30"></a>

### 10.14 إجراءات الخادم — Server Actions

- **المسار:** الإعدادات / تقني / الإجراءات / إجراءات الخادم
- **Path:** Settings / Technical / Actions / Server Actions
- **البيانات:** إجراء الخادم (`ir.actions.server`، الجدول `ir_act_server`)
- **عدد السجلات في نسخة الاختبار:** 164
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «إجراء الخادم».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الأنشطة؛ الإعدادات / المستخدمون والشركات / المجموعات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / الإجراءات / إجراءات الخادم؛ الإعدادات / تقني / البريد الإلكتروني / قوالب البريد الإلكتروني؛ الإعدادات / تقني / المحادثات / الأنواع الفرعية؛ الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / قوالب الرسائل النصية القصيرة؛ الإعدادات / تقني / تشغيل تلقائي / الإجراءات المجدولة؛ الإعدادات / تقني / هيكل قاعدة البيانات / اختيار الحقول؛ الإعدادات / تقني / هيكل قاعدة البيانات / الحقول

![إجراءات الخادم: قائمة السجلات](images/m30_1.jpg)

*الصورة: إجراءات الخادم — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير؛ يُحسب آلياً (_compute_name) ويُحفظ |
| 5 | النموذج | عمود | اختيار سجل واحد من شاشة أخرى؛ من «النموذج» (ir.model)؛ النموذج الذي تجرى فيه إجراءات الخادم. |
| 6 | النوع | عمود | قائمة اختيارات ثابتة؛ الخيارات: تحديث السجل، إنشاء سجل، نسخ السجل، إنشاء نشاط، إرسال رسالة، ملاحظة داخلية، إرسال رسالة نصية قصيرة، إضافة متابعين، إزالة المتابعين، تنفيذ الكود، أرسل إشعارات Webhook، الإجراءات المتعددة؛ نوع إجراء الخادم. القيم التالية متاحة: - 'تحديث السجل': قم بتحديث قيم السجل - 'إنش |
| 7 | الاستخدام | عمود | قائمة اختيارات ثابتة؛ الخيارات: إجراء الخادم، إجراء مجدول |

![إجراءات الخادم: السجل](images/m30_2.jpg)

*الصورة: إجراءات الخادم — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | إزالة الإجراء السياقي | زر | زر «إزالة الإجراء السياقي»: ينفذ الإجراء `unlink_action` على «إجراء الخادم». |
| 2 | رمز | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | المساعدة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الشرح التوضيحي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Action Name | حقل | نص قصير، إلزامي؛ يُحسب آلياً (_compute_name) ويُحفظ |
| 6 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model)؛ النموذج الذي تجرى فيه إجراءات الخادم. |
| 7 | Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: تحديث السجل، إنشاء سجل، نسخ السجل، إنشاء نشاط، إرسال رسالة، ملاحظة داخلية، إرسال رسالة نصية قصيرة، إضافة متابعين، إزالة المتابعين، تنفيذ الكود، أرسل إشعارات Webhook، الإجراءات المتعددة؛ نوع إجراء الخادم. القيم التالية متاحة: - 'تحديث السجل': قم بتحديث قيم السج |
| 8 | Python Code | حقل | نص طويل، اختياري؛ اكتب كود بايثون سيتمكن الإجراء من تنفيذه. بعض المتغيرات متاحة للاستخدام؛ وستجد المساعدة فيما يتعلق بكيفية الكتابة بلغة بايثون في علامة تبويب المساعدة. |

![إجراءات الخادم: السجل — تبويب «المساعدة»](images/m30_2_1.jpg)

*الصورة: إجراءات الخادم — السجل — تبويب «المساعدة»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | إزالة الإجراء السياقي | زر | زر «إزالة الإجراء السياقي»: ينفذ الإجراء `unlink_action` على «إجراء الخادم». |
| 2 | رمز | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | المساعدة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الشرح التوضيحي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Action Name | حقل | نص قصير، إلزامي؛ يُحسب آلياً (_compute_name) ويُحفظ |
| 6 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model)؛ النموذج الذي تجرى فيه إجراءات الخادم. |
| 7 | Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: تحديث السجل، إنشاء سجل، نسخ السجل، إنشاء نشاط، إرسال رسالة، ملاحظة داخلية، إرسال رسالة نصية قصيرة، إضافة متابعين، إزالة المتابعين، تنفيذ الكود، أرسل إشعارات Webhook، الإجراءات المتعددة؛ نوع إجراء الخادم. القيم التالية متاحة: - 'تحديث السجل': قم بتحديث قيم السج |

![إجراءات الخادم: السجل — تبويب «الشرح التوضيحي»](images/m30_2_2.jpg)

*الصورة: إجراءات الخادم — السجل — تبويب «الشرح التوضيحي»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | إزالة الإجراء السياقي | زر | زر «إزالة الإجراء السياقي»: ينفذ الإجراء `unlink_action` على «إجراء الخادم». |
| 2 | رمز | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | المساعدة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الشرح التوضيحي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Action Name | حقل | نص قصير، إلزامي؛ يُحسب آلياً (_compute_name) ويُحفظ |
| 6 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model)؛ النموذج الذي تجرى فيه إجراءات الخادم. |
| 7 | Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: تحديث السجل، إنشاء سجل، نسخ السجل، إنشاء نشاط، إرسال رسالة، ملاحظة داخلية، إرسال رسالة نصية قصيرة، إضافة متابعين، إزالة المتابعين، تنفيذ الكود، أرسل إشعارات Webhook، الإجراءات المتعددة؛ نوع إجراء الخادم. القيم التالية متاحة: - 'تحديث السجل': قم بتحديث قيم السج |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Automated Name | Automated Name | `automated_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_name) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Action Name | Action Name | `name` | نص قصير | إلزامي |  | يُحسب آلياً (_compute_name) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Model | Model | `model_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط | النموذج الذي تجرى فيه إجراءات الخادم. |
| Allowed Groups | Allowed Groups | `group_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعات الوصول» (res.groups) | يُختار واحد أو أكثر من القائمة |   | المجموعات التي يمكنها تنفيذ إجراء الخادم. اتركها فارغة للسماح للجميع. |
| Allowed states | Allowed states | `allowed_states` | بيانات JSON | اختياري |  | يُحسب آلياً (_compute_allowed_states) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Type | Type | `state` | قائمة اختيارات ثابتة | إلزامي |  | الخيارات: تحديث السجل، إنشاء سجل، نسخ السجل، إنشاء نشاط، إرسال رسالة، ملاحظة داخلية، إرسال رسالة نصية قصيرة، إضافة متابعين، إزالة المتابعين، تنفيذ الكود، أرسل إ | يُختار من القائمة المنسدلة |   | نوع إجراء الخادم. القيم التالية متاحة: - 'تحديث السجل': قم بتحديث قيم السجل - 'إنشاء نشاط': أنشئ نشاطاً (المناقشة) - 'إرسال بريد إلكتروني': قم بنشر رسالة أو ملاحظة أو أرسل بريداً إلكترونياً (المناقشة) - 'إرسال الرسائل النصية القصيرة': قم بإرسال الرسائل النصية  |
| Warning | Warning | `warning` | نص طويل | اختياري |  | يُحسب آلياً (_compute_warning) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Value Type | Value Type | `evaluation_type` | قائمة اختيارات ثابتة | اختياري | تحديث | الخيارات: تحديث، تسلسل، احتساب | يُختار من القائمة المنسدلة |   |  |
| Property to Update | Property to Update | `update_property` | نص قصير | اختياري |  | يُحسب آلياً (_compute_crud_relations) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Field to Update Path | Field to Update Path | `update_path` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد |   | مسار للحقل الذي يجب تحديثه. مثال: 'partner_id.name' |
| Field to Update | Field to Update | `update_field_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «حقل» (ir.model.fields)؛ يُحسب آلياً (_compute_crud_relations) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Update Related Model | Update Related Model | `update_related_model_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «النموذج» (ir.model)؛ يُحسب آلياً (_compute_crud_relations) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Many2many Operations | Many2many Operations | `update_m2m_operation` | قائمة اختيارات ثابتة | إلزامي بشرط | جاري إضافة | الخيارات: جاري إضافة، جاري الإزالة، التعيين إلى، جاري المسح | يُختار من القائمة المنسدلة |  يظهر بشرط |  |
| قيمة العميل | Value | `value` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |  يظهر بشرط | بالنسبة لتعابير بايثون، قد يحتوي هذا الحقل على تعبير بايثون بوسعه استخدام نفس القيم لحقل الكود في إجراء الخادم. مثال: `env.user.name` لتعيين اسم المستخدم الحالي كالقيمة أو `record.id` لتعيين معرف السجل الذي يعمل فيه الإجراء.  بالنسبة إلى القيم الثابتة، سيتم اس |
| قيمة العميل | Html Value | `html_value` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص |  يظهر بشرط |  |
| Sequence to use | Sequence to use | `sequence_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «تسلسل» (ir.sequence) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| قيمة العميل | Record | `resource_ref` | مرجع لسجل | اختياري |  |  |  |  يظهر بشرط |  |
| Custom Value | Custom Value | `selection_value` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «اختيار الحقول» (ir.model.fields.selection) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Property Selection | Property Selection | `property_selection` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط |  |
| Boolean Value | Boolean Value | `update_boolean_value` | قائمة اختيارات ثابتة | إلزامي بشرط | نعم (صحيح) | الخيارات: نعم (صحيح)، لا (خطأ) | يُختار من القائمة المنسدلة |  يظهر بشرط |  |
| Record to Create | Record to Create | `crud_model_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «النموذج» (ir.model)؛ يُحسب آلياً (_compute_crud_relations) ويُحفظ | لا يُدخل (للعرض فقط) |   | حدد نوع السجل الذي يجب أن يتم إنشاؤه. قم بإعداد هذا الحقل فقط لتحديد نموذج مختلف عن النموذج الأساسي. |
| Link Field | Link Field | `link_field_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «حقل» (ir.model.fields) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   | حدد الحقل المستخدَم لربط السجل المُنشأ حديثاً في السجل المستخدَم من قِبَل إجراء الخادم. |
| رابط URL | Webhook URL | `webhook_url` | نص قصير | اختياري |  |  | يُكتب باليد |   | رابط URL الذي سيتم إرسال طلب النشر إليه. |
| الحقول | Webhook Fields | `webhook_field_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «حقل» (ir.model.fields) | يُختار واحد أو أكثر من القائمة |   | حقول لإرسال طلب POST. يتم دائماً إرسال معرف ونموذج السجل كـ '_id' و '_model'. يتم إرسال اسم الإجراء الذي قام بتشغيل webhook كـ as '_name'. |
| حمولة العينة | Sample Payload | `webhook_sample_payload` | نص طويل | اختياري |  | يُحسب آلياً (_compute_webhook_sample_payload) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Child Actions | Child Actions | `child_ids` | جدول أسطر تابعة | اختياري |  | من «إجراء الخادم» (ir.actions.server) | «إضافة سطر» داخل الجدول |   | إجراءات الخادم الفرعية التي سوف يتم تنفيذها. لاحظ أن القيمة المُعادة من إجراء الإعادة الأخير ستستخدم كقيمة معادة عامة. |
| Activity Plan | Activity Plan | `activity_plan_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «خطة النشاط» (mail.activity.plan)؛ يُحسب آلياً (_compute_activity_plan_id) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Activity Type | Activity Type | `activity_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «نوع النشاط» (mail.activity.type)؛ يُحسب آلياً (_compute_activity_type_id) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Summary | Summary | `activity_summary` | نص قصير | اختياري |  | منقول آلياً من activity_ids.summary | لا يُدخل (للعرض فقط) |   |  |
| Due In | Due In | `activity_date_deadline_range` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_activity_date_deadline_range) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Due type | Due type | `activity_date_deadline_range_type` | قائمة اختيارات ثابتة | إلزامي بشرط |  | يُحسب آلياً (_compute_activity_date_deadline_range_type) ويُحفظ؛ الخيارات: الأيام، أسابيع، شهور | لا يُدخل (للعرض فقط) |   |  |
| User Type | User Type | `activity_user_type` | قائمة اختيارات ثابتة | إلزامي بشرط |  | يُحسب آلياً (_compute_activity_user_type) ويُحفظ؛ الخيارات: مستخدم معين، Specific Role، Dynamic User | لا يُدخل (للعرض فقط) |   | استخدم القيمة 'مستخدم محدد' لتعيين نفس المستخدم على النشاط التالي. واستخدم 'مستخدم ديناميكي' لتحديد اسم حقل المستخدم المراد من السجل. |
| User Field | User Field | `activity_user_field_name` | نص قصير | إلزامي بشرط |  | يُحسب آلياً (_compute_activity_user_field_name) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Responsible | Responsible | `activity_user_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «المستخدم» (res.users)؛ يُحسب آلياً (_compute_activity_user_id) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Responsible Role | Responsible Role | `activity_role_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «يُمثّل الدور في النظام الذي يُستخدم لتصنيف المستخدمين. لكل دور اسم فريد ويمكن ربطه بعدة مستخدمين. يمكن ذكر الأدوار في الرسائل لإعلام كافة المستخدمين المرتبط | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Note | Note | `activity_note` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص |   |  |
| Followers Type | Followers Type | `followers_type` | قائمة اختيارات ثابتة | إلزامي بشرط |  | يُحسب آلياً (_compute_followers_type) ويُحفظ؛ الخيارات: متابعين محددين، المتابعون الديناميكيون | لا يُدخل (للعرض فقط) |   | - متابعون محددون: حدد جهات اتصال محددة لإضافتها/إزالتها من متابعي السجل.             - المتابعون الديناميكيون: ستتم إضافة/إزالة كافة جهات الاتصال الخاصة بحقل السجل المختار من قائمة المتابعين. |
| المتابعين | Partner | `partner_ids` | اختيار عدة سجلات (وسوم) | إلزامي بشرط |  | من «جهة الاتصال» (res.partner)؛ يُحسب آلياً (_compute_followers_info) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Followers Field | Followers Field | `followers_partner_field_name` | نص قصير | إلزامي بشرط |  | يُحسب آلياً (_compute_followers_info) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Subscriptions | Subscriptions | `subtype_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «Message Subtype» (mail.message.subtype) | يُختار واحد أو أكثر من القائمة |  يظهر بشرط |  |
| القالب | Mail Template | `template_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «قالب البريد الإلكتروني» (mail.template)؛ يُحسب آلياً (_compute_template_id) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Subscribe Recipients | Subscribe Recipients | `mail_post_autofollow` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_mail_post_autofollow) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Internal Note | Internal Note | `log_note_note` | نص منسق | إلزامي بشرط |  | يُحسب آلياً (_compute_log_note_note) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| القالب | SMS Template | `sms_template_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «قوالب الرسائل النصية القصيرة» (sms.template)؛ يُحسب آلياً (_compute_sms_template_id) ويُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Python Code | Python Code | `code` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | رمز يظهر بشرط | اكتب كود بايثون سيتمكن الإجراء من تنفيذه. بعض المتغيرات متاحة للاستخدام؛ وستجد المساعدة فيما يتعلق بكيفية الكتابة بلغة بايثون في علامة تبويب المساعدة. |
| Explanation | Explanation | `explanation` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الشرح التوضيحي  | وصف تفصيلي يوضح الوظيفة الفعلية لهذا الإجراء |
| Binding Model | Binding Model | `binding_model_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |  يظهر بشرط | عند تعيين قيمة سيكون هذا الإجراء متاحًا في الشريط الجانبي للنموذج. |
| Model Name | Model Name | `model_name` | نص قصير | اختياري |  | منقول آلياً من model_id.model | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Show Code History | Show Code History | `show_code_history` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_show_code_history) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Parent Action | Parent Action | `parent_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «إجراء الخادم» (ir.actions.server) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Scheduled Action | Scheduled Action | `ir_cron_ids` | جدول أسطر تابعة | اختياري |  | من «إجراء مجدول» (ir.cron) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Available Models | Available Models | `available_model_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «النموذج» (ir.model)؛ يُحسب آلياً (_compute_available_model_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Value Field To Show | Value Field To Show | `value_field_to_show` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_value_field_to_show) ولا يُحفظ؛ الخيارات: قيمة، html_value، sequence_id، المرجع، update_boolean_value، selection_value، property_selection | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Target Model Name | Target Model Name | `crud_model_name` | نص قصير | اختياري |  | منقول آلياً من crud_model_id.model | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Has Activity Plans | Has Activity Plans | `has_activity_plans` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_has_activity_plans) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Has on demand responsible | Has on demand responsible | `activity_plan_has_user_on_demand` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من activity_plan_id.has_user_on_demand | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إنشاء إجراء سياقي | إجراء برمجي `create_action` | بحسب حالة السجل | لا | زر «إنشاء إجراء سياقي»: ينشئ سجلاً. | Create a contextual action for each server action. (`base/models/ir_actions.py`) |
| إزالة الإجراء السياقي | إجراء برمجي `unlink_action` | بحسب حالة السجل | لا | زر «إزالة الإجراء السياقي»: ينفذ الإجراء `unlink_action` على «إجراء الخادم». | Remove the contextual actions created for the server actions. (`base/models/ir_actions.py`) |
| تشغيل | إجراء برمجي `run` | بحسب حالة السجل | لا | زر «تشغيل»: ينفذ الإجراء `run` على «إجراء الخادم». | Runs the server action. For each server action, the :samp:`_run_action_{TYPE}[_multi]` method is called. This allows easy overriding of the server actions.  The ``_multi`` suffix means the runner can operate on multiple records, otherwise if there are multiple records the runner will be called once  (`base/models/ir_actions.py`) |
| سجل الكود | إجراء برمجي `history_wizard_action` | بحسب حالة السجل | لا | زر «سجل الكود»: ينفذ الإجراء `history_wizard_action` على «إجراء الخادم». |  (`base/models/ir_actions.py`) |
| database | إجراء برمجي `action_open_parent_action` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`base/models/ir_actions.py`) |
| refresh | إجراء برمجي `action_open_scheduled_action` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`base/models/ir_actions.py`) |

#### حالات السجل

تحديث السجل ← إنشاء سجل ← نسخ السجل ← إنشاء نشاط ← إرسال رسالة ← ملاحظة داخلية ← إرسال رسالة نصية قصيرة ← إضافة متابعين ← إزالة المتابعين ← تنفيذ الكود ← أرسل إشعارات Webhook ← الإجراءات المتعددة

#### البحث والفلاتر

- **يُبحث في:** إجراء الخادم، Model، Type
- **فلاتر جاهزة:** الإجراءات الإدارية، نوع الإجراء، النموذج، الاستخدام
- **تجميع حسب:** نوع الإجراء، النموذج، الاستخدام

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_activity_plan_and_type` في `mail/models/ir_actions_server.py`
- تحقق برمجي `_check_children` في `base/models/ir_actions.py`
- تحقق برمجي `_check_path` في `base/models/ir_actions.py`
- تحقق برمجي `_check_python_code` في `base/models/ir_actions.py`
- قاعدة في قاعدة البيانات `ir_act_server_path_unique`: Path to show in the URL must be unique! Please choose another one.

<a id="s29"></a>

### 10.15 إجراءات العميل — Client Actions

- **المسار:** الإعدادات / تقني / الإجراءات / إجراءات العميل
- **Path:** Settings / Technical / Actions / Client Actions
- **البيانات:** إجراء العميل (`ir.actions.client`، الجدول `ir_act_client`)
- **عدد السجلات في نسخة الاختبار:** 21
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «إجراء العميل».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)

![إجراءات العميل: قائمة السجلات](images/m29_1.jpg)

*الصورة: إجراءات العميل — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اسم الإجراء | عمود | نص قصير |
| 5 | وسم إجراء العميل | عمود | نص قصير؛ سلسلة عشوائية، يتم تفسيرها بواسطة العميل بناءً على احتياجاته الخاصة ورغباته. لا يوجد مخزن إيداع مركزي للوسوم عبر العملاء. |

![إجراءات العميل: السجل](images/m29_2.jpg)

*الصورة: إجراءات العميل — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Action Name | حقل | نص قصير، إلزامي |
| 2 | External ID | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_xml_id) ولا يُحفظ |
| 3 | Binding Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: إجراء، التقرير |
| 4 | Client action tag | حقل | نص قصير، إلزامي؛ سلسلة عشوائية، يتم تفسيرها بواسطة العميل بناءً على احتياجاته الخاصة ورغباته. لا يوجد مخزن إيداع مركزي للوسوم عبر العملاء. |
| 5 | Action Type | حقل | نص قصير، إلزامي |
| 6 | Target Window | حقل | قائمة اختيارات ثابتة، اختياري؛ الخيارات: النافذة الحالية، نافذة جديدة، ملء الشاشة، الإجراء الرئيسي للنافذة الحالية |
| 7 | Context Value | حقل | نص قصير، إلزامي؛ قاموس السياق كتعبير بايثون، يُترك فارغًا افتراضيًا: (القيمة الافتراضية: {}) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Action Name | Action Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| معرف خارجي | External ID | `xml_id` | نص قصير | اختياري |  | يُحسب آلياً (_compute_xml_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Binding Type | Binding Type | `binding_type` | قائمة اختيارات ثابتة | إلزامي | إجراء | الخيارات: إجراء، التقرير | يُختار من القائمة المنسدلة |   |  |
| Client action tag | Client action tag | `tag` | نص قصير | إلزامي |  |  | يُكتب باليد |   | سلسلة عشوائية، يتم تفسيرها بواسطة العميل بناءً على احتياجاته الخاصة ورغباته. لا يوجد مخزن إيداع مركزي للوسوم عبر العملاء. |
| Action Type | Action Type | `type` | نص قصير | إلزامي | ir.actions.client |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |   |  |
| Target Window | Target Window | `target` | قائمة اختيارات ثابتة | اختياري | النافذة الحالية | الخيارات: النافذة الحالية، نافذة جديدة، ملء الشاشة، الإجراء الرئيسي للنافذة الحالية | يُختار من القائمة المنسدلة |   |  |
| Context Value | Context Value | `context` | نص قصير | إلزامي | {} |  | يُكتب باليد |   | قاموس السياق كتعبير بايثون، يُترك فارغًا افتراضيًا: (القيمة الافتراضية: {}) |
| Action Description | Action Description | `help` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص | المساعدة  | نص مساعد اختياري للمستخدمين يشمل وصفًا للعرض المستهدف. مثال: طريقة الاستخدام، والغرض من الإنشاء. |
| Explanation | Explanation | `explanation` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الشرح التوضيحي  | وصف تفصيلي يوضح الوظيفة الفعلية لهذا الإجراء |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Action Name

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_path` في `base/models/ir_actions.py`
- قاعدة في قاعدة البيانات `ir_act_client_path_unique`: Path to show in the URL must be unique! Please choose another one.

<a id="s28"></a>

### 10.16 إجراءات النافذة — Window Actions

- **المسار:** الإعدادات / تقني / الإجراءات / إجراءات النافذة
- **Path:** Settings / Technical / Actions / Window Actions
- **البيانات:** نافذة الإجراء (`ir.actions.act_window`، الجدول `ir_act_window`)
- **عدد السجلات في نسخة الاختبار:** 523
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «نافذة الإجراء».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المجموعات؛ الإعدادات / تقني / واجهة المستخدم / أدوات العرض

![إجراءات النافذة: قائمة السجلات](images/m28_1.jpg)

*الصورة: إجراءات النافذة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اسم الإجراء | عمود | نص قصير |
| 5 | الكائن المستهدف | عمود | نص قصير؛ اسم نموذج الكائن الذي سيتم فتحه في نافذة العرض |
| 6 | عرض المرجع. | عمود | اختيار سجل واحد من شاشة أخرى؛ من «أداة العرض» (ir.ui.view) |
| 7 | قيمة النطاق | عمود | نص قصير؛ حقل اختياري يقوم بتصفية البيانات المستهدفة كتعبير Python |
| 8 | قيمة السياق | عمود | نص قصير؛ قاموس السياق كتعبير بايثون، يُترك فارغًا افتراضيًا: (القيمة الافتراضية: {}) |

![إجراءات النافذة: السجل](images/m28_2.jpg)

*الصورة: إجراءات النافذة — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الإعدادات العامة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 2 | الظهور | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | Action Name | حقل | نص قصير، إلزامي |
| 4 | External ID | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_xml_id) ولا يُحفظ |
| 5 | Destination Model | حقل | نص قصير، إلزامي؛ اسم نموذج الكائن الذي سيتم فتحه في نافذة العرض |
| 6 | Action Type | حقل | نص قصير، إلزامي |
| 7 | Target Window | حقل | قائمة اختيارات ثابتة، اختياري؛ الخيارات: النافذة الحالية، نافذة جديدة، ملء الشاشة، الإجراء الرئيسي للنافذة الحالية |
| 8 | التخزين المؤقت للبيانات? | حقل | نعم / لا (مربع اختيار)، اختياري؛ في حالة تفعيل هذا الإجراء، سيؤدي ذلك إلى تخزين البيانات ذات الصلة المستخدمة في طرق عرض القائمة وكانبان والاستمارة بشكل مؤقت بهدف زيادة سرعة التحميل |
| 9 | View Mode | حقل | نص قصير، إلزامي؛ قائمة تُفصل عناصرها بفواصل تحتوي على طرق العرض المسموح بها. مثال: 'استمارة'، 'قائمة'، 'تقويم'، إلخ. (القيمة الافتراضية: قائمة، استمارة) |
| 10 | Mobile View Mode | حقل | نص قصير، اختياري؛ وضع العرض الأول على الهاتف المحمول وبيئات الشاعات الصغيرة (default='kanban'). إذا تعذر العثور عليه بين نماذج العرض المتاحة، يتم استخدام نفس الوضع للشاشة العريضة) |
| 11 | Search View Ref. | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «أداة العرض» (ir.ui.view) |
| 12 | Context Value | حقل | نص قصير، إلزامي؛ قاموس السياق كتعبير بايثون، يُترك فارغًا افتراضيًا: (القيمة الافتراضية: {}) |
| 13 | Limit | حقل | رقم صحيح، اختياري؛ الحد الافتراضي لطريقة عرض القائمة |
| 14 | تصفية | حقل | نعم / لا (مربع اختيار)، اختياري |
| 15 | No of Views | حقل | جدول أسطر تابعة، اختياري؛ من «ir.actions.act_window.view» (ir.actions.act_window.view) |

![إجراءات النافذة: السجل — تبويب «الظهور»](images/m28_2_1.jpg)

*الصورة: إجراءات النافذة — السجل — تبويب «الظهور»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الإعدادات العامة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 2 | الظهور | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | Action Name | حقل | نص قصير، إلزامي |
| 4 | External ID | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_xml_id) ولا يُحفظ |
| 5 | Destination Model | حقل | نص قصير، إلزامي؛ اسم نموذج الكائن الذي سيتم فتحه في نافذة العرض |
| 6 | Action Type | حقل | نص قصير، إلزامي |
| 7 | Target Window | حقل | قائمة اختيارات ثابتة، اختياري؛ الخيارات: النافذة الحالية، نافذة جديدة، ملء الشاشة، الإجراء الرئيسي للنافذة الحالية |
| 8 | التخزين المؤقت للبيانات? | حقل | نعم / لا (مربع اختيار)، اختياري؛ في حالة تفعيل هذا الإجراء، سيؤدي ذلك إلى تخزين البيانات ذات الصلة المستخدمة في طرق عرض القائمة وكانبان والاستمارة بشكل مؤقت بهدف زيادة سرعة التحميل |
| 9 | Groups | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «مجموعات الوصول» (res.groups) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Action Name | Action Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| معرف خارجي | External ID | `xml_id` | نص قصير | اختياري |  | يُحسب آلياً (_compute_xml_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| المسار | Path to show in the URL | `path` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| الكائن | Destination Model | `res_model` | نص قصير | إلزامي |  |  | يُكتب باليد |   | اسم نموذج الكائن الذي سيتم فتحه في نافذة العرض |
| Action Usage | Action Usage | `usage` | نص قصير | اختياري |  |  | يُكتب باليد |   | يُستخدم لتصفية القائمة و الإجراءات الرئيسية من استمارة المستخدم. |
| Action Type | Action Type | `type` | نص قصير | إلزامي | ir.actions.act_window |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |   |  |
| Target Window | Target Window | `target` | قائمة اختيارات ثابتة | اختياري | النافذة الحالية | الخيارات: النافذة الحالية، نافذة جديدة، ملء الشاشة، الإجراء الرئيسي للنافذة الحالية | يُختار من القائمة المنسدلة |   |  |
| Data Caching | Data Caching | `cache` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   | في حالة تفعيل هذا الإجراء، سيؤدي ذلك إلى تخزين البيانات ذات الصلة المستخدمة في طرق عرض القائمة وكانبان والاستمارة بشكل مؤقت بهدف زيادة سرعة التحميل |
| View Mode | View Mode | `view_mode` | نص قصير | إلزامي | list,form |  | يُكتب باليد | الإعدادات العامة / أدوات العرض  | قائمة تُفصل عناصرها بفواصل تحتوي على طرق العرض المسموح بها. مثال: 'استمارة'، 'قائمة'، 'تقويم'، إلخ. (القيمة الافتراضية: قائمة، استمارة) |
| Mobile View Mode | Mobile View Mode | `mobile_view_mode` | نص قصير | اختياري | kanban |  | يُكتب باليد | الإعدادات العامة / أدوات العرض  | وضع العرض الأول على الهاتف المحمول وبيئات الشاعات الصغيرة (default='kanban'). إذا تعذر العثور عليه بين نماذج العرض المتاحة، يتم استخدام نفس الوضع للشاشة العريضة) |
| View Ref. | View Ref. | `view_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «أداة العرض» (ir.ui.view) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | الإعدادات العامة / أدوات العرض  |  |
| Search View Ref. | Search View Ref. | `search_view_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «أداة العرض» (ir.ui.view) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | الإعدادات العامة / أدوات العرض  |  |
| Domain Value | Domain Value | `domain` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات العامة / التصفية  | حقل اختياري يقوم بتصفية البيانات المستهدفة كتعبير Python |
| Context Value | Context Value | `context` | نص قصير | إلزامي | {} |  | يُكتب باليد | الإعدادات العامة / التصفية  | قاموس السياق كتعبير بايثون، يُترك فارغًا افتراضيًا: (القيمة الافتراضية: {}) |
| Limit | Limit | `limit` | رقم صحيح | اختياري | 80 |  | يُكتب رقماً | الإعدادات العامة / التصفية  | الحد الافتراضي لطريقة عرض القائمة |
| Filter | Filter | `filter` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الإعدادات العامة / التصفية  |  |
| Action Description | Action Description | `help` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص | الإعدادات العامة / المساعدة  | نص مساعد اختياري للمستخدمين يشمل وصفًا للعرض المستهدف. مثال: طريقة الاستخدام، والغرض من الإنشاء. |
| No of Views | No of Views | `view_ids` | جدول أسطر تابعة | اختياري |  | من «ir.actions.act_window.view» (ir.actions.act_window.view) | «إضافة سطر» داخل الجدول | الإعدادات العامة / أدوات العرض  |  |
| Groups | Groups | `group_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعات الوصول» (res.groups) | يُختار واحد أو أكثر من القائمة | الظهور  |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** إجراء
- **فلاتر جاهزة:** نموذج الربط، النافذة المستهدفة
- **تجميع حسب:** نموذج الربط، النافذة المستهدفة

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_model` في `base/models/ir_actions.py`
- تحقق برمجي `_check_path` في `base/models/ir_actions.py`
- تحقق برمجي `_check_view_mode` في `base/models/ir_actions.py`
- قاعدة في قاعدة البيانات `ir_act_window_path_unique`: Path to show in the URL must be unique! Please choose another one.

<a id="s26"></a>

### 10.17 الإجراءات — Actions

- **المسار:** الإعدادات / تقني / الإجراءات / الإجراءات
- **Path:** Settings / Technical / Actions / Actions
- **البيانات:** إجراء (`ir.actions.actions`، الجدول `ir_actions`)
- **عدد السجلات في نسخة الاختبار:** 759
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «إجراء».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)

![الإجراءات: قائمة السجلات](images/m26_1.jpg)

*الصورة: الإجراءات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اسم الإجراء | عمود | نص قصير |
| 5 | نوع الإجراء | عمود | نص قصير |

![الإجراءات: السجل](images/m26_2.jpg)

*الصورة: الإجراءات — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Action Type | حقل | نص قصير، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Action Name | Action Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Action Type | Action Type | `type` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Explanation | Explanation | `explanation` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الشرح التوضيحي  | وصف تفصيلي يوضح الوظيفة الفعلية لهذا الإجراء |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** إجراء
- **فلاتر جاهزة:** نوع الإجراء، نوع الربط، نموذج الربط
- **تجميع حسب:** نوع الإجراء، نوع الربط، نموذج الربط

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_path` في `base/models/ir_actions.py`
- قاعدة في قاعدة البيانات `ir_actions_path_unique`: Path to show in the URL must be unique! Please choose another one.

<a id="s31"></a>

### 10.18 الإجراءات المضمنة — Embedded Actions

- **المسار:** الإعدادات / تقني / الإجراءات / الإجراءات المضمنة
- **Path:** Settings / Technical / Actions / Embedded Actions
- **البيانات:** إجراء مضمن (`ir.embedded.actions`، الجدول `ir_embedded_actions`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «إجراء مضمن».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (عإ)؛ الدور / مستخدم بصلاحيات محدودة (تح)؛ المنصب / المدير (تح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المجموعات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / الإجراءات / إجراءات النافذة؛ الإعدادات / تقني / الإجراءات / الإجراءات؛ الإعدادات / تقني / واجهة المستخدم / التصفية التي يحددها المستخدم

![الإجراءات المضمنة: قائمة السجلات](images/m31_1.jpg)

*الصورة: الإجراءات المضمنة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | الإجراء الرئيسي | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نافذة الإجراء» (ir.actions.act_window) |
| 6 | إجراء | عمود | اختيار سجل واحد من شاشة أخرى؛ من «إجراء» (ir.actions.actions) |
| 7 | المستخدم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users)؛ إجراء مضمن خاص بالمستخدم. إذا تم تركه فارغاً، فسيصبح إجراءاً ضمنياً مشتركاً |

![الإجراءات المضمنة: سجل جديد (لم يُحفظ)](images/m31_2.jpg)

*الصورة: الإجراءات المضمنة — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | الاسم | حقل | نص قصير، اختياري |
| 4 | الإجراء الرئيسي | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «نافذة الإجراء» (ir.actions.act_window) |
| 5 | إجراء | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «إجراء» (ir.actions.actions) |
| 6 | المستخدم? | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «المستخدم» (res.users)؛ إجراء مضمن خاص بالمستخدم. إذا تم تركه فارغاً، فسيصبح إجراءاً ضمنياً مشتركاً |
| 7 | تصفية? | حقل | جدول أسطر تابعة، اختياري؛ من «تصفية» (ir.filters)؛ الفلتر الافتراضي للإجراء المضمن (إذا لم يكن هناك أي إجراء، فسيكون بلا فلاتر) |
| 8 | تسلسل | حقل | رقم صحيح، اختياري |
| 9 | قابل للحذف | حقل | نعم / لا (مربع اختيار)، اختياري؛ يُحسب آلياً (_compute_is_deletable) ولا يُحفظ |
| 10 | نافذة العرض الافتراضية? | حقل | نص قصير، اختياري؛ نافذة العرض الافتراضية (إذا لم تكن هناك واحدة محددة، سيتم استخدام نافذة العرض الافتراضية للإجراء) |
| 11 | النموذج الرئيسي النشط | حقل | نص قصير، إلزامي |
| 12 | النطاق? | حقل | نص قصير، اختياري؛ نطاق يتم تطبيقه إلى المعرّف النشط للنموذج الأساسي |
| 13 | المجموعات? | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «مجموعات الوصول» (res.groups)؛ المجموعات التي يمكنها تنفيذ الإجراء المضمن. اتركها فارغة للسماح للجميع. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Parent Action | Parent Action | `parent_action_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «نافذة الإجراء» (ir.actions.act_window) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Action | Action | `action_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «إجراء» (ir.actions.actions) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| User | User | `user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   | إجراء مضمن خاص بالمستخدم. إذا تم تركه فارغاً، فسيصبح إجراءاً ضمنياً مشتركاً |
| Filter | Filter | `filter_ids` | جدول أسطر تابعة | اختياري |  | من «تصفية» (ir.filters) | «إضافة سطر» داخل الجدول |   | الفلتر الافتراضي للإجراء المضمن (إذا لم يكن هناك أي إجراء، فسيكون بلا فلاتر) |
| Sequence | Sequence | `sequence` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   |  |
| Is Deletable | Is Deletable | `is_deletable` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_deletable) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Default View | Default View | `default_view_mode` | نص قصير | اختياري |  |  | يُكتب باليد |   | نافذة العرض الافتراضية (إذا لم تكن هناك واحدة محددة، سيتم استخدام نافذة العرض الافتراضية للإجراء) |
| Active Parent Model | Active Parent Model | `parent_res_model` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Domain | Domain | `domain` | نص قصير | اختياري | [] |  | يُكتب باليد |   | نطاق يتم تطبيقه إلى المعرّف النشط للنموذج الأساسي |
| Groups | Groups | `groups_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعات الوصول» (res.groups) | يُختار واحد أو أكثر من القائمة |   | المجموعات التي يمكنها تنفيذ الإجراء المضمن. اتركها فارغة للسماح للجميع. |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `ir_embedded_actions_check_only_one_action_defined`: Constraint to ensure that either an XML action or a python_method is defined, but not both.
- قاعدة في قاعدة البيانات `ir_embedded_actions_check_python_method_requires_name`: Constraint to ensure that if a python_method is defined, then the name must also be defined.

<a id="s33"></a>

### 10.19 القيم الافتراضية التي يحددها المستخدم — User-defined Defaults

- **المسار:** الإعدادات / تقني / الإجراءات / القيم الافتراضية التي يحددها المستخدم
- **Path:** Settings / Technical / Actions / User-defined Defaults
- **البيانات:** القيمة الافتراضية (`ir.default`، الجدول `ir_default`)
- **عدد السجلات في نسخة الاختبار:** 22
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «القيمة الافتراضية».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ الدور / مستخدم بصلاحيات محدودة (تإح)؛ المنصب / المدير (تإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / هيكل قاعدة البيانات / الحقول

![القيم الافتراضية التي يحددها المستخدم: قائمة السجلات](images/m33_1.jpg)

*الصورة: القيم الافتراضية التي يحددها المستخدم — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | حقل | عمود | اختيار سجل واحد من شاشة أخرى؛ من «حقل» (ir.model.fields) |
| 5 | القيمة الافتراضية (تنسيق JSON) | عمود | نص قصير |
| 6 | المستخدم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users)؛ إذا تم تعيينه، سينطبق تقييد الإجراء على هذا المستخدم فقط |

![القيم الافتراضية التي يحددها المستخدم: السجل](images/m33_2.jpg)

*الصورة: القيم الافتراضية التي يحددها المستخدم — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Field | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «حقل» (ir.model.fields) |
| 2 | Default Value (JSON format) | حقل | نص قصير، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Field | Field | `field_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «حقل» (ir.model.fields) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Default Value (JSON format) | Default Value (JSON format) | `json_value` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Condition | Condition | `condition` | نص قصير | اختياري |  |  | يُكتب باليد |   | إذا تم تعيينه، يقوم بتطبيق الافتراضي عند استيفاء الشرط. |
| User | User | `user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   | إذا تم تعيينه، سينطبق تقييد الإجراء على هذا المستخدم فقط |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Field، User
- **فلاتر جاهزة:** المستخدم، الشركة
- **تجميع حسب:** المستخدم، الشركة

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_json_format` في `base/models/ir_default.py`

<a id="s32"></a>

### 10.20 معالِجات التهيئة — Configuration Wizards

- **المسار:** الإعدادات / تقني / الإجراءات / معالِجات التهيئة
- **Path:** Settings / Technical / Actions / Configuration Wizards
- **البيانات:** معالج التهيئة (`ir.actions.todo`، الجدول `ir_actions_todo`)
- **عدد السجلات في نسخة الاختبار:** 2
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** تُستخدم معالِجات التهيئة لمساعدتك على تهيئة مثيل جديد لالنظام. يتم إطلاقها أثناء تثبيت التطبيقات الجديدة، ولكن يمكنك اختيار إعادة تشغيل بعض المعالِجات يدوياً من هذه القائمة.
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / الإجراءات / الإجراءات

![معالِجات التهيئة: قائمة السجلات](images/m32_1.jpg)

*الصورة: معالِجات التهيئة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | إجراء | عمود | اختيار سجل واحد من شاشة أخرى؛ من «إجراء» (ir.actions.actions) |
| 6 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: المهام المراد تنفيذها، منتهي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Status | Status | `state` | قائمة اختيارات ثابتة | إلزامي | المهام المراد تنفيذها | الخيارات: المهام المراد تنفيذها، منتهي | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   |  |
| Action | Action | `action_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «إجراء» (ir.actions.actions) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Sequence | Sequence | `sequence` | رقم صحيح | اختياري | 10 |  | يُكتب رقماً |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إطلاق | إجراء برمجي `action_launch` | بحسب حالة السجل | لا | زر «إطلاق»: ينفذ الإجراء `action_launch` على «معالج التهيئة». | Launch Action of Wizard (`base/models/ir_actions.py`) |
| تعيين كمنتظر التنفيذ | إجراء برمجي `action_open` | بحسب حالة السجل | لا | يفتح المستند الذي خلف السطر. | Sets configuration wizard in TODO state (`base/models/ir_actions.py`) |

#### حالات السجل

المهام المراد تنفيذها ← منتهي

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** Action، Status
- **فلاتر جاهزة:** المهام المراد تنفيذها

<a id="s101"></a>

### 10.21 إشعارات النظام — System Notifications

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / إشعارات النظام
- **Path:** Settings / Technical / Email / System Notifications
- **البيانات:** أداة العرض (`ir.ui.view`، الجدول `ir_ui_view`)
- **عدد السجلات في نسخة الاختبار:** 1979
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** System Notifications are templates used when generating emails
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المجموعات؛ الإعدادات / تقني / هيكل قاعدة البيانات / النماذج؛ الإعدادات / تقني / واجهة المستخدم / أدوات العرض؛ الإعدادات / تقني / واجهة المستخدم / التسلسلات والمُعرّفات / مُعرفات خارجية

![إشعارات النظام: قائمة السجلات](images/m101_1.jpg)

*الصورة: إشعارات النظام — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | اسم واجهة العرض | عمود | نص قصير |
| 6 | نوع واجهة العرض | عمود | قائمة اختيارات ثابتة؛ الخيارات: القائمة، الاستمارة، الرسم البياني، محور، التقويم، كانبان، بحث، بطاقة، QWeb، التسلسل الهرمي، النشاط |
| 7 | النموذج | عمود | نص قصير |
| 8 | أداة العرض الموروثة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «أداة العرض» (ir.ui.view) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| View Name | View Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| View Type | View Type | `type` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: القائمة، الاستمارة، الرسم البياني، محور، التقويم، كانبان، بحث، بطاقة، QWeb، التسلسل الهرمي، النشاط | يُختار من القائمة المنسدلة |   |  |
| Model of the view | Model of the view | `model_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «النموذج» (ir.model)؛ يُحسب آلياً (_compute_model_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Sequence | Sequence | `priority` | رقم صحيح | إلزامي | 16 |  | يُكتب رقماً |   |  |
| Technical Usage | Technical Usage | `technical_usage` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: Message Post Source | يُختار من القائمة المنسدلة |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   | ما إن كانت أداة العرض هذه موروثة، * إذا كانت قيمة هذه الخاصية صحيح، ستظهر الأداة دائمًا بنفس خصائص أداتها الأم * إذا كانت خطأ، فإن الأداة لا تظهر بخصائص أداتها الأم ولكن يمكن تفعيلها |
| Inherited View | Inherited View | `inherit_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «أداة العرض» (ir.ui.view) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| View inheritance mode | View inheritance mode | `mode` | قائمة اختيارات ثابتة | إلزامي | واجهة العرض الأساسية | الخيارات: واجهة العرض الأساسية، معاينة الامتداد | يُختار من القائمة المنسدلة |   | لا ينطبق إلا إذا كانت الواجهة ترث من أخرى (بحيث لا تكون القيمة inherit_id فارغة/خاطئة).   * إذا كانت ترث (إضافة) (وهي الحالة الافتراضية)، إذا طلب هذا العرض،  يتم البحث عن أقرب واجهة أساسية (من خلال المعرف inherit_id)، ويتم تطبيق كافة الواجهات التي ترث منها باس |
| Model Data | Model Data | `model_data_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «بيانات النموذج» (ir.model.data)؛ يُحسب آلياً (_compute_model_data_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| External ID | External ID | `xml_id` | نص قصير | اختياري |  | يُحسب آلياً (_compute_xml_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |   | معرف طريقة العرض المحدد في ملف XML |
| Invalid Locators | Invalid Locators | `invalid_locators` | بيانات JSON | اختياري |  | يُحسب آلياً (_compute_invalid_locators) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Warning information | Warning information | `warning_info` | نص منسق | اختياري |  | يُحسب آلياً (_compute_warning_info) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Arch Blob | Arch Blob | `arch_db` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | أسلوب البناء  | يخزن هذا الحقل بناء العرض |
| بنية واجهة العرض | Base View Architecture | `arch_base` | نص طويل | إلزامي |  | يُحسب آلياً (_compute_arch_base) ولا يُحفظ | لا يُدخل (للعرض فقط) | أسلوب البناء  | هذا الحقل هو نفس حقل  `قوس` دون الترجمات |
| Groups | Groups | `group_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعات الوصول» (res.groups) | يُختار واحد أو أكثر من القائمة | صلاحيات الوصول  | إذا كان هذا الحقل فارغًا، ستُطبق واجهة العرض على كل المستخدمين. وإلا، ستُطبق فقط على المستخدمين المشتركين في هذه المجموعات. |
| Views which inherit from this one | Views which inherit from this one | `inherit_children_ids` | جدول أسطر تابعة | اختياري |  | من «أداة العرض» (ir.ui.view) | «إضافة سطر» داخل الجدول | أدوات العرض الموروثة  |  |
| Notes | Notes | `notes` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص | Notes  |  |
| Model | Model | `model` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
**أسطر «Views which inherit from this one»** (أداة العرض): View Name (نص قصير)، ID (رقم صحيح)، Sequence (رقم صحيح)، External ID (نص قصير)، Active (نعم / لا (مربع اختيار))

#### البحث والفلاتر

- **يُبحث في:** أداة العرض، Key، Inherited View، View Type، Usage، View Architecture
- **فلاتر جاهزة:** نشط، Inactive، Inherit، Technical Usage
- **تجميع حسب:** Inherit، Technical Usage

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_000_inheritance` في `base/models/ir_ui_view.py`
- تحقق برمجي `_check_groups` في `base/models/ir_ui_view.py`
- قاعدة في قاعدة البيانات `ir_ui_view_inheritance_mode`: Invalid inheritance mode: if the mode is 'extension', the view must extend an other view
- قاعدة في قاعدة البيانات `ir_ui_view_qweb_required_key`: Invalid key: QWeb view should have a key
- قاعدة في قاعدة البيانات `ir_ui_view_model_type_inherit_id`: 

<a id="s97"></a>

### 10.22 الألقاب — Aliases

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / الألقاب
- **Path:** Settings / Technical / Email / Aliases
- **البيانات:** لقب البريد الإلكتروني (`mail.alias`، الجدول `mail_alias`)
- **عدد السجلات في نسخة الاختبار:** 6
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «لقب البريد الإلكتروني».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / البريد الإلكتروني / نطاقات الألقاب؛ الإعدادات / تقني / هيكل قاعدة البيانات / النماذج

![الألقاب: قائمة السجلات](images/m97_1.jpg)

*الصورة: الألقاب — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اسم اللقب | عمود | نص قصير؛ اسم لقب البريد الإلكتروني، مثلًا: 'وظائف' إذا كنت ترغب في جمع الرسائل المرسلة لـ<jobs@example.odoo.com> |
| 5 | نطاق اللقب | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نطاق البريد الإلكتروني» (mail.alias.domain) |
| 6 | النموذج الملقب | عمود | اختيار سجل واحد من شاشة أخرى؛ من «النموذج» (ir.model)؛ النموذج (مستندات النظام) الذي يقترن به هذا اللقب. أي رسالة واردة لا ترد على سجل موجود ستقوم بإنشاء سجل جديد من نفس نوع هذا النموذج (مثلًا: مهمة مشروع) |
| 7 | النموذج الأصلي | عمود | اختيار سجل واحد من شاشة أخرى؛ من «النموذج» (ir.model)؛ النموذج الرئيسي الذي يحتفظ بلقب البريد الإلكتروني. ليس بالضرورة أن يكون النموذج الذي يحتفظ بمرجع لقب البريد الإلكتروني هو النموذج المحدد في الحقل alias_model_id (مثال: المشروع (par |
| 8 | أمان ألقاب جهات الاتصال | عمود | قائمة اختيارات ثابتة؛ الخيارات: الجميع، الشركاء المعتمدون، المتابعين فقط، الموظفين المعتمدين؛ سياسة لنشر رسالة في المستند باستخدام بوابة البريد الإلكتروني. - الجميع: يمكن للجميع النشر - الشركاء: الشركاء المعتمدون فقط - المتابعون: فقط متابعو المستند ذي الصلة أو أعضاء القنوات |
| 9 | حالة اللقب | عمود | قائمة اختيارات ثابتة؛ يُحسب آلياً (_compute_alias_status) ويُحفظ؛ الخيارات: لم يتم اختباره، صالح، غير صالح؛ حالة اللقب مقيّمة في آخر رسالة مستلمة. |

![الألقاب: السجل](images/m97_2.jpg)

*الصورة: الألقاب — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | فتح المستند الأصلي | زر إحصائي | يفتح شاشة مرتبطة. |
| 2 | Alias Name | حقل | نص قصير، اختياري؛ اسم لقب البريد الإلكتروني، مثلًا: 'وظائف' إذا كنت ترغب في جمع الرسائل المرسلة لـ<jobs@example.odoo.com> |
| 3 | Alias Status | حقل | قائمة اختيارات ثابتة، اختياري؛ يُحسب آلياً (_compute_alias_status) ويُحفظ؛ الخيارات: لم يتم اختباره، صالح، غير صالح؛ حالة اللقب مقيّمة في آخر رسالة مستلمة. |
| 4 | Aliased Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model)؛ النموذج (مستندات النظام) الذي يقترن به هذا اللقب. أي رسالة واردة لا ترد على سجل موجود ستقوم بإنشاء سجل جديد من نفس نوع هذا النموذج (مثلًا: مهمة مشروع) |
| 5 | Record Thread ID | حقل | رقم صحيح، اختياري؛ معرف اختياري لمناقشة (سجل) سيتم إرفاق كافة رسائل البريد الإلكتروني الواردة فيه، حتى لو لم يتم الرد عليها. إذا تم تعيين قيمة له، سيعطل هذا إنشاء السجلات الجديدة بالكامل. |
| 6 | Default Values | حقل | نص طويل، إلزامي؛ قاموس بايثون الذي سيتم تقييمه لتوفير قيم افتراضية عند إنشاء سجلات جديدة لهذا اللقب. |
| 7 | Alias Contact Security | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: الجميع، الشركاء المعتمدون، المتابعين فقط، الموظفين المعتمدين؛ سياسة لنشر رسالة في المستند باستخدام بوابة البريد الإلكتروني. - الجميع: يمكن للجميع النشر - الشركاء: الشركاء المعتمدون فقط - المتابعون: فقط متابعو المستند ذي الصلة أو أعضاء القنوات |
| 8 | الكشف عن الوارد على أساس الجزء المحلي | حقل | نعم / لا (مربع اختيار)، اختياري |
| 9 | Parent Model | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «النموذج» (ir.model)؛ النموذج الرئيسي الذي يحتفظ بلقب البريد الإلكتروني. ليس بالضرورة أن يكون النموذج الذي يحتفظ بمرجع لقب البريد الإلكتروني هو النموذج المحدد في الحقل alias_model_id (مثال: المشروع (par |
| 10 | Parent Record Thread ID | حقل | رقم صحيح، اختياري؛ معرف السجل الأصل الذي يحتوي على اللقب (مثال: المشروع الذي يحتوي على اللقب لإنشاء المهمة) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Alias Status | Alias Status | `alias_status` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_alias_status) ويُحفظ؛ الخيارات: لم يتم اختباره، صالح، غير صالح | لا يُدخل (للعرض فقط) |  يظهر بشرط | حالة اللقب مقيّمة في آخر رسالة مستلمة. |
| Alias Name | Alias Name | `alias_name` | نص قصير | اختياري |  |  | يُكتب باليد |   | اسم لقب البريد الإلكتروني، مثلًا: 'وظائف' إذا كنت ترغب في جمع الرسائل المرسلة لـ<jobs@example.odoo.com> |
| Alias Domain | Alias Domain | `alias_domain_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نطاق البريد الإلكتروني» (mail.alias.domain) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Alias Email | Alias Email | `alias_full_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_alias_full_name) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Aliased Model | Aliased Model | `alias_model_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   | النموذج (مستندات النظام) الذي يقترن به هذا اللقب. أي رسالة واردة لا ترد على سجل موجود ستقوم بإنشاء سجل جديد من نفس نوع هذا النموذج (مثلًا: مهمة مشروع) |
| Record Thread ID | Record Thread ID | `alias_force_thread_id` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   | معرف اختياري لمناقشة (سجل) سيتم إرفاق كافة رسائل البريد الإلكتروني الواردة فيه، حتى لو لم يتم الرد عليها. إذا تم تعيين قيمة له، سيعطل هذا إنشاء السجلات الجديدة بالكامل. |
| Default Values | Default Values | `alias_defaults` | نص طويل | إلزامي | {} |  | يُكتب باليد (عدة أسطر) |   | قاموس بايثون الذي سيتم تقييمه لتوفير قيم افتراضية عند إنشاء سجلات جديدة لهذا اللقب. |
| Alias Contact Security | Alias Contact Security | `alias_contact` | قائمة اختيارات ثابتة | إلزامي | الجميع | الخيارات: الجميع، الشركاء المعتمدون، المتابعين فقط، الموظفين المعتمدين | يُختار من القائمة المنسدلة |   | سياسة لنشر رسالة في المستند باستخدام بوابة البريد الإلكتروني. - الجميع: يمكن للجميع النشر - الشركاء: الشركاء المعتمدون فقط - المتابعون: فقط متابعو المستند ذي الصلة أو أعضاء القنوات التالية. |
| Local-part based incoming detection | Local-part based incoming detection | `alias_incoming_local` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Parent Model | Parent Model | `alias_parent_model_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   | النموذج الرئيسي الذي يحتفظ بلقب البريد الإلكتروني. ليس بالضرورة أن يكون النموذج الذي يحتفظ بمرجع لقب البريد الإلكتروني هو النموذج المحدد في الحقل alias_model_id (مثال: المشروع (parent_model) والمهمة (model)) |
| Parent Record Thread ID | Parent Record Thread ID | `alias_parent_thread_id` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   | معرف السجل الأصل الذي يحتوي على اللقب (مثال: المشروع الذي يحتوي على اللقب لإنشاء المهمة) |
| Custom Bounced Message | Custom Bounced Message | `alias_bounced_content` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص |  يظهر بشرط | إذا كان محدداً، سوف يتم إرسال هذا المحتوى تلقائياً إلى المستخدمين غير المصرح لهم عوضاً عن الرسالة الافتراضية. |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| فتح المستند | إجراء برمجي `open_document` | بحسب حالة السجل | لا | زر «فتح المستند»: يفتح شاشة مرتبطة. |  (`mail/models/mail_alias.py`) |
| account_tree | إجراء برمجي `open_parent_document` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`mail/models/mail_alias.py`) |

#### البحث والفلاتر

- **يُبحث في:** Alias Name، Alias Domain، Aliased Model، Created by، Record Thread ID، Parent Model، Parent Record Thread ID
- **فلاتر جاهزة:** نشط، المنشئ، نطاق اللقب، نموذج المستند، نموذج الحاوية
- **تجميع حسب:** المنشئ، نطاق اللقب، نموذج المستند، نموذج الحاوية

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_alias_defaults` في `mail/models/mail_alias.py`
- Within a given alias domain, aliases should not conflict with bounce or catchall email addresses, as emails should be unique for the gateway. (`_check_alias_domain_clash`)
- Check for invalid alias domains based on company configuration. When having a parent record and/or updating an existing record alias domain should match the one used on the related record. (`_check_alias_domain_id_mc`)
- The local-part ("display-name" <local-part@domain>) of an address only contains limited range of ascii characters. We DO NOT allow anything else than ASCII dot-atom formed local-part. Quoted-string and internationnal characters are to be rejected. See rfc5322 sections 3.4.1 and 3.2.3 (`_check_alias_is_ascii`)
- قاعدة في قاعدة البيانات `mail_alias_name_domain_unique`: 

<a id="s102"></a>

### 10.23 القنوات — Channels

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / القنوات
- **Path:** Settings / Technical / Email / Channels
- **البيانات:** قناة المناقشة (`discuss.channel`، الجدول `discuss_channel`)
- **عدد السجلات في نسخة الاختبار:** 3
- **طرق العرض:** kanban,list,form
- **الهدف:** عرض وإدارة سجلات «قناة المناقشة».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / الجميع (ع)؛ الدور / مستخدم بصلاحيات محدودة (تإ)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المجموعات؛ الإعدادات / تقني / البريد الإلكتروني / القنوات/الأعضاء؛ الإعدادات / تقني / المحادثات / الرسائل؛ المحادثات / التهيئة / الفئات؛ المحادثات / القنوات؛ الموظفون / الأقسام

![القنوات: قائمة السجلات](images/m102_1.jpg)

*الصورة: القنوات — قائمة السجلات*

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
| Conversation Type | Conversation Type | `channel_type` | قائمة اختيارات ثابتة | إلزامي | القناة | الخيارات: الدردشة، القناة، Group Chat | يُختار من القائمة المنسدلة |  يظهر بشرط | تكون الدردشة خاصة وفريدة بين شخصين 2. الدردشات الجماعية خاصة للأشخاص المدعوين إليها. بوسك الانضمام إلى القناة متى شئت (بناءً على تهيئتها). |
| Avatar | Avatar | `avatar_128` | ملف أو صورة | اختياري |  | يُحسب آلياً (_compute_avatar_128) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Is Editable | Is Editable | `is_editable` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_editable) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Self Member | Self Member | `self_member_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «عضو القناة» (discuss.channel.member)؛ يُحسب آلياً (_compute_self_member_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Image | Image | `image_128` | ملف أو صورة | اختياري |  |  | رفع ملف، وللقراءة فقط في بعض الحالات |   |  |
| Name | Name | `name` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط | قم بتعيين حالة نشط إلى خطأ لإخفاء القناة دون إزالتها. |
| Category | Category | `discuss_category_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «Discussion Category» (discuss.category) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Description | Description | `description` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر)، وللقراءة فقط في بعض الحالات |   |  |
| Read-only | Read-only | `is_readonly` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط | Only admins are allowed to post messages in a read-only channel. |
| Members | Members | `channel_member_ids` | جدول أسطر تابعة | اختياري |  | من «عضو القناة» (discuss.channel.member) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات | الأعضاء  |  |
| Authorized Group | Authorized Group | `group_public_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «مجموعات الوصول» (res.groups)؛ يُحسب آلياً (_compute_group_public_id) ويُحفظ | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات | الخصوصية يظهر بشرط |  |
| مجموعات الاشتراك التلقائي | Auto Subscription | `group_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعات الوصول» (res.groups) | يُختار واحد أو أكثر من القائمة، وللقراءة فقط في بعض الحالات | الخصوصية يظهر بشرط | سيُضاف أعضاء هذه المجموعات تلقائيًا كمتابعين. لاحظ أنهم سيتمكنون من إدارة اشتراكاتهم يدويًا عند الضرورة. |
| اشتراك تلقائي للأقسام | HR Departments | `subscription_department_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «القسم» (hr.department) | يُختار واحد أو أكثر من القائمة | الخصوصية يظهر بشرط | اشتراك أعضاء هذه الأقسام بالقناة تلقائيًا. |
| Parent Channel | Parent Channel | `parent_channel_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «قناة المناقشة» (discuss.channel) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | معلومات إضافية  | القناة الرئيسية |
| Sub Channels | Sub Channels | `sub_channel_ids` | جدول أسطر تابعة | اختياري |  | من «قناة المناقشة» (discuss.channel) | «إضافة سطر» داخل الجدول | معلومات إضافية  |  |
| From Message | From Message | `from_message_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الرسالة» (mail.message) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | معلومات إضافية  | الرسالة التي تم إنشاء القناة منها |
| Sfu Channel Uuid | Sfu Channel Uuid | `sfu_channel_uuid` | نص قصير | اختياري |  |  | يُكتب باليد | معلومات إضافية  |  |
| Sfu Server Url | Sfu Server Url | `sfu_server_url` | نص قصير | اختياري |  |  | يُكتب باليد | معلومات إضافية  |  |
| Can Join | Can Join | `can_join` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_join) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Leave | Can Leave | `can_leave` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_leave) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Self Edit Readonly Channel | Can Self Edit Readonly Channel | `can_self_edit_readonly_channel` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_self_edit_readonly_channel) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
**أسطر «Members»** (عضو القناة): partner_id (اختيار سجل واحد من شاشة أخرى)، guest_id (اختيار سجل واحد من شاشة أخرى)، can_unlink (نعم / لا (مربع اختيار))، الاسم (نص قصير)، Last Activity (تاريخ ووقت)

**أسطر «Sub Channels»** (قناة المناقشة): Avatar (ملف أو صورة)، الاسم (نص قصير)، Description (نص طويل)، Last Activity (تاريخ ووقت)، Parent Channel (اختيار سجل واحد من شاشة أخرى)، Can Leave (نعم / لا (مربع اختيار))، Can Join (نعم / لا (مربع اختيار))

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| channel_join | إجراء برمجي `channel_join` | بحسب حالة السجل | لا | ينفذ `channel_join`. | Shortcut to add the current user as member of self channels. If the user is already a member, updates the last_interest_dt. (`mail/models/discuss/discuss_channel.py`) |
| أداة العرض | إجراء برمجي `open_chat_window_action` | دائماً | لا | زر «أداة العرض»: يفتح شاشة مرتبطة. | Return an action the web client can use to open this channel. (`mail/models/discuss/discuss_channel.py`) |
| action_unfollow | إجراء برمجي `action_unfollow` | بحسب حالة السجل | لا | ينفذ `action_unfollow`. |  (`mail/models/discuss/discuss_channel.py`) |
| مغادرة | إجراء برمجي `action_unfollow` | بحسب حالة السجل | لا | زر «مغادرة»: ينفذ الإجراء `action_unfollow` على «قناة المناقشة». |  (`mail/models/discuss/discuss_channel.py`) |
| انضمام | إجراء برمجي `channel_join` | بحسب حالة السجل | لا | زر «انضمام»: ينفذ الإجراء `channel_join` على «قناة المناقشة». | Shortcut to add the current user as member of self channels. If the user is already a member, updates the last_interest_dt. (`mail/models/discuss/discuss_channel.py`) |

#### البحث والفلاتر

- **يُبحث في:** الاسم، Topic، Category
- **فلاتر جاهزة:** My Channels، Not Joined، مؤرشف

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_constraint_from_message_id` في `mail/models/discuss/discuss_channel.py`
- تحقق برمجي `_constraint_group_id_channel` في `mail/models/discuss/discuss_channel.py`
- تحقق برمجي `_constraint_parent_channel_id` في `mail/models/discuss/discuss_channel.py`
- تحقق برمجي `_constraint_partners_chat` في `mail/models/discuss/discuss_channel.py`
- تحقق برمجي `_constraint_subscription_department_ids_channel` في `hr/models/discuss_channel.py`
- قاعدة في قاعدة البيانات `discuss_channel_from_message_id_unique`: Messages can only be linked to one sub-channel
- قاعدة في قاعدة البيانات `discuss_channel_member_indices_unique`: A chat should have unique member combination.
- قاعدة في قاعدة البيانات `discuss_channel_member_indices_channel_check`: Only chat should have member indices.
- قاعدة في قاعدة البيانات `discuss_channel_member_indices_chat_check`: A chat must have member indices.
- قاعدة في قاعدة البيانات `discuss_channel_uuid_unique`: The channel UUID must be unique
- قاعدة في قاعدة البيانات `discuss_channel_group_public_id_check`: Group authorization and group auto-subscription are only supported on channels.
- قاعدة في قاعدة البيانات `discuss_channel_readonly_channel_type_check`: Only channels can be read-only.

<a id="s103"></a>

### 10.24 القنوات/الأعضاء — Channels/Members

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / القنوات/الأعضاء
- **Path:** Settings / Technical / Email / Channels/Members
- **البيانات:** عضو القناة (`discuss.channel.member`، الجدول `discuss_channel_member`)
- **عدد السجلات في نسخة الاختبار:** 16
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «عضو القناة».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / الجميع (ت)؛ الدور / الجميع (ح)؛ الدور / الجميع (ع)؛ الدور / الجميع (ح)؛ الدور / الجميع (ح)؛ الدور / الجميع (إ)؛ الدور / مستخدم بصلاحيات محدودة (إ)؛ الدور / مستخدم بصلاحيات محدودة (إ)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / المحادثات / الرسائل؛ الإعدادات / تقني / المحادثات / جلسات RTC؛ الإعدادات / تقني / المحادثات / ضيوف؛ المحادثات / القنوات؛ المشتريات / الطلبات / الموردون

![القنوات/الأعضاء: قائمة السجلات](images/m103_1.jpg)

*الصورة: القنوات/الأعضاء — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | القناة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «قناة المناقشة» (discuss.channel) |
| 5 | الشريك | عمود | اختيار سجل واحد من شاشة أخرى؛ من «جهة الاتصال» (res.partner) |
| 6 | ضيف | عمود | اختيار سجل واحد من شاشة أخرى؛ من «ضيف» (mail.guest) |
| 7 | مثبت على الواجهة | عمود | نعم / لا (مربع اختيار)؛ يُحسب آلياً (_compute_is_pinned) ولا يُحفظ |
| 8 | تاريخ آخر ظهور | عمود | تاريخ ووقت |
| 9 | Last Activity | عمود | تاريخ ووقت؛ يحتوي على تاريخ ووقت آخر فعالية مثيرة للاهتمام حدثت في هذه القناة لهذا المستخدم. يتضمن ذلك: الإنشاء والانضمام والتخطيط |

![القنوات/الأعضاء: السجل](images/m103_2.jpg)

*الصورة: القنوات/الأعضاء — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Channel | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «قناة المناقشة» (discuss.channel) |
| 2 | Partner | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «جهة الاتصال» (res.partner) |
| 3 | Last Seen | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «الرسالة» (mail.message) |
| 4 | New Message Separator | حقل | رقم صحيح، إلزامي؛ معرّف الرسالة الذي يجب عرض الفاصل قبله |
| 5 | Unread Messages Counter | حقل | رقم صحيح، اختياري؛ يُحسب آلياً (_compute_message_unread) ولا يُحفظ |
| 6 | مثبت على الواجهة | حقل | نعم / لا (مربع اختيار)، اختياري؛ يُحسب آلياً (_compute_is_pinned) ولا يُحفظ |
| 7 | Last Activity | حقل | تاريخ ووقت، اختياري؛ يحتوي على تاريخ ووقت آخر فعالية مثيرة للاهتمام حدثت في هذه القناة لهذا المستخدم. يتضمن ذلك: الإنشاء والانضمام والتخطيط |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Channel | Channel | `channel_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «قناة المناقشة» (discuss.channel) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| Partner | Partner | `partner_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| Guest | Guest | `guest_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «ضيف» (mail.guest) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   |  |
| Last Seen | Last Seen | `seen_message_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الرسالة» (mail.message) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| New Message Separator | New Message Separator | `new_message_separator` | رقم صحيح | إلزامي |  |  | يُكتب رقماً |   | معرّف الرسالة الذي يجب عرض الفاصل قبله |
| Unread Messages Counter | Unread Messages Counter | `message_unread_counter` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_message_unread) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Customized Notifications | Customized Notifications | `custom_notifications` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: كافة الرسائل، الإشارات فقط، لا شيء | يُختار من القائمة المنسدلة |   | استخدم إعدادات المستخدم الافتراضية إذا لم يتم التحديد. سيتم تطبيق هذا الإعداد على القنوات فقط. |
| Mute notifications until | Mute notifications until | `mute_until_dt` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |   | إذا تم التعيين، فلن يتلقى العضو إشعارات من القناة حتى هذا التاريخ. |
| Is pinned on the interface | Is pinned on the interface | `is_pinned` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_pinned) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Last Activity | Last Activity | `last_interest_dt` | تاريخ ووقت | اختياري | 2026-12-31 20:53:37 |  | من التقويم والساعة |   | يحتوي على تاريخ ووقت آخر فعالية مثيرة للاهتمام حدثت في هذه القناة لهذا المستخدم. يتضمن ذلك: الإنشاء والانضمام والتخطيط |
| Last seen date | Last seen date | `last_seen_dt` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |   |  |
| Ringing session | Ringing session | `rtc_inviting_session_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جلسة بريد RTC» (discuss.channel.rtc.session) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** ID

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_channel_role_supported` في `mail/models/discuss/discuss_channel_member.py`
- تحقق برمجي `_constrains_rtc_inviting_session_id` في `mail/models/discuss/discuss_channel_member.py`
- تحقق برمجي `_contrains_no_public_member` في `mail/models/discuss/discuss_channel_member.py`
- قاعدة في قاعدة البيانات `discuss_channel_member_channel_id_id_idx`: 
- قاعدة في قاعدة البيانات `discuss_channel_member_seen_message_id_idx`: 
- قاعدة في قاعدة البيانات `discuss_channel_member_partner_unique`: 
- قاعدة في قاعدة البيانات `discuss_channel_member_guest_unique`: 
- قاعدة في قاعدة البيانات `discuss_channel_member_partner_or_guest_exists`: A channel member must be a partner or a guest.

<a id="s104"></a>

### 10.25 بوابة البريد الإلكتروني المسموح بها — Mail Gateway Allowed

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / بوابة البريد الإلكتروني المسموح بها
- **Path:** Settings / Technical / Email / Mail Gateway Allowed
- **البيانات:** بوابة البريد الإلكتروني المسموح بها (`mail.gateway.allowed`، الجدول `mail_gateway_allowed`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list
- **الهدف:** عرض وإدارة سجلات «بوابة البريد الإلكتروني المسموح بها».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)

![بوابة البريد الإلكتروني المسموح بها: قائمة السجلات](images/m104_1.jpg)

*الصورة: بوابة البريد الإلكتروني المسموح بها — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | عنوان البريد الإلكتروني | عمود | نص قصير |

#### أعمدة القائمة

| العمود | Column | الاسم التقني | النوع | مصدر البيانات | الوظيفة |
|---|---|---|---|---|---|
| Email Address | Email Address | `email` | نص قصير |  |  |

#### البحث والفلاتر

- **يُبحث في:** Email Address

<a id="s24"></a>

### 10.26 خوادم البريد الصادر — Outgoing Mail Servers

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / خوادم البريد الصادر
- **Path:** Settings / Technical / Email / Outgoing Mail Servers
- **البيانات:** خادم البريد الإلكتروني (`ir.mail_server`، الجدول `ir_mail_server`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** لا توجد خوادم صادرة حتى الآن
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون

![خوادم البريد الصادر: قائمة السجلات](images/m24_1.jpg)

*الصورة: خوادم البريد الصادر — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Priority | عمود | رقم صحيح؛ عندما لا يتم طلب خادم بريد محدد للبريد، يتم اختيار الأعلى أولوية. القيمة الافتراضية هي 10 (الأرقام الأصغر= أولوية أعلى) |
| 5 | الاسم | عمود | نص قصير |
| 6 | خادم SMTP | عمود | نص قصير؛ اسم أو عنوان الـIP لخادم SMTP |
| 7 | اسم المستخدم | عمود | نص قصير؛ الاسم الاختياري للمستخدم لمُصادقة SMTP |
| 8 | تشفير الاتصال | عمود | قائمة اختيارات ثابتة؛ الخيارات: لا شيء، TLS (STARTTLS)، التشفير والتصديق، TLS (STARTTLS)، التشفير فقط، SSL/TLS، التشفير والتصديق، SSL/TLS، التشفير فقط؛ Choose the connection encryption scheme: - None: SMTP sessions are done in cleartext. - TLS (STARTTLS): TLS encryption is requested at start of SMTP |

![خوادم البريد الصادر: سجل جديد (لم يُحفظ)](images/m24_2.jpg)

*الصورة: خوادم البريد الصادر — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | اختبار الاتصال | زر | زر «اختبار الاتصال»: تجربة. |
| 4 | الاتصال | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | الاسم | حقل | نص قصير، إلزامي |
| 6 | FROM Filtering? | حقل | نص قصير، اختياري؛ قائمة مفصولة بفواصل لعناوين بريد إلكتروني أو النطاقات التي يمكن استخدام هذا الخادم فيها.  مثال: "notification@odoo.com" أو "odoo.com" |
| 7 | الأولوية? | حقل | رقم صحيح، اختياري؛ عندما لا يتم طلب خادم بريد محدد للبريد، يتم اختيار الأعلى أولوية. القيمة الافتراضية هي 10 (الأرقام الأصغر= أولوية أعلى) |
| 8 | اسم المستخدم | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: اسم المستخدم، شهادة SSL، واجهة بند الأمر، مصادقة Gmail OAuth، مصادقة Outlook OAuth |
| 9 | Authentication Info | حقل | نص طويل، اختياري؛ يُحسب آلياً (_compute_smtp_authentication_info) ولا يُحفظ |
| 10 | لا شيء | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: لا شيء، TLS (STARTTLS)، التشفير والتصديق، TLS (STARTTLS)، التشفير فقط، SSL/TLS، التشفير والتصديق، SSL/TLS، التشفير فقط؛ Choose the connection encryption scheme: - None: SMTP sessions are done in cleartext. - TLS (STARTTLS): TLS encryption is requested at start |
| 11 | خادم SMTP? | حقل | نص قصير، اختياري؛ اسم أو عنوان الـIP لخادم SMTP |
| 12 | منفذ SMTP? | حقل | رقم صحيح، اختياري؛ منفذ SMTP، عادة ما يكون 465 للـSSL، و25 أو 587 للحالات الأخرى. |
| 13 | اسم المستخدم? | حقل | نص قصير، اختياري؛ الاسم الاختياري للمستخدم لمُصادقة SMTP |
| 14 | كلمة المرور? | حقل | نص قصير، اختياري؛ كلمة المرور الاختيارية للمستخدم لمُصادقة SMTP |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| FROM Filtering | FROM Filtering | `from_filter` | نص قصير | اختياري |  |  | يُكتب باليد |   | قائمة مفصولة بفواصل لعناوين بريد إلكتروني أو النطاقات التي يمكن استخدام هذا الخادم فيها.  مثال: "notification@odoo.com" أو "odoo.com" |
| Priority | Priority | `sequence` | رقم صحيح | اختياري | 10 |  | يُكتب رقماً |   | عندما لا يتم طلب خادم بريد محدد للبريد، يتم اختيار الأعلى أولوية. القيمة الافتراضية هي 10 (الأرقام الأصغر= أولوية أعلى) |
| Authenticate with | Authenticate with | `smtp_authentication` | قائمة اختيارات ثابتة | إلزامي | اسم المستخدم | الخيارات: اسم المستخدم، شهادة SSL، واجهة بند الأمر، مصادقة Gmail OAuth، مصادقة Outlook OAuth | يُختار من القائمة المنسدلة |   |  |
| Authentication Info | Authentication Info | `smtp_authentication_info` | نص طويل | اختياري |  | يُحسب آلياً (_compute_smtp_authentication_info) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Connection Encryption | Connection Encryption | `smtp_encryption` | قائمة اختيارات ثابتة | إلزامي | لا شيء | الخيارات: لا شيء، TLS (STARTTLS)، التشفير والتصديق، TLS (STARTTLS)، التشفير فقط، SSL/TLS، التشفير والتصديق، SSL/TLS، التشفير فقط | يُختار من القائمة المنسدلة | الاتصال  | Choose the connection encryption scheme: - None: SMTP sessions are done in cleartext. - TLS (STARTTLS): TLS encryption is requested at start of SMTP session (Recommended) - SSL/TLS: SMTP sessions are encrypted with SSL/TLS through a dedicated port (default: 46 |
| Debugging | Debugging | `smtp_debug` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الاتصال يظهر بشرط | إذا تم تمكينه، ستتم كتابة المخرجات الكاملة لجلسات SMTP في سجل الخادم في مستوى "تصحيح الأخطاء" (هذا مفصّل جداً وقد يحتوي على معلومات خاصة!) |
| SMTP Server | SMTP Server | `smtp_host` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد | الاتصال  | اسم أو عنوان الـIP لخادم SMTP |
| SMTP Port | SMTP Port | `smtp_port` | رقم صحيح | إلزامي بشرط | 25 |  | يُكتب رقماً | الاتصال  | منفذ SMTP، عادة ما يكون 465 للـSSL، و25 أو 587 للحالات الأخرى. |
| Username | Username | `smtp_user` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد | الاتصال يظهر بشرط | الاسم الاختياري للمستخدم لمُصادقة SMTP |
| Password | Password | `smtp_pass` | نص قصير | اختياري |  |  | يُكتب باليد | الاتصال يظهر بشرط | كلمة المرور الاختيارية للمستخدم لمُصادقة SMTP |
| Owner | Owner | `owner_user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | الاتصال يظهر بشرط |  |
| SSL Certificate | SSL Certificate | `smtp_ssl_certificate` | ملف أو صورة | اختياري |  |  | رفع ملف | الاتصال يظهر بشرط | شهادة SSL مستخدمة للمصادقة |
| SSL Private Key | SSL Private Key | `smtp_ssl_private_key` | ملف أو صورة | اختياري |  |  | رفع ملف | الاتصال يظهر بشرط | مفتاح SSL الخاص المستخدم للمصادقة |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Outlook Refresh Token | Outlook Refresh Token | `microsoft_outlook_refresh_token` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Refresh Token | Refresh Token | `google_gmail_refresh_token` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| اختبار الاتصال | إجراء برمجي `test_smtp_connection` | دائماً | لا | زر «اختبار الاتصال»: تجربة. | Test the connection.  :return: client action to notify the user of the result of the operation :rtype: dict  :raises UserError: if the connection fails (`base/models/ir_mail_server.py`) |
| open_microsoft_outlook_uri | إجراء برمجي `open_microsoft_outlook_uri` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. | Open the URL to accept the Outlook permission.  This is done with an action, so we can force the user the save the form. We need him to save the form so the current mail server record exist in DB and we can include the record ID in the URL. (`microsoft_outlook/models/microsoft_outlook_mixin.py`) |
| open_google_gmail_uri | إجراء برمجي `open_google_gmail_uri` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. | Open the URL to accept the Gmail permission.  This is done with an action, so we can force the user the save the form. We need him to save the form so the current mail server record exist in DB, and we can include the record ID in the URL. (`google_gmail/models/google_gmail_mixin.py`) |

#### البحث والفلاتر

- **يُبحث في:** خادم البريد الصادر، Connection Encryption، FROM Filtering
- **فلاتر جاهزة:** مؤرشف

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_smtp_ssl_files` في `base/models/ir_mail_server.py`
- تحقق برمجي `_check_use_google_gmail_service` في `google_gmail/models/ir_mail_server.py`
- تحقق برمجي `_check_use_microsoft_outlook_service` في `microsoft_outlook/models/ir_mail_server.py`
- قاعدة في قاعدة البيانات `ir_mail_server_certificate_requires_tls`: Certificate-based authentication requires a TLS transport
- قاعدة في قاعدة البيانات `ir_mail_server_unique_owner_user_id`: owner_user_id must be unique

<a id="s99"></a>

### 10.27 خوادم البريد الوارد — Incoming Mail Servers

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / خوادم البريد الوارد
- **Path:** Settings / Technical / Email / Incoming Mail Servers
- **البيانات:** خادم البريد الوارد (`fetchmail.server`، الجدول `fetchmail_server`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** لا توجد خوادم واردة حتى الآن
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / هيكل قاعدة البيانات / النماذج

![خوادم البريد الوارد: قائمة السجلات](images/m99_1.jpg)

*الصورة: خوادم البريد الوارد — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | نوع الخادم | عمود | قائمة اختيارات ثابتة؛ الخيارات: خادم IMAP، خادم POP، الخادم المحلي، مصادقة Gmail OAuth، مصادقة Outlook OAuth |
| 6 | اسم المستخدم | عمود | نص قصير |
| 7 | تاريخ الجلب الأخير | عمود | تاريخ ووقت |
| 8 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: غير مؤكد، تم التأكيد |

![خوادم البريد الوارد: سجل جديد (لم يُحفظ)](images/m99_2.jpg)

*الصورة: خوادم البريد الوارد — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | اختبار وتأكيد | زر | زر «اختبار وتأكيد»: يؤكد السجل وينقله إلى المرحلة التالية. |
| 4 | تم التأكيد غير مؤكد | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 5 | الخادم وتسجيل الدخول | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | الاسم | حقل | نص قصير، إلزامي |
| 7 | خادم IMAP | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: خادم IMAP، خادم POP، الخادم المحلي، مصادقة Gmail OAuth، مصادقة Outlook OAuth |
| 8 | اسم الخادم? | حقل | نص قصير، اختياري؛ اسم الجهاز أو عنوان IP لخادم البريد |
| 9 | المنفذ | حقل | رقم صحيح، اختياري |
| 10 | SSL/TLS? | حقل | نعم / لا (مربع اختيار)، اختياري؛ الاتصالات مشفرة بـ SSL/TLS من خلال منفذ مخصص (افتراضيًا: IMPAS=993 ,POP35=995 ) |
| 11 | اسم المستخدم | حقل | نص قصير، اختياري |
| 12 | كلمة المرور | حقل | نص قصير، اختياري |
| 13 | إنشاء سجل جديد? | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «النموذج» (ir.model)؛ قم بمعالجة كل من الرسائل الواردة كجزء من المحادثة وفقاً لنوع هذا المستند. سوف ينشئ هذا مستندات جديدة لمحادثات جديدة، أو سيرفق رسائل بريد المتابعة الإلكترونية بالمحادثات (المستندات) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Status | Status | `state` | قائمة اختيارات ثابتة | اختياري | غير مؤكد | الخيارات: غير مؤكد، تم التأكيد | يُختار من القائمة المنسدلة |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Server Type | Server Type | `server_type` | قائمة اختيارات ثابتة | إلزامي | خادم IMAP | الخيارات: خادم IMAP، خادم POP، الخادم المحلي، مصادقة Gmail OAuth، مصادقة Outlook OAuth | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |   |  |
| Last Fetch Date | Last Fetch Date | `date` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |  يظهر بشرط |  |
| Server Type Info | Server Type Info | `server_type_info` | نص طويل | اختياري |  | يُحسب آلياً (_compute_server_type_info) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Server Name | Server Name | `server` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | الخادم وتسجيل الدخول / معلومات الخادم  | اسم الجهاز أو عنوان IP لخادم البريد |
| Port | Port | `port` | رقم صحيح | إلزامي |  |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات | الخادم وتسجيل الدخول / معلومات الخادم  |  |
| SSL/TLS | SSL/TLS | `is_ssl` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الخادم وتسجيل الدخول / معلومات الخادم  | الاتصالات مشفرة بـ SSL/TLS من خلال منفذ مخصص (افتراضيًا: IMPAS=993 ,POP35=995 ) |
| Username | Username | `user` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | الخادم وتسجيل الدخول / معلومات تسجيل الدخول  |  |
| Password | Password | `password` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | الخادم وتسجيل الدخول / معلومات تسجيل الدخول يظهر بشرط |  |
| Create a New Record | Create a New Record | `object_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | الخادم وتسجيل الدخول / الإجراءات المراد تنفيذها على الرسائل الواردة  | قم بمعالجة كل من الرسائل الواردة كجزء من المحادثة وفقاً لنوع هذا المستند. سوف ينشئ هذا مستندات جديدة لمحادثات جديدة، أو سيرفق رسائل بريد المتابعة الإلكترونية بالمحادثات (المستندات) الموجودة بالفعل. |
| Configuration | Configuration | `configuration` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الخادم وتسجيل الدخول / التهيئة  |  |
| Script | Script | `script` | نص قصير | اختياري | /mail/static/scripts/odoo-mailgate.py |  | يُكتب باليد | الخادم وتسجيل الدخول / التهيئة  |  |
| Server Priority | Server Priority | `priority` | رقم صحيح | اختياري | 5 |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات | متقدم / خيارات متقدمة  | تحديد ترتيب عمليات المعالجة، القيم الأقل تعني أولوية أعلى |
| Keep Attachments | Keep Attachments | `attach` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | متقدم / خيارات متقدمة  | ما إذا كان ينبغي تحميل المرفقات. إن لم تكن مفعلة، سيتم تجريد الرسائل الواردة من أية مرفقات قبل معالجتها |
| Keep Original | Keep Original | `original` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | متقدم / خيارات متقدمة  | ما إذا كان ينبغي الاحتفاظ بنسخة أصلية كاملة من كل رسالة بريد إلكتروني كمرجع وإرفاقها بكل رسالة  يتم معالجتها. عادةً، سيضاعف هذا من حجم قاعدة بيانات رسائلك. |
| Last Error Date | Last Error Date | `error_date` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة | متقدم / الخطأ الأخير  | تاريخ آخر فشل. أعد تعيينه عند النجاح. |
| Last Error Message | Last Error Message | `error_message` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | متقدم / الخطأ الأخير  |  |
| Outlook Refresh Token | Outlook Refresh Token | `microsoft_outlook_refresh_token` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Refresh Token | Refresh Token | `google_gmail_refresh_token` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| اختبار وتأكيد | إجراء برمجي `button_confirm_login` | بحسب حالة السجل | لا | زر «اختبار وتأكيد»: يؤكد السجل وينقله إلى المرحلة التالية. |  (`mail/models/fetchmail.py`) |
| جلب الآن | إجراء برمجي `fetch_mail` | بحسب حالة السجل | لا | زر «جلب الآن»: ينفذ الإجراء `fetch_mail` على «خادم البريد الوارد». | Action to fetch the mail from the current server. (`mail/models/fetchmail.py`) |
| إعادة تعيين التأكيد | إجراء برمجي `set_draft` | بحسب حالة السجل | لا | زر «إعادة تعيين التأكيد»: يعيد السجل إلى مسودة. |  (`mail/models/fetchmail.py`) |
| open_microsoft_outlook_uri | إجراء برمجي `open_microsoft_outlook_uri` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. | Open the URL to accept the Outlook permission.  This is done with an action, so we can force the user the save the form. We need him to save the form so the current mail server record exist in DB and we can include the record ID in the URL. (`microsoft_outlook/models/microsoft_outlook_mixin.py`) |
| open_google_gmail_uri | إجراء برمجي `open_google_gmail_uri` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. | Open the URL to accept the Gmail permission.  This is done with an action, so we can force the user the save the form. We need him to save the form so the current mail server record exist in DB, and we can include the record ID in the URL. (`google_gmail/models/google_gmail_mixin.py`) |

#### حالات السجل

غير مؤكد ← تم التأكيد

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** خادم البريد الوارد، Username
- **فلاتر جاهزة:** بروتوكول IMAP، POP، SSL، مؤرشف

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_use_google_gmail_service` في `google_gmail/models/fetchmail_server.py`
- تحقق برمجي `_check_use_microsoft_outlook_service` في `microsoft_outlook/models/fetchmail_server.py`

<a id="s96"></a>

### 10.28 رسائل البريد الإلكتروني — Emails

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / رسائل البريد الإلكتروني
- **Path:** Settings / Technical / Email / Emails
- **البيانات:** Outgoing Mail (`mail.mail`، الجدول `mail_mail`)
- **عدد السجلات في نسخة الاختبار:** 1
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «Outgoing Mail».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / البريد الإلكتروني / خوادم البريد الصادر؛ الإعدادات / تقني / البريد الإلكتروني / خوادم البريد الوارد؛ الإعدادات / تقني / هيكل قاعدة البيانات / المرفقات؛ المشتريات / الطلبات / الموردون

![رسائل البريد الإلكتروني: قائمة السجلات](images/m96_1.jpg)

*الصورة: رسائل البريد الإلكتروني — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | التاريخ | عمود | تاريخ ووقت؛ منقول آلياً من mail_message_id.date |
| 5 | الموضوع | عمود | نص قصير؛ منقول آلياً من mail_message_id.subject |
| 6 | المستخدم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «جهة الاتصال» (res.partner)؛ منقول آلياً من mail_message_id.author_id؛ كاتب الرسالة. إذا لم يتم تعيينه، قد يحتوي الحقل email_from على عنوان بريد إلكتروني لا ينتمي لأي شريك في النظام. |
| 7 | الحالة | عمود | قائمة اختيارات ثابتة؛ الخيارات: الصادرة، تم الإرسال، تم الاستلام، فشل التسليم، تم الإلغاء |

![رسائل البريد الإلكتروني: السجل](images/m96_2.jpg)

*الصورة: رسائل البريد الإلكتروني — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | إعادة المحاولة | زر | زر «إعادة المحاولة»: ينفذ الإجراء `mark_outgoing` على «Outgoing Mail». |
| 2 | تم الإلغاء فشل التسليم تم الاستلام تم الإرسال الصادرة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 3 | المتن | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | المرفقات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | سبب الفشل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | Subject | حقل | نص قصير، اختياري؛ منقول آلياً من mail_message_id.subject |
| 7 | Author | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «جهة الاتصال» (res.partner)؛ منقول آلياً من mail_message_id.author_id؛ كاتب الرسالة. إذا لم يتم تعيينه، قد يحتوي الحقل email_from على عنوان بريد إلكتروني لا ينتمي لأي شريك في النظام. |
| 8 | Date | حقل | تاريخ ووقت، اختياري؛ منقول آلياً من mail_message_id.date |
| 9 | From | حقل | نص قصير، اختياري؛ منقول آلياً من mail_message_id.email_from؛ عنوان البريد الإلكتروني للمرسل. يتم استخدام هذا الحقل عندما يتعذر وجود شريك مطابق ويستبدل حقل author_id في المحادثات. |
| 10 | To (Partners) | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «جهة الاتصال» (res.partner) |
| 11 | Cc (Partners) | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «جهة الاتصال» (res.partner) |
| 12 | Reply-To | حقل | نص قصير، اختياري؛ منقول آلياً من mail_message_id.reply_to؛ عنوان البريد للرد. ضبط عنوان الرد reply_to سيتجاوز الإنشاء التلقائي للمحادثة. |
| 13 | Rich-text Contents | حقل | نص منسق، اختياري؛ يُحسب آلياً (_compute_body_content) ولا يُحفظ |
| 14 | الرد | زر | يفتح شاشة «إنشاء رسالة جديدة». |

![رسائل البريد الإلكتروني: السجل — تبويب «المرفقات»](images/m96_2_1.jpg)

*الصورة: رسائل البريد الإلكتروني — السجل — تبويب «المرفقات»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | إعادة المحاولة | زر | زر «إعادة المحاولة»: ينفذ الإجراء `mark_outgoing` على «Outgoing Mail». |
| 2 | تم الإلغاء فشل التسليم تم الاستلام تم الإرسال الصادرة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 3 | المتن | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | المرفقات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | سبب الفشل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | Subject | حقل | نص قصير، اختياري؛ منقول آلياً من mail_message_id.subject |
| 7 | Author | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «جهة الاتصال» (res.partner)؛ منقول آلياً من mail_message_id.author_id؛ كاتب الرسالة. إذا لم يتم تعيينه، قد يحتوي الحقل email_from على عنوان بريد إلكتروني لا ينتمي لأي شريك في النظام. |
| 8 | Date | حقل | تاريخ ووقت، اختياري؛ منقول آلياً من mail_message_id.date |
| 9 | From | حقل | نص قصير، اختياري؛ منقول آلياً من mail_message_id.email_from؛ عنوان البريد الإلكتروني للمرسل. يتم استخدام هذا الحقل عندما يتعذر وجود شريك مطابق ويستبدل حقل author_id في المحادثات. |
| 10 | To (Partners) | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «جهة الاتصال» (res.partner) |
| 11 | Cc (Partners) | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «جهة الاتصال» (res.partner) |
| 12 | Reply-To | حقل | نص قصير، اختياري؛ منقول آلياً من mail_message_id.reply_to؛ عنوان البريد للرد. ضبط عنوان الرد reply_to سيتجاوز الإنشاء التلقائي للمحادثة. |
| 13 | Unrestricted Attachments | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «مرفق» (ir.attachment)؛ يُحسب آلياً (_compute_restricted_attachments) ولا يُحفظ |
| 14 | الرد | زر | يفتح شاشة «إنشاء رسالة جديدة». |

![رسائل البريد الإلكتروني: السجل — تبويب «سبب الفشل»](images/m96_2_2.jpg)

*الصورة: رسائل البريد الإلكتروني — السجل — تبويب «سبب الفشل»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | إعادة المحاولة | زر | زر «إعادة المحاولة»: ينفذ الإجراء `mark_outgoing` على «Outgoing Mail». |
| 2 | تم الإلغاء فشل التسليم تم الاستلام تم الإرسال الصادرة | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 3 | المتن | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | المرفقات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | سبب الفشل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | Subject | حقل | نص قصير، اختياري؛ منقول آلياً من mail_message_id.subject |
| 7 | Author | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «جهة الاتصال» (res.partner)؛ منقول آلياً من mail_message_id.author_id؛ كاتب الرسالة. إذا لم يتم تعيينه، قد يحتوي الحقل email_from على عنوان بريد إلكتروني لا ينتمي لأي شريك في النظام. |
| 8 | Date | حقل | تاريخ ووقت، اختياري؛ منقول آلياً من mail_message_id.date |
| 9 | From | حقل | نص قصير، اختياري؛ منقول آلياً من mail_message_id.email_from؛ عنوان البريد الإلكتروني للمرسل. يتم استخدام هذا الحقل عندما يتعذر وجود شريك مطابق ويستبدل حقل author_id في المحادثات. |
| 10 | To (Partners) | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «جهة الاتصال» (res.partner) |
| 11 | Cc (Partners) | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «جهة الاتصال» (res.partner) |
| 12 | Reply-To | حقل | نص قصير، اختياري؛ منقول آلياً من mail_message_id.reply_to؛ عنوان البريد للرد. ضبط عنوان الرد reply_to سيتجاوز الإنشاء التلقائي للمحادثة. |
| 13 | Failure Reason | حقل | نص طويل، اختياري؛ سبب الفشل. عادةً ما يكون هذا هو الخطأ الذي يعرضه خادم البريد الإلكتروني، ويتم تخزينه لتسهيل عملية تصحيح مشاكل المراسلات. |
| 14 | الرد | زر | يفتح شاشة «إنشاء رسالة جديدة». |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Status | Status | `state` | قائمة اختيارات ثابتة | اختياري | الصادرة | الخيارات: الصادرة، تم الإرسال، تم الاستلام، فشل التسليم، تم الإلغاء | يُختار من القائمة المنسدلة |   |  |
| Related Document Model | Related Document Model | `model` | نص قصير | اختياري |  | منقول آلياً من mail_message_id.model | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Related Document ID | Related Document ID | `res_id` | مرجع | اختياري |  | منقول آلياً من mail_message_id.res_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Mail Message Id Int | Mail Message Id Int | `mail_message_id_int` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_mail_message_id_int) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Subject | Subject | `subject` | نص قصير | اختياري |  | منقول آلياً من mail_message_id.subject | لا يُدخل (للعرض فقط) |   |  |
| المستخدم | Author | `author_id` | اختيار سجل واحد من شاشة أخرى | اختياري | Administrator | من «جهة الاتصال» (res.partner)؛ منقول آلياً من mail_message_id.author_id | لا يُدخل (للعرض فقط) |   | كاتب الرسالة. إذا لم يتم تعيينه، قد يحتوي الحقل email_from على عنوان بريد إلكتروني لا ينتمي لأي شريك في النظام. |
| Date | Date | `date` | تاريخ ووقت | اختياري | 2026-12-31 20:53:33 | منقول آلياً من mail_message_id.date | لا يُدخل (للعرض فقط) |   |  |
| From | From | `email_from` | نص قصير | اختياري |  | منقول آلياً من mail_message_id.email_from | لا يُدخل (للعرض فقط) |   | عنوان البريد الإلكتروني للمرسل. يتم استخدام هذا الحقل عندما يتعذر وجود شريك مطابق ويستبدل حقل author_id في المحادثات. |
| To | To | `email_to` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   | مستلمي الرسائل (رسائل البريد الإلكتروني) |
| To (Partners) | To (Partners) | `recipient_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «جهة الاتصال» (res.partner) | يُختار واحد أو أكثر من القائمة |   |  |
| Cc (Partners) | Cc (Partners) | `recipient_cc_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «جهة الاتصال» (res.partner) | يُختار واحد أو أكثر من القائمة |   |  |
| Cc | Cc | `email_cc` | نص قصير | اختياري |  |  | يُكتب باليد |   | مستلمو رسالة النسخة الكربونية |
| Reply-To | Reply-To | `reply_to` | نص قصير | اختياري |  | منقول آلياً من mail_message_id.reply_to | لا يُدخل (للعرض فقط) |   | عنوان البريد للرد. ضبط عنوان الرد reply_to سيتجاوز الإنشاء التلقائي للمحادثة. |
| Scheduled Send Date | Scheduled Send Date | `scheduled_date` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |   | إذا كان معداً، سيقوم منظم قائمة الانتظار بإرسال الرسالة بعد التاريخ. إذا لم يكن معداً، سيتم إرسال الرسالة في أقرب فرصة، إلا إذا تم تحديد المنطقة الزمنية، فسيتم عندها اعتبارها كجزء من المنطقة الزمنية للتوقيت العالمي المنسق. |
| Rich-text Contents | Rich-text Contents | `body_content` | نص منسق | اختياري |  | يُحسب آلياً (_compute_body_content) ولا يُحفظ | لا يُدخل (للعرض فقط) | المتن  |  |
| Auto Delete | Auto Delete | `auto_delete` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | متقدم / الحالة يظهر بشرط | يزيل هذا الخيار بشكل دائم أي أثر للبريد الإلكتروني بعد إرساله، بالإضافة إلى الآثار الموجودة في القائمة التقنية في الإعدادات، في سبيل توفير مساحة التخزين لقاعدة بيانك في النظام. |
| Notification Email | Notification Email | `is_notification` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | متقدم / الحالة  | تم إنشاء رسالة لإخطار الأشخاص بـ mail.message موجودة |
| Type | Type | `message_type` | قائمة اختيارات ثابتة | إلزامي | البريد الإلكتروني الصادر | منقول آلياً من mail_message_id.message_type؛ الخيارات: البريد الإلكتروني الوارد، تعليق، البريد الإلكتروني الصادر، إشعار من النظام، الإشعارات المستهدفة المؤتمتة، | لا يُدخل (للعرض فقط) | متقدم / الحالة  | يُستخدم لوضع الرسائل المنشأة في فئات 'البريد الإلكتروني': يتم إنشاؤها عن طريق البريد الوارد. على سبيل المثال: بوابة البريد 'تعليق': يتم إنشاؤه من خلال مدخلات المستخدمين. على سبيل المثال: من خلال تطبيق المناقشة أو الإنشاء 'email_outgoing': يتم إنشاؤها عن طريق ا |
| Outgoing mail server | Outgoing mail server | `mail_server_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «خادم البريد الإلكتروني» (ir.mail_server)؛ منقول آلياً من mail_message_id.mail_server_id | لا يُدخل (للعرض فقط) | متقدم / الحالة  |  |
| Message-Id | Message-Id | `message_id` | نص قصير | اختياري |  | منقول آلياً من mail_message_id.message_id | لا يُدخل (للعرض فقط) | متقدم / الترويسات  | معرف الرسالة الفريد |
| References | References | `references` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | متقدم / الترويسات  | مراجع الرسائل، مثل معرفات الرسائل السابقة |
| Inbound Mail Server | Inbound Mail Server | `fetchmail_server_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «خادم البريد الوارد» (fetchmail.server) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | متقدم / الترويسات  |  |
| Headers | Headers | `headers` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | متقدم / الترويسات  |  |
| Restricted attachments | Restricted attachments | `restricted_attachment_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_restricted_attachments) ولا يُحفظ | لا يُدخل (للعرض فقط) | المرفقات  |  |
| Unrestricted Attachments | Unrestricted Attachments | `unrestricted_attachment_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مرفق» (ir.attachment)؛ يُحسب آلياً (_compute_restricted_attachments) ولا يُحفظ | لا يُدخل (للعرض فقط) | المرفقات  |  |
| Failure Reason | Failure Reason | `failure_reason` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | سبب الفشل  | سبب الفشل. عادةً ما يكون هذا هو الخطأ الذي يعرضه خادم البريد الإلكتروني، ويتم تخزينه لتسهيل عملية تصحيح مشاكل المراسلات. |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إرسال وإغلاق | إجراء برمجي `action_send_and_close` | بحسب حالة السجل | لا | زر «إرسال وإغلاق»: يرسل السجل (بريد أو رسالة). | An action sending the selected mail and redirecting to mail.mail list view. (`mail/models/mail_mail.py`) |
| إعادة المحاولة | إجراء برمجي `mark_outgoing` | بحسب حالة السجل | لا | زر «إعادة المحاولة»: ينفذ الإجراء `mark_outgoing` على «Outgoing Mail». |  (`mail/models/mail_mail.py`) |
| إلغاء | إجراء برمجي `cancel` | بحسب حالة السجل | لا | زر «إلغاء»: يلغي السجل. |  (`mail/models/mail_mail.py`) |
| article | إجراء برمجي `action_open_document` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. | Opens the related record based on the model and ID (`mail/models/mail_mail.py`) |
| الرد | يفتح شاشة `114` | بحسب حالة السجل | لا | يفتح شاشة «إنشاء رسالة جديدة». |  |

#### حالات السجل

الصادرة ← تم الإرسال ← تم الاستلام ← فشل التسليم ← تم الإلغاء

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** البريد الإلكتروني، Date، Author، To (Partners)، Cc (Partners)، Related Document Model، Related Document ID
- **فلاتر جاهزة:** تم الاستلام، الصادرة، تم الإرسال، فشل، البريد الإلكتروني الصادر، البريد الإلكتروني الوارد، تعليق، إشعار، الحالة، الكاتب، محادثة، التاريخ
- **تجميع حسب:** الحالة، الكاتب، محادثة، التاريخ

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_mail_server_id` في `mail/models/mail_mail.py`

<a id="s142"></a>

### 10.29 رسائل البريد الإلكتروني الموجزة — Digest Emails

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / رسائل البريد الإلكتروني الموجزة
- **Path:** Settings / Technical / Email / Digest Emails
- **البيانات:** الموجز (`digest.digest`، الجدول `digest_digest`)
- **عدد السجلات في نسخة الاختبار:** 1
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «الموجز».
- **من يرى الشاشة في القائمة:** صلاحيات الوصول
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ صلاحيات الوصول (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون

![رسائل البريد الإلكتروني الموجزة: قائمة السجلات](images/m142_1.jpg)

*الصورة: رسائل البريد الإلكتروني الموجزة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اللقب | عمود | نص قصير |
| 5 | الوتيرة | عمود | قائمة اختيارات ثابتة؛ الخيارات: يوميًا، أسبوعيًا، شهرياً، ربع سنوي |

![رسائل البريد الإلكتروني الموجزة: السجل](images/m142_2.jpg)

*الصورة: رسائل البريد الإلكتروني الموجزة — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | إرسال الآن | زر | زر «إرسال الآن»: يرسل السجل (بريد أو رسالة). |
| 2 | Test | زر | زر «Test»: تجربة. |
| 3 | تعطيل | زر | زر «تعطيل»: ينفذ الإجراء `action_deactivate` على «الموجز». |
| 4 | المؤشرات الرئيسية للأداء | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | المستلمين | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | Name | حقل | نص قصير، إلزامي |
| 7 | يوميًا | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: يوميًا، أسبوعيًا، شهرياً، ربع سنوي |
| 8 | Next Mailing Date | حقل | تاريخ، اختياري |
| 9 | المستخدمين المتصلين | حقل | نعم / لا (مربع اختيار)، اختياري |
| 10 | الرسائل المرسلة | حقل | نعم / لا (مربع اختيار)، اختياري |
| 11 | سندات الصرف المخزني | حقل | نعم / لا (مربع اختيار)، اختياري |
| 12 | سندات الاستلام | حقل | نعم / لا (مربع اختيار)، اختياري |
| 13 | الإيرادات | حقل | نعم / لا (مربع اختيار)، اختياري |
| 14 | مبيعات نقطة البيع | حقل | نعم / لا (مربع اختيار)، اختياري |

![رسائل البريد الإلكتروني الموجزة: السجل — تبويب «المستلمين»](images/m142_2_1.jpg)

*الصورة: رسائل البريد الإلكتروني الموجزة — السجل — تبويب «المستلمين»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | إرسال الآن | زر | زر «إرسال الآن»: يرسل السجل (بريد أو رسالة). |
| 2 | Test | زر | زر «Test»: تجربة. |
| 3 | تعطيل | زر | زر «تعطيل»: ينفذ الإجراء `action_deactivate` على «الموجز». |
| 4 | المؤشرات الرئيسية للأداء | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | المستلمين | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | Name | حقل | نص قصير، إلزامي |
| 7 | يوميًا | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: يوميًا، أسبوعيًا، شهرياً، ربع سنوي |
| 8 | Next Mailing Date | حقل | تاريخ، اختياري |
| 9 | Recipients | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «المستخدم» (res.users) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Is user subscribed | Is user subscribed | `is_subscribed` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_subscribed) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Periodicity | Periodicity | `periodicity` | قائمة اختيارات ثابتة | إلزامي | يوميًا | الخيارات: يوميًا، أسبوعيًا، شهرياً، ربع سنوي | يُختار من القائمة المنسدلة |   |  |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | اختياري | مطعم الريف اليمني | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Next Mailing Date | Next Mailing Date | `next_run_date` | تاريخ | اختياري |  |  | من التقويم أو يُكتب |   |  |
| Connected Users | Connected Users | `kpi_res_users_connected` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | المؤشرات الرئيسية للأداء / عام  |  |
| Messages Sent | Messages Sent | `kpi_mail_message_total` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | المؤشرات الرئيسية للأداء / عام  |  |
| Deliveries | Deliveries | `kpi_stock_delivery_count` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | المؤشرات الرئيسية للأداء / المخزون  |  |
| Receipts | Receipts | `kpi_stock_receipt_count` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | المؤشرات الرئيسية للأداء / المخزون  |  |
| Revenue | Revenue | `kpi_account_total_revenue` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | المؤشرات الرئيسية للأداء / الفوترة  |  |
| POS Sales | POS Sales | `kpi_pos_total` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | المؤشرات الرئيسية للأداء / نقطة البيع  |  |
| Recipients | Recipients | `user_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «المستخدم» (res.users) | يُختار واحد أو أكثر من القائمة | المستلمين  |  |
| Status | Status | `state` | قائمة اختيارات ثابتة | اختياري | مفعل | الخيارات: مفعل، معطل | يُختار من القائمة المنسدلة |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| تفعيل | إجراء برمجي `action_activate` | بحسب حالة السجل | لا | زر «تفعيل»: ينفذ الإجراء `action_activate` على «الموجز». |  (`digest/models/digest.py`) |
| إرسال الآن | إجراء برمجي `action_send_manual` | بحسب حالة السجل | لا | زر «إرسال الآن»: يرسل السجل (بريد أو رسالة). | Manually send digests emails to all registered users. In that case do not update periodicity as this is not an automation rule that could be considered as unwanted spam. (`digest/models/digest.py`) |
| Test | إجراء برمجي `action_launch_test_wizard` | دائماً | لا | زر «Test»: تجربة. |  (`digest/models/digest.py`) |
| تعطيل | إجراء برمجي `action_deactivate` | بحسب حالة السجل | لا | زر «تعطيل»: ينفذ الإجراء `action_deactivate` على «الموجز». |  (`digest/models/digest.py`) |

#### حالات السجل

مفعل ← معطل

#### البحث والفلاتر

- **يُبحث في:** Name، Recipients
- **فلاتر جاهزة:** مفعل، معطل، الوتيرة
- **تجميع حسب:** الوتيرة

<a id="s100"></a>

### 10.30 قوالب البريد الإلكتروني — Email Templates

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / قوالب البريد الإلكتروني
- **Path:** Settings / Technical / Email / Email Templates
- **البيانات:** قالب البريد الإلكتروني (`mail.template`، الجدول `mail_template`)
- **عدد السجلات في نسخة الاختبار:** 30
- **طرق العرض:** form,list
- **الهدف:** عرض وإدارة سجلات «قالب البريد الإلكتروني».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ الدور / مستخدم بصلاحيات محدودة (تإح)؛ محرر قالب البريد (ع)؛ محرر قالب البريد (تإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / الإجراءات / إجراءات النافذة؛ الإعدادات / تقني / البريد الإلكتروني / خوادم البريد الصادر؛ الإعدادات / تقني / التقارير / التقارير؛ الإعدادات / تقني / هيكل قاعدة البيانات / المرفقات؛ الإعدادات / تقني / هيكل قاعدة البيانات / النماذج

![قوالب البريد الإلكتروني: قائمة السجلات](images/m100_1.jpg)

*الصورة: قوالب البريد الإلكتروني — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | المالك | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users) |
| 6 | وصف القالب | عمود | نص طويل؛ يستخدم هذا الحقل للوصف الداخلي لاستخدام القالب. |

![قوالب البريد الإلكتروني: السجل](images/m100_2.jpg)

*الصورة: قوالب البريد الإلكتروني — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | معاينة | زر | زر «معاينة»: يفتح شاشة مرتبطة. |
| 2 | إعادة ضبط القالب | زر | يفتح شاشة «إعادة ضبط قالب البريد». |
| 3 | المتن | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الخيارات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Name | حقل | نص قصير، اختياري |
| 6 | Applies to | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «النموذج» (ir.model) |
| 7 | Subject | حقل | نص قصير، اختياري؛ الموضوع (يمكن استخدام العناصر النائبة هنا) |
| 8 | Body | حقل | نص منسق، اختياري |

![قوالب البريد الإلكتروني: السجل — تبويب «الخيارات»](images/m100_2_1.jpg)

*الصورة: قوالب البريد الإلكتروني — السجل — تبويب «الخيارات»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | معاينة | زر | زر «معاينة»: يفتح شاشة مرتبطة. |
| 2 | إعادة ضبط القالب | زر | يفتح شاشة «إعادة ضبط قالب البريد». |
| 3 | المتن | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الخيارات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Name | حقل | نص قصير، اختياري |
| 6 | Applies to | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «النموذج» (ir.model) |
| 7 | Subject | حقل | نص قصير، اختياري؛ الموضوع (يمكن استخدام العناصر النائبة هنا) |
| 8 | Template Description | حقل | نص طويل، اختياري؛ يستخدم هذا الحقل للوصف الداخلي لاستخدام القالب. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Sidebar action | Sidebar action | `ref_ir_act_window` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نافذة الإجراء» (ir.actions.act_window) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط | إجراء الشريط الجانبي الذي يجعل القالب متاحاً في السجلات المتعلقة بنموذج المستند |
| Template Filename | Template Filename | `template_fs` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط | الملف الذي يأتي منه القالب. يُستخدَم لإعادة تعيين القالب الذي به خلل. |
| Is Template Editor | Is Template Editor | `is_template_editor` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_template_editor) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| اسم القالب | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Applies to | Applies to | `model_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Subject | Subject | `subject` | نص قصير | اختياري |  |  | يُكتب باليد |   | الموضوع (يمكن استخدام العناصر النائبة هنا) |
| Related Document Model | Related Document Model | `model` | نص قصير | اختياري |  | منقول آلياً من model_id.model | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Can Write | Can Write | `can_write` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_can_write) ولا يُحفظ | لا يُدخل (للعرض فقط) | المتن يظهر بشرط | بوسع المستخدم الحالي تعديل القالب |
| Body | Body | `body_html` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص، وللقراءة فقط في بعض الحالات | المتن  |  |
| Send From | Send From | `email_from` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات  | عنوان البريد الإلكتروني للمرسل (يمكن استخدام العناصر النائبة هنا). إذا لم يتم تعيينها، فسوف تكون القيمة الافتراضية هي لقب بريد الناشر الإلكتروني، إذا كان قد تمت تهيئته، أو عنوان البريد الإلكتروني. |
| Default Recipients | Default Recipients | `use_default_to` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | الإعدادات  | المستلمين الافتراضيين للسجل: -الشريك (باستخدام المعرف المحدد على شريك أو في حقل partner_id) أو -البريد الإلكتروني (باستخدام email_from أو حقل البريد الكتروني) |
| To (Emails) | To (Emails) | `email_to` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات يظهر بشرط | عناوين المستلمين مفصول بفواصل (يمكن استخدام العناصر النائبة هنا) |
| To (Partners) | To (Partners) | `partner_to` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات يظهر بشرط | Comma-separated ids of recipient To partners (placeholders may be used here) |
| Cc | Cc | `email_cc` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات يظهر بشرط | مستلمو النسخة الكربونية (يمكن استخدام العناصر النائبة هنا) |
| Cc (Partners) | Cc (Partners) | `partner_cc` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات يظهر بشرط | Comma-separated ids of recipient Cc partners (placeholders may be used here) |
| Reply To Address | Reply To Address | `reply_to` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات  |  |
| Language | Language | `lang` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات  | Optional translation language (ISO code) to select when sending out an email. If not set, the main partner's language will be used. This should usually be a placeholder expression that provides the appropriate language, e.g. {{ object.partner_id.lang }}. |
| Has Mail Server | Has Mail Server | `has_mail_server` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_has_mail_server) ولا يُحفظ | لا يُدخل (للعرض فقط) | الإعدادات يظهر بشرط |  |
| Outgoing Mail Server | Outgoing Mail Server | `mail_server_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «خادم البريد الإلكتروني» (ir.mail_server) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | الإعدادات يظهر بشرط | خادم البريد الوارد الاختياري المفضل. إذا لم يتم تعيينه، فسوف يُستخدَم الخادم ذو الأولية القصوى. |
| Auto Delete | Auto Delete | `auto_delete` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | الإعدادات  | يزيل هذا الخيار بشكل دائم أي أثر للبريد الإلكتروني بعد إرساله، بالإضافة إلى الآثار الموجودة في القائمة التقنية في الإعدادات، في سبيل توفير مساحة التخزين لقاعدة بيانك في النظام. |
| Send Date | Scheduled Date | `scheduled_date` | نص قصير | اختياري |  |  | يُكتب باليد | الإعدادات  | إذا كان محددًا، سيقوم منظم قائمة الانتظار بإرسال الرسالة بعد التاريخ. إن لم يكن محددًا، سيتم إرسال الرسالة في أقرب فرصة. بإمكانك استخدام تعبير التعبيرات الديناميكية. |
| Has Dynamic Reports | Has Dynamic Reports | `has_dynamic_reports` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_has_dynamic_reports) ولا يُحفظ | لا يُدخل (للعرض فقط) | الخيارات يظهر بشرط |  |
| Attachments | Attachments | `attachment_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مرفق» (ir.attachment) | يُختار واحد أو أكثر من القائمة | الخيارات  |  |
| Dynamic Reports | Dynamic Reports | `report_template_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «إجراء التقرير» (ir.actions.report) | يُختار واحد أو أكثر من القائمة | الخيارات يظهر بشرط |  |
| Owner | Owner | `user_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات | الخيارات يظهر بشرط |  |
| Template Description | Template Description | `description` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الخيارات  | يستخدم هذا الحقل للوصف الداخلي لاستخدام القالب. |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| معاينة | إجراء برمجي `action_open_mail_preview` | دائماً | لا | زر «معاينة»: يفتح شاشة مرتبطة. |  (`mail/models/mail_template.py`) |
| إعادة ضبط القالب | يفتح شاشة `116` | بحسب حالة السجل | لا | يفتح شاشة «إعادة ضبط قالب البريد». |  |
| إضافة إجراء سياقي | إجراء برمجي `create_action` | بحسب حالة السجل | لا | زر «إضافة إجراء سياقي»: ينشئ سجلاً. |  (`mail/models/mail_template.py`) |
| إزالة الإجراء السياقي | إجراء برمجي `unlink_action` | بحسب حالة السجل | لا | زر «إزالة الإجراء السياقي»: ينفذ الإجراء `unlink_action` على «قالب البريد الإلكتروني». |  (`mail/models/mail_template.py`) |

#### البحث والفلاتر

- **يُبحث في:** القوالب، Language، Related Document Model، Applies to
- **فلاتر جاهزة:** قوالبي، القوالب الأساسية، قوالب مخصصة، خادم SMTP، النموذج
- **تجميع حسب:** خادم SMTP، النموذج

<a id="s143"></a>

### 10.31 نصائح الموجز — Digest Tips

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / نصائح الموجز
- **Path:** Settings / Technical / Email / Digest Tips
- **البيانات:** Digest Tip (`digest.tip`، الجدول `digest_tip`)
- **عدد السجلات في نسخة الاختبار:** 14
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «Digest Tip».
- **من يرى الشاشة في القائمة:** صلاحيات الوصول
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ صلاحيات الوصول (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المجموعات؛ الإعدادات / المستخدمون والشركات / المستخدمون

![نصائح الموجز: قائمة السجلات](images/m143_1.jpg)

*الصورة: نصائح الموجز — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح؛ يستخدم لعرض ملاحظة موجزة في قالب البريد الإلكتروني حسب الطلب |
| 5 | الاسم | عمود | نص قصير |
| 6 | المجموعة المصرح لها | عمود | اختيار سجل واحد من شاشة أخرى؛ من «مجموعات الوصول» (res.groups) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Tip description | Tip description | `tip_description` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص |   |  |
| Authorized Group | Authorized Group | `group_id` | اختيار سجل واحد من شاشة أخرى | اختياري | الدور / مستخدم بصلاحيات محدودة | من «مجموعات الوصول» (res.groups) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Recipients | Recipients | `user_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «المستخدم» (res.users) | يُختار واحد أو أكثر من القائمة |   | المستخدمين الذين استلموا هذه النصيحة بالفعل |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name، Tip description، Authorized Group

<a id="s98"></a>

### 10.32 نطاقات الألقاب — Alias Domains

- **المسار:** الإعدادات / تقني / البريد الإلكتروني / نطاقات الألقاب
- **Path:** Settings / Technical / Email / Alias Domains
- **البيانات:** نطاق البريد الإلكتروني (`mail.alias.domain`، الجدول `mail_alias_domain`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «نطاق البريد الإلكتروني».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ صلاحيات الوصول (عتإح)

![نطاقات الألقاب: قائمة السجلات](images/m98_1.jpg)

*الصورة: نطاقات الألقاب — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | الاسم | عمود | نص قصير؛ نطاق البريد الإلكتروني مثال: 'example.com' في 'odoo@example.com' |
| 6 | اللقب المرتد | عمود | نص قصير؛ الجزء المحلي من البريد الإلكتروني الذي يُستخدَم "لمسار العودة" عندما ترتد رسائل البريد الإلكتروني  مثال: 'bounce' في 'bounce@example.com' |
| 7 | الاسم المستعار Catchall | عمود | نص قصير؛ الجزء العام من البريد الإلكتروني المستخدَم لـ "الرد على" لتجميع الإجابات. مثال: 'catchall' في 'catchall@example.com' |
| 8 | لقب "من" الافتراضي | عمود | نص قصير؛ الافتراضي عندما لا يطابق فلاتر خادم البريد الصادر. إما أن يكون جزءاً محلياً (مثال: "الإشعارات") أو عنوان بريد إلكتروني كامل (مثال: "notifications@example.com") لتجاوز كافة رسائل ال |

![نطاقات الألقاب: سجل جديد (لم يُحفظ)](images/m98_2.jpg)

*الصورة: نطاقات الألقاب — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | النطاق? | حقل | نص قصير، إلزامي؛ نطاق البريد الإلكتروني مثال: 'example.com' في 'odoo@example.com' |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| النطاق | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   | نطاق البريد الإلكتروني مثال: 'example.com' في 'odoo@example.com' |
| Bounce Alias | Bounce Alias | `bounce_alias` | نص قصير | إلزامي | bounce |  | يُكتب باليد |  يظهر بشرط | الجزء المحلي من البريد الإلكتروني الذي يُستخدَم "لمسار العودة" عندما ترتد رسائل البريد الإلكتروني  مثال: 'bounce' في 'bounce@example.com' |
| Catchall Alias | Catchall Alias | `catchall_alias` | نص قصير | إلزامي | catchall |  | يُكتب باليد |  يظهر بشرط | الجزء العام من البريد الإلكتروني المستخدَم لـ "الرد على" لتجميع الإجابات. مثال: 'catchall' في 'catchall@example.com' |
| Default From Alias | Default From Alias | `default_from` | نص قصير | اختياري | notifications |  | يُكتب باليد |  يظهر بشرط | الافتراضي عندما لا يطابق فلاتر خادم البريد الصادر. إما أن يكون جزءاً محلياً (مثال: "الإشعارات") أو عنوان بريد إلكتروني كامل (مثال: "notifications@example.com") لتجاوز كافة رسائل البريد الإلكتروني الصادرة. |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name، Bounce Alias، Catchall Alias

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_bounce_catchall_uniqueness` في `mail/models/mail_alias_domain.py`
- Should match a sanitized version of itself, otherwise raise to warn user (do not dynamically change it, would be confusing). (`_check_name`)
- قاعدة في قاعدة البيانات `mail_alias_domain_bounce_email_uniques`: Bounce emails should be unique
- قاعدة في قاعدة البيانات `mail_alias_domain_catchall_email_uniques`: Catchall emails should be unique

<a id="s133"></a>

### 10.33 التذكيرات — Reminders

- **المسار:** الإعدادات / تقني / التقويم / التذكيرات
- **Path:** Settings / Technical / Calendar / Reminders
- **البيانات:** تنبيه الفعالية (`calendar.alarm`، الجدول `calendar_alarm`)
- **عدد السجلات في نسخة الاختبار:** 8
- **طرق العرض:** kanban,list,form
- **الهدف:** عرض وإدارة سجلات «تنبيه الفعالية».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / البريد الإلكتروني / قوالب البريد الإلكتروني؛ الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / قوالب الرسائل النصية القصيرة

![التذكيرات: قائمة السجلات](images/m133_1.jpg)

*الصورة: التذكيرات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر |  |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | بطاقة سجل | بطاقة | بطاقة سجل: الضغط عليها يفتح السجل. |

![التذكيرات: السجل](images/m133_2.jpg)

*الصورة: التذكيرات — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: إشعار، البريد الإلكتروني، الرسائل النصية القصيرة |
| 2 | Remind Before | حقل | رقم صحيح، إلزامي |
| 3 | Unit | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: الدقائق، ساعات، الأيام |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |  يظهر بشرط |  |
| Type | Type | `alarm_type` | قائمة اختيارات ثابتة | إلزامي | البريد الإلكتروني | الخيارات: إشعار، البريد الإلكتروني، الرسائل النصية القصيرة | يُختار من القائمة المنسدلة |   |  |
| Remind Before | Remind Before | `duration` | رقم صحيح | إلزامي | 1 |  | يُكتب رقماً |   |  |
| Unit | Unit | `interval` | قائمة اختيارات ثابتة | إلزامي | ساعات | الخيارات: الدقائق، ساعات، الأيام | يُختار من القائمة المنسدلة |   |  |
| Email Template | Email Template | `mail_template_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «قالب البريد الإلكتروني» (mail.template)؛ يُحسب آلياً (_compute_mail_template_id) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | قالب مُستخدَم لتكوين محتوى رسائل البريد الإلكتروني التذكيرية. |
| SMS Template | SMS Template | `sms_template_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «قوالب الرسائل النصية القصيرة» (sms.template)؛ يُحسب آلياً (_compute_sms_template_id) ويُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | قالب مُستَخدَم لتكوين محتوى التذكير عبر الرسائل النصية القصيرة. |
| Notify Responsible | Notify Responsible | `notify_responsible` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط | When activated, the event organizer will also receive this reminder. |
| Message | Additional Message | `body` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |  يظهر بشرط | رسالة إضافية سوف يتم إرسالها مع الإشعار للتذكير |

<!--/detail-->
#### البحث والفلاتر

- **فلاتر جاهزة:** النوع
- **تجميع حسب:** النوع

<a id="s132"></a>

### 10.34 الوسوم — Tags

- **المسار:** الإعدادات / تقني / التقويم / الوسوم
- **Path:** Settings / Technical / Calendar / Tags
- **البيانات:** نوع اجتماع الفعالية (`calendar.event.type`، الجدول `calendar_event_type`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «نوع اجتماع الفعالية».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإجازات / المدير (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)

> لا توجد سجلات في هذه القائمة في نسخة الاختبار (يعرض Odoo بيانات مثال غير قابلة للفتح)، فلم تُلتقط صورة لسجل. حقول السجل موثقة أدناه من تعريف الشاشة.

![الوسوم: قائمة السجلات](images/m132_1.jpg)

*الصورة: الوسوم — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | وسم الموعد | عمود | نص قصير |
| 5 | اللون | عمود | رقم صحيح |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Color | Color | `color` | رقم صحيح | اختياري | 9 |  | يُكتب رقماً |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `calendar_event_type_name_uniq`: Tag name already exists!

<a id="s139"></a>

### 10.35 سجلات الخصوصية — Privacy Logs

- **المسار:** الإعدادات / تقني / الخصوصية / سجلات الخصوصية
- **Path:** Settings / Technical / Privacy / Privacy Logs
- **البيانات:** سجل الخصوصية (`privacy.log`، الجدول `privacy_log`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «سجل الخصوصية».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون

![سجلات الخصوصية: قائمة السجلات](images/m139_1.jpg)

*الصورة: سجلات الخصوصية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | التاريخ | عمود | تاريخ ووقت |
| 4 | مجهول الاسم | عمود | نص قصير |
| 5 | بريد إلكتروني مجهول الهوية | عمود | نص قصير |
| 6 | يتم إجراؤه بواسطة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users) |
| 7 | تفاصيل التنفيذ | عمود | نص طويل |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Anonymized Name | Anonymized Name | `anonymized_name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Anonymized Email | Anonymized Email | `anonymized_email` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Date | Date | `date` | تاريخ ووقت | إلزامي | 2026-12-31 20:53:33 |  | من التقويم والساعة |   |  |
| Handled By | Handled By | `user_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Found Records | Found Records | `records_description` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |
| Execution Details | Execution Details | `execution_details` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |
| Additional Note | Additional Note | `additional_note` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Handled By

<a id="s118"></a>

### 10.36 GIF المفضلة — GIF favorite

- **المسار:** الإعدادات / تقني / المحادثات / GIF المفضلة
- **Path:** Settings / Technical / Discuss / GIF favorite
- **البيانات:** حفظ الـ GIF المفضل من الواجهة البرمجية لـ API (`discuss.gif.favorite`، الجدول `discuss_gif_favorite`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «حفظ الـ GIF المفضل من الواجهة البرمجية لـ API».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (عتإح)؛ صلاحيات الوصول (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون

![GIF المفضلة: قائمة السجلات](images/m118_1.jpg)

*الصورة: GIF المفضلة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | المُعرف | عمود | رقم صحيح |
| 5 | معرف GIF من Tenor | عمود | نص قصير |
| 6 | أنشئ بواسطة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users) |

![GIF المفضلة: سجل جديد (لم يُحفظ)](images/m118_2.jpg)

*الصورة: GIF المفضلة — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | معرف GIF من Tenor | حقل | نص قصير، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| ID | ID | `id` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   |  |
| GIF id from Tenor | GIF id from Tenor | `tenor_gif_id` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Created by | Created by | `create_uid` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** ID

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `discuss_gif_favorite_user_gif_favorite`: User should not have duplicated favorite GIF

<a id="s108"></a>

### 10.37 الأنواع الفرعية — Subtypes

- **المسار:** الإعدادات / تقني / المحادثات / الأنواع الفرعية
- **Path:** Settings / Technical / Discuss / Subtypes
- **البيانات:** Message Subtype (`mail.message.subtype`، الجدول `mail_message_subtype`)
- **عدد السجلات في نسخة الاختبار:** 26
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «Message Subtype».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / الجميع (ع)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / المحادثات / الأنواع الفرعية

![الأنواع الفرعية: قائمة السجلات](images/m108_1.jpg)

*الصورة: الأنواع الفرعية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح؛ يستخدم لطلب الأنواع الفرعية. |
| 5 | نوع الرسالة | عمود | نص قصير؛ يمنحك النوع الفرعي للرسالة نوعًا أدق للرسالة، خاصةً لإشعارات النظام. مثلًا: قد يكون الإشعار مرتبطًا بسجل جديد (جديد)، أو بتغير مرحلة في عملية المعالجة (تغير المرحلة). تسمح الأنواع |
| 6 | النموذج | عمود | نص قصير؛ النموذج الذي ينطبق عليه النوع الفرعي. إذا كانت هذه القيمة خطأ، ينطبق النوع الفرعي على كافة النماذج. |
| 7 | افتراضي | عمود | نعم / لا (مربع اختيار)؛ التفعيل افتراضيًا عند الاشتراك. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Message Type | Message Type | `name` | نص قصير | إلزامي |  |  | يُكتب باليد | الوصف  | يمنحك النوع الفرعي للرسالة نوعًا أدق للرسالة، خاصةً لإشعارات النظام. مثلًا: قد يكون الإشعار مرتبطًا بسجل جديد (جديد)، أو بتغير مرحلة في عملية المعالجة (تغير المرحلة). تسمح الأنواع الفرعية للرسائل بضبط الإشعارات التي يريد المستخدم تلقيها على حائطه. |
| Sequence | Sequence | `sequence` | رقم صحيح | اختياري | 1 |  | يُكتب رقماً | الوصف  | يستخدم لطلب الأنواع الفرعية. |
| Model | Model | `res_model` | نص قصير | اختياري |  |  | يُكتب باليد | الوصف  | النموذج الذي ينطبق عليه النوع الفرعي. إذا كانت هذه القيمة خطأ، ينطبق النوع الفرعي على كافة النماذج. |
| Description | Description | `description` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الوصف  | الوصف الذي ستتم إضافته في الرسالة التي سيتم نشرها لهذا النوع الفرعي. إذا تُرك هذا الحقل فارغاً، ستتم إضافة الاسم عوضاً عن ذلك. |
| Default | Default | `default` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | الوصف  | التفعيل افتراضيًا عند الاشتراك. |
| Internal Only | Internal Only | `internal` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الوصف  | سوف تكون الرسائل ذات الأنواع الفرعية مرئية للموظفين فقط، وهم أعضاء المجموعة base_user |
| Hidden | Hidden | `hidden` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الوصف  | إخفاء النوع الفرعي في خيارات المتابع |
| Track Recipients | Track Recipients | `track_recipients` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الوصف  | ما إذا كان يجب عرض كافة المستلمين أو المهمين منهم فقط. |
| Parent | Parent | `parent_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «Message Subtype» (mail.message.subtype) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | الاشتراك التلقائي  | نوع فرعي رئيسي، يُستخدم للاشتراك التلقائي. لم تتم تسمية هذا الحقل بشكل صحيح. على سبيل المثال في مشروع ما، يشير parent_id من الأنواع الفرعية للمشروع إلى الأنواع الفرعية ذات الصلة بالمهام. |
| Relation field | Relation field | `relation_field` | نص قصير | اختياري |  |  | يُكتب باليد | الاشتراك التلقائي  | يستخدم هذا الحقل لربط النموذج ذو الصلة بالنوع الفرعي للنموذج عند استخدام الاشتراك التلقائي في المستند ذو الصلة. هذا الحقل يستخدم في احتساب الدالة البرمجية getattr(related_document.relation_field) |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Message Type، Model، Description
- **فلاتر جاهزة:** افتراضي

<a id="s109"></a>

### 10.38 الإشعارات — Notifications

- **المسار:** الإعدادات / تقني / المحادثات / الإشعارات
- **Path:** Settings / Technical / Discuss / Notifications
- **البيانات:** Message Notification (`mail.notification`، الجدول `mail_notification`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «Message Notification».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (عإ)؛ الدور / مستخدم بصلاحيات محدودة (ت)؛ المنصب / المدير (عإح)؛ المنصب / بوابة (ع)
- **شاشات مرتبطة:** الإعدادات / تقني / البريد الإلكتروني / رسائل البريد الإلكتروني؛ الإعدادات / تقني / المحادثات / الرسائل؛ الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / الرسائل النصية القصيرة؛ المشتريات / الطلبات / الموردون

![الإشعارات: قائمة السجلات](images/m109_1.jpg)

*الصورة: الإشعارات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الرسالة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الرسالة» (mail.message) |
| 5 | نوع الإشعار | عمود | قائمة اختيارات ثابتة؛ الخيارات: صندوق الوارد، البريد الإلكتروني، الرسائل النصية القصيرة |
| 6 | المستلم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «جهة الاتصال» (res.partner) |
| 7 | رقم الرسائل النصية القصيرة | عمود | نص قصير |
| 8 | مقروء | عمود | نعم / لا (مربع اختيار) |
| 9 | نوع الفشل | عمود | قائمة اختيارات ثابتة؛ الخيارات: خطأ غير معروف، الارتداد، تم رصده كبريد مزعج، عنوان البريد الإلكتروني غير صالح، عنوان البريد الإلكتروني المفقود، عنوان "من" غير صالح، عنوان "من" غير موجود، فشل الاتصال (مشكلة في خادم رسائل البريد الإلكتروني الصادرة)، العنوان المدرج في القائمة السوداء، انسحب، البريد الإ |

![الإشعارات: سجل جديد (لم يُحفظ)](images/m109_2.jpg)

*الصورة: الإشعارات — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | تم التوصيل جاهز للإرسال | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 4 | الرسالة | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «الرسالة» (mail.message) |
| 5 | نوع الإشعار | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: صندوق الوارد، البريد الإلكتروني، الرسائل النصية القصيرة |
| 6 | البريد الإلكتروني? | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «Outgoing Mail» (mail.mail)؛ معرف mail_mail اختياري. يستخدم بشكل أساسي لتحسين عمليات البحث. |
| 7 | المستلم | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «جهة الاتصال» (res.partner) |
| 8 | عنوان البريد الإلكتروني? | حقل | نص قصير، اختياري؛ عنوان البريد الإلكتروني للمستلم |
| 9 | رقم الرسائل النصية القصيرة | حقل | نص قصير، اختياري |
| 10 | مقروء | حقل | نعم / لا (مربع اختيار)، اختياري |
| 11 | تاريخ القراءة | حقل | تاريخ ووقت، اختياري |
| 12 | نوع الفشل | حقل | قائمة اختيارات ثابتة، اختياري؛ الخيارات: خطأ غير معروف، الارتداد، تم رصده كبريد مزعج، عنوان البريد الإلكتروني غير صالح، عنوان البريد الإلكتروني المفقود، عنوان "من" غير صالح، عنوان "من" غير موجود، فشل الاتصال (مشكلة في خادم رسائل البريد الإلكتروني الصادرة)، العنوان المدرج في القائمة السوداء، انسحب، ا |
| 13 | سبب الفشل | حقل | نص طويل، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Status | Status | `notification_status` | قائمة اختيارات ثابتة | اختياري | جاهز للإرسال | الخيارات: جاهز للإرسال، معالجة، تم الإرسال، تم التوصيل، الرسائل المرتدة، استثناء، تم الإلغاء | يُختار من القائمة المنسدلة |   |  |
| Message | Message | `mail_message_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «الرسالة» (mail.message) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | المصدر  |  |
| Notification Type | Notification Type | `notification_type` | قائمة اختيارات ثابتة | إلزامي | صندوق الوارد | الخيارات: صندوق الوارد، البريد الإلكتروني، الرسائل النصية القصيرة | يُختار من القائمة المنسدلة | المصدر  |  |
| Mail | Mail | `mail_mail_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «Outgoing Mail» (mail.mail) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | المصدر  | معرف mail_mail اختياري. يستخدم بشكل أساسي لتحسين عمليات البحث. |
| SMS | SMS | `sms_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الرسائل النصية القصيرة الصادرة» (sms.sms)؛ يُحسب آلياً (_compute_sms_id) ولا يُحفظ | لا يُدخل (للعرض فقط) | المصدر  |  |
| Recipient | Recipient | `res_partner_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | المصدر  |  |
| Mail Email Address | Mail Email Address | `mail_email_address` | نص قصير | اختياري |  |  | يُكتب باليد | المصدر  | عنوان البريد الإلكتروني للمستلم |
| SMS Number | SMS Number | `sms_number` | نص قصير | اختياري |  |  | يُكتب باليد | المصدر  |  |
| Is Read | Is Read | `is_read` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الحالة  |  |
| Read Date | Read Date | `read_date` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة | الحالة  |  |
| Failure type | Failure type | `failure_type` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: خطأ غير معروف، الارتداد، تم رصده كبريد مزعج، عنوان البريد الإلكتروني غير صالح، عنوان البريد الإلكتروني المفقود، عنوان "من" غير صالح، عنوان "من" غير مو | يُختار من القائمة المنسدلة | الحالة  |  |
| Failure reason | Failure reason | `failure_reason` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الحالة  |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Recipient

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `mail_notification_notification_partner_required`: Customer is required for inbox notification
- قاعدة في قاعدة البيانات `mail_notification_notification_partner_or_email_required`: Customer or email is required for inbox / email notification
- قاعدة في قاعدة البيانات `mail_notification_res_partner_id_is_read_notification__e5e0b7fb`: 
- قاعدة في قاعدة البيانات `mail_notification_author_id_notification_status_failure`: 
- قاعدة في قاعدة البيانات `mail_notification_unique_mail_message_id_res_partner_id_`: 

<a id="s106"></a>

### 10.39 الرسائل — Messages

- **المسار:** الإعدادات / تقني / المحادثات / الرسائل
- **Path:** Settings / Technical / Discuss / Messages
- **البيانات:** الرسالة (`mail.message`، الجدول `mail_message`)
- **عدد السجلات في نسخة الاختبار:** 1503
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «الرسالة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / الجميع (ع)؛ الدور / مستخدم بصلاحيات محدودة (ت)؛ الدور / مستخدم بصلاحيات محدودة (إ)؛ الدور / مستخدم بصلاحيات محدودة (ح)؛ المنصب / بوابة (ت)؛ المنصب / بوابة (إ)؛ المنصب / بوابة (ح)
- **شاشات مرتبطة:** الإعدادات / تقني / البريد الإلكتروني / خوادم البريد الصادر؛ الإعدادات / تقني / المحادثات / الأنواع الفرعية؛ الإعدادات / تقني / المحادثات / الإشعارات؛ الإعدادات / تقني / المحادثات / الرسائل؛ المشتريات / الطلبات / الموردون

![الرسائل: قائمة السجلات](images/m106_1.jpg)

*الصورة: الرسائل — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | التاريخ | عمود | تاريخ ووقت |
| 5 | الموضوع | عمود | نص قصير |
| 6 | الكاتب | عمود | اختيار سجل واحد من شاشة أخرى؛ من «جهة الاتصال» (res.partner)؛ كاتب الرسالة. إذا لم يتم تعيينه، قد يحتوي الحقل email_from على عنوان بريد إلكتروني لا ينتمي لأي شريك في النظام. |
| 7 | نموذج المستند ذي الصلة | عمود | نص قصير |
| 8 | معرف المستند ذي الصلة | عمود | مرجع |

![الرسائل: السجل](images/m106_2.jpg)

*الصورة: الرسائل — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | فتح المستند | زر إحصائي | يفتح شاشة مرتبطة. |
| 2 | المتن | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | البوّابة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | المستلمين | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Date | حقل | تاريخ ووقت، اختياري |
| 6 | From | حقل | نص قصير، اختياري؛ عنوان البريد الإلكتروني للمرسل. يتم استخدام هذا الحقل عندما يتعذر وجود شريك مطابق ويستبدل حقل author_id في المحادثات. |
| 7 | Author | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «جهة الاتصال» (res.partner)؛ كاتب الرسالة. إذا لم يتم تعيينه، قد يحتوي الحقل email_from على عنوان بريد إلكتروني لا ينتمي لأي شريك في النظام. |
| 8 | Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: البريد الإلكتروني الوارد، تعليق، البريد الإلكتروني الصادر، إشعار من النظام، الإشعارات المستهدفة المؤتمتة، رسالة خارج المكتب، إشعار خاص بالمستخدم، التتبع، الرسائل النصية القصيرة؛ يُستخدم لوضع الرسائل المنشأة في فئات 'البريد الإلكتروني': يتم إنشاؤها عن طريق البر |
| 9 | Subtype | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «Message Subtype» (mail.message.subtype) |
| 10 | للموظفين فقط? | حقل | نعم / لا (مربع اختيار)، اختياري؛ إخفاء للمستخدمين العوام / مستخدمي البوابة، بشكل مستقل عن تهيئة النوع الفرعي. |
| 11 | Related Document Model | حقل | نص قصير، اختياري |
| 12 | Related Document ID | حقل | مرجع، اختياري |
| 13 | Message Record Name | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_record_name) ولا يُحفظ |
| 14 | Contents | حقل | نص منسق، اختياري |

![الرسائل: السجل — تبويب «البوّابة»](images/m106_2_1.jpg)

*الصورة: الرسائل — السجل — تبويب «البوّابة»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | فتح المستند | زر إحصائي | يفتح شاشة مرتبطة. |
| 2 | المتن | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | البوّابة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | المستلمين | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Date | حقل | تاريخ ووقت، اختياري |
| 6 | From | حقل | نص قصير، اختياري؛ عنوان البريد الإلكتروني للمرسل. يتم استخدام هذا الحقل عندما يتعذر وجود شريك مطابق ويستبدل حقل author_id في المحادثات. |
| 7 | Author | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «جهة الاتصال» (res.partner)؛ كاتب الرسالة. إذا لم يتم تعيينه، قد يحتوي الحقل email_from على عنوان بريد إلكتروني لا ينتمي لأي شريك في النظام. |
| 8 | Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: البريد الإلكتروني الوارد، تعليق، البريد الإلكتروني الصادر، إشعار من النظام، الإشعارات المستهدفة المؤتمتة، رسالة خارج المكتب، إشعار خاص بالمستخدم، التتبع، الرسائل النصية القصيرة؛ يُستخدم لوضع الرسائل المنشأة في فئات 'البريد الإلكتروني': يتم إنشاؤها عن طريق البر |
| 9 | Subtype | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «Message Subtype» (mail.message.subtype) |
| 10 | للموظفين فقط? | حقل | نعم / لا (مربع اختيار)، اختياري؛ إخفاء للمستخدمين العوام / مستخدمي البوابة، بشكل مستقل عن تهيئة النوع الفرعي. |
| 11 | Related Document Model | حقل | نص قصير، اختياري |
| 12 | Related Document ID | حقل | مرجع، اختياري |
| 13 | Message Record Name | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_record_name) ولا يُحفظ |
| 14 | Reply-To | حقل | نص قصير، اختياري؛ عنوان البريد للرد. ضبط عنوان الرد reply_to سيتجاوز الإنشاء التلقائي للمحادثة. |
| 15 | لا يوجد محادثة للإجابات? | حقل | نعم / لا (مربع اختيار)، اختياري؛ إذا كانت القيمة صحيحة، لا تذهب الإجابات إلى مناقشة المستند الأصلي. عوضاً عن ذلك، سوف يتحقق من reply_to في تعقب message-id ثم إعادة التوجيه بناءً على ذلك. يتسبب ذلك في التأثير على m |
| 16 | Message-Id | حقل | نص قصير، اختياري؛ معرف الرسالة الفريد |

![الرسائل: السجل — تبويب «المستلمين»](images/m106_2_2.jpg)

*الصورة: الرسائل — السجل — تبويب «المستلمين»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | فتح المستند | زر إحصائي | يفتح شاشة مرتبطة. |
| 2 | المتن | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | البوّابة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | المستلمين | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Date | حقل | تاريخ ووقت، اختياري |
| 6 | From | حقل | نص قصير، اختياري؛ عنوان البريد الإلكتروني للمرسل. يتم استخدام هذا الحقل عندما يتعذر وجود شريك مطابق ويستبدل حقل author_id في المحادثات. |
| 7 | Author | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «جهة الاتصال» (res.partner)؛ كاتب الرسالة. إذا لم يتم تعيينه، قد يحتوي الحقل email_from على عنوان بريد إلكتروني لا ينتمي لأي شريك في النظام. |
| 8 | Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: البريد الإلكتروني الوارد، تعليق، البريد الإلكتروني الصادر، إشعار من النظام، الإشعارات المستهدفة المؤتمتة، رسالة خارج المكتب، إشعار خاص بالمستخدم، التتبع، الرسائل النصية القصيرة؛ يُستخدم لوضع الرسائل المنشأة في فئات 'البريد الإلكتروني': يتم إنشاؤها عن طريق البر |
| 9 | Subtype | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «Message Subtype» (mail.message.subtype) |
| 10 | للموظفين فقط? | حقل | نعم / لا (مربع اختيار)، اختياري؛ إخفاء للمستخدمين العوام / مستخدمي البوابة، بشكل مستقل عن تهيئة النوع الفرعي. |
| 11 | Related Document Model | حقل | نص قصير، اختياري |
| 12 | Related Document ID | حقل | مرجع، اختياري |
| 13 | Message Record Name | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_record_name) ولا يُحفظ |
| 14 | Recipients (To) | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «جهة الاتصال» (res.partner) |
| 15 | Partners with Need Action | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «جهة الاتصال» (res.partner) |
| 16 | Bookmarked By | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «جهة الاتصال» (res.partner) |
| 17 | Notifications | حقل | جدول أسطر تابعة، اختياري؛ من «Message Notification» (mail.notification) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Subject | Subject | `subject` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Date | Date | `date` | تاريخ ووقت | اختياري | 2026-12-31 20:53:33 |  | من التقويم والساعة |   |  |
| From | From | `email_from` | نص قصير | اختياري |  |  | يُكتب باليد |   | عنوان البريد الإلكتروني للمرسل. يتم استخدام هذا الحقل عندما يتعذر وجود شريك مطابق ويستبدل حقل author_id في المحادثات. |
| Author | Author | `author_id` | اختيار سجل واحد من شاشة أخرى | اختياري | Administrator | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   | كاتب الرسالة. إذا لم يتم تعيينه، قد يحتوي الحقل email_from على عنوان بريد إلكتروني لا ينتمي لأي شريك في النظام. |
| Type | Type | `message_type` | قائمة اختيارات ثابتة | إلزامي | تعليق | الخيارات: البريد الإلكتروني الوارد، تعليق، البريد الإلكتروني الصادر، إشعار من النظام، الإشعارات المستهدفة المؤتمتة، رسالة خارج المكتب، إشعار خاص بالمستخدم، التت | يُختار من القائمة المنسدلة |   | يُستخدم لوضع الرسائل المنشأة في فئات 'البريد الإلكتروني': يتم إنشاؤها عن طريق البريد الوارد. على سبيل المثال: بوابة البريد 'تعليق': يتم إنشاؤه من خلال مدخلات المستخدمين. على سبيل المثال: من خلال تطبيق المناقشة أو الإنشاء 'email_outgoing': يتم إنشاؤها عن طريق ا |
| Subtype | Subtype | `subtype_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «Message Subtype» (mail.message.subtype) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Employee Only | Employee Only | `is_internal` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   | إخفاء للمستخدمين العوام / مستخدمي البوابة، بشكل مستقل عن تهيئة النوع الفرعي. |
| Related Document Model | Related Document Model | `model` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Related Document ID | Related Document ID | `res_id` | مرجع | اختياري |  |  |  |   |  |
| Message Record Name | Message Record Name | `record_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_record_name) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Parent Message | Parent Message | `parent_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الرسالة» (mail.message) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Contents | Contents | `body` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص | المتن  |  |
| Reply-To | Reply-To | `reply_to` | نص قصير | اختياري |  |  | يُكتب باليد | البوّابة  | عنوان البريد للرد. ضبط عنوان الرد reply_to سيتجاوز الإنشاء التلقائي للمحادثة. |
| No threading for answers | No threading for answers | `reply_to_force_new` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | البوّابة  | إذا كانت القيمة صحيحة، لا تذهب الإجابات إلى مناقشة المستند الأصلي. عوضاً عن ذلك، سوف يتحقق من reply_to في تعقب message-id ثم إعادة التوجيه بناءً على ذلك. يتسبب ذلك في التأثير على message-id المنشأ. |
| Message-Id | Message-Id | `message_id` | نص قصير | اختياري |  |  | يُكتب باليد | البوّابة  | معرف الرسالة الفريد |
| Outgoing mail server | Outgoing mail server | `mail_server_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «خادم البريد الإلكتروني» (ir.mail_server) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | البوّابة  |  |
| Recipients (To) | Recipients (To) | `partner_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «جهة الاتصال» (res.partner) | يُختار واحد أو أكثر من القائمة | المستلمين  |  |
| Emails To | Emails To | `incoming_email_to` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | المستلمين  |  |
| Emails Cc | Emails Cc | `incoming_email_cc` | نص قصير | اختياري |  |  | يُكتب باليد | المستلمين  |  |
| Partners with Need Action | Partners with Need Action | `notified_partner_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «جهة الاتصال» (res.partner) | يُختار واحد أو أكثر من القائمة | المستلمين  |  |
| Bookmarked By | Bookmarked By | `bookmarked_partner_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «جهة الاتصال» (res.partner) | يُختار واحد أو أكثر من القائمة | المستلمين  |  |
| Notifications | Notifications | `notification_ids` | جدول أسطر تابعة | اختياري |  | من «Message Notification» (mail.notification) | «إضافة سطر» داخل الجدول | المستلمين  |  |

<!--/detail-->
**أسطر «Notifications»** (Message Notification): res_partner_id (اختيار سجل واحد من شاشة أخرى)، is_read (نعم / لا (مربع اختيار))، notification_type (قائمة اختيارات ثابتة)، notification_status (قائمة اختيارات ثابتة)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| article | إجراء برمجي `action_open_document` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. | Opens the related record based on the model and ID (`mail/models/mail_message.py`) |

#### البحث والفلاتر

- **يُبحث في:** المحتوى، Subject، Type، Author، Recipients (To)، Related Document Model، Related Document ID، Parent Message
- **فلاتر جاهزة:** يحتوي على الإشارات، يتطلب اتخاذ إجراء، نوع الرسالة
- **تجميع حسب:** نوع الرسالة

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `mail_message_model_res_id_idx`: 
- قاعدة في قاعدة البيانات `mail_message_model_res_id_id_idx`: 

<a id="s107"></a>

### 10.40 الرسائل المجدولة — Scheduled Messages

- **المسار:** الإعدادات / تقني / المحادثات / الرسائل المجدولة
- **Path:** Settings / Technical / Discuss / Scheduled Messages
- **البيانات:** الرسالة المجدولة (`mail.message.schedule`، الجدول `mail_message_schedule`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «الرسالة المجدولة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / المحادثات / الرسائل

![الرسائل المجدولة: قائمة السجلات](images/m107_1.jpg)

*الصورة: الرسائل المجدولة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الرسالة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الرسالة» (mail.message) |
| 5 | تاريخ الإرسال المجدول | عمود | تاريخ ووقت؛ الوقت والتاريخ الذي يجب إرسال الإشعار فيه. |

![الرسائل المجدولة: سجل جديد (لم يُحفظ)](images/m107_2.jpg)

*الصورة: الرسائل المجدولة — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | فرض الإرسال | زر | زر «فرض الإرسال»: يرسل السجل (بريد أو رسالة). |
| 4 | الرسالة | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «الرسالة» (mail.message) |
| 5 | تاريخ الإرسال المجدول? | حقل | تاريخ ووقت، إلزامي؛ الوقت والتاريخ الذي يجب إرسال الإشعار فيه. |
| 6 | معايير الإشعارات | حقل | نص طويل، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Message | Message | `mail_message_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «الرسالة» (mail.message) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Scheduled Send Date | Scheduled Send Date | `scheduled_datetime` | تاريخ ووقت | إلزامي |  |  | من التقويم والساعة |   | الوقت والتاريخ الذي يجب إرسال الإشعار فيه. |
| Notification Parameter | Notification Parameter | `notification_parameters` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| فرض الإرسال | إجراء برمجي `force_send` | دائماً | لا | زر «فرض الإرسال»: يرسل السجل (بريد أو رسالة). | Launch notification process independently from the expected date. (`mail/models/mail_message_schedule.py`) |

#### البحث والفلاتر

- **يُبحث في:** Message

<a id="s111"></a>

### 10.41 القائمة السوداء للبريد الإلكتروني — Email Blacklist

- **المسار:** الإعدادات / تقني / المحادثات / القائمة السوداء للبريد الإلكتروني
- **Path:** Settings / Technical / Discuss / Email Blacklist
- **البيانات:** القائمة السوداء للبريد (`mail.blacklist`، الجدول `mail_blacklist`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** إضافة عنوان بريد إلكتروني إلى القائمة السوداء                          لن يستلم عنوان البريد الإلكتروني الذي قمت بإدراجه في القائمة السوداء رسائل البريد الإلكتروني بعد الآن.
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)

![القائمة السوداء للبريد الإلكتروني: قائمة السجلات](images/m111_1.jpg)

*الصورة: القائمة السوداء للبريد الإلكتروني — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | تاريخ القائمة السوداء | عمود | تاريخ ووقت |
| 5 | عنوان البريد الإلكتروني | عمود | نص قصير؛ يتأثر هذا الحقل بحالة الأحرف. |

![القائمة السوداء للبريد الإلكتروني: سجل جديد (لم يُحفظ)](images/m111_2.jpg)

*الصورة: القائمة السوداء للبريد الإلكتروني — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | عنوان البريد الإلكتروني? | حقل | نص قصير، إلزامي؛ يتأثر هذا الحقل بحالة الأحرف. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Email Address | Email Address | `email` | نص قصير | إلزامي |  |  | يُكتب باليد |   | يتأثر هذا الحقل بحالة الأحرف. |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إزالة من القائمة السوداء | إجراء برمجي `mail_action_blacklist_remove` | بحسب حالة السجل | لا | زر «إزالة من القائمة السوداء»: ينفذ الإجراء `mail_action_blacklist_remove` على «القائمة السوداء للبريد». |  (`mail/models/mail_blacklist.py`) |
| القائمة السوداء | إجراء برمجي `action_add` | بحسب حالة السجل | لا | زر «القائمة السوداء»: ينفذ الإجراء `action_add` على «القائمة السوداء للبريد». |  (`mail/models/mail_blacklist.py`) |

#### البحث والفلاتر

- **يُبحث في:** Email Address
- **فلاتر جاهزة:** مؤرشف

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `mail_blacklist_unique_email`: Email address already exists!

<a id="s110"></a>

### 10.42 المتابعين — Followers

- **المسار:** الإعدادات / تقني / المحادثات / المتابعين
- **Path:** Settings / Technical / Discuss / Followers
- **البيانات:** Document Follower (`mail.followers`، الجدول `mail_followers`)
- **عدد السجلات في نسخة الاختبار:** 17
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «Document Follower».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / المحادثات / الأنواع الفرعية؛ المشتريات / الطلبات / الموردون

![المتابعين: قائمة السجلات](images/m110_1.jpg)

*الصورة: المتابعين — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اسم نموذج المستند ذو الصلة | عمود | نص قصير |
| 5 | معرف المستند ذي الصلة | عمود | مرجع؛ معرف المورد المُتابع |
| 6 | الشريك ذو الصلة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «جهة الاتصال» (res.partner) |

![المتابعين: السجل](images/m110_2.jpg)

*الصورة: المتابعين — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Related Document Model Name | حقل | نص قصير، إلزامي |
| 2 | Related Partner | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «جهة الاتصال» (res.partner) |
| 3 | Related Document ID | حقل | مرجع، اختياري؛ معرف المورد المُتابع |
| 4 | Subtype | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «Message Subtype» (mail.message.subtype)؛ الأنواع الفرعية المتبعة للرسائل، تعني الأنواع الفرعية التي سيتم إظهارها على حائط المستخدم. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Related Document Model Name | Related Document Model Name | `res_model` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Related Partner | Related Partner | `partner_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Related Document ID | Related Document ID | `res_id` | مرجع | اختياري |  |  |  |   | معرف المورد المُتابع |
| Subtype | Subtype | `subtype_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «Message Subtype» (mail.message.subtype) | يُختار واحد أو أكثر من القائمة |   | الأنواع الفرعية المتبعة للرسائل، تعني الأنواع الفرعية التي سيتم إظهارها على حائط المستخدم. |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `mail_followers_mail_followers_res_partner_res_model_id_uniq`: Error, a partner cannot follow twice the same object.

<a id="s116"></a>

### 10.43 تعبيرات الرسائل — Message Reactions

- **المسار:** الإعدادات / تقني / المحادثات / تعبيرات الرسائل
- **Path:** Settings / Technical / Discuss / Message Reactions
- **البيانات:** تعبير الرسالة (`mail.message.reaction`، الجدول `mail_message_reaction`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «تعبير الرسالة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / المحادثات / الرسائل؛ الإعدادات / تقني / المحادثات / ضيوف؛ المشتريات / الطلبات / الموردون

![تعبيرات الرسائل: قائمة السجلات](images/m116_1.jpg)

*الصورة: تعبيرات الرسائل — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | المُعرف | عمود | رقم صحيح |
| 4 | الرسالة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «الرسالة» (mail.message) |
| 5 | المحتوى | عمود | نص قصير |
| 6 | الشريك المُعبر | عمود | اختيار سجل واحد من شاشة أخرى؛ من «جهة الاتصال» (res.partner) |
| 7 | الضيف المُعبر | عمود | اختيار سجل واحد من شاشة أخرى؛ من «ضيف» (mail.guest) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Message | Message | `message_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «الرسالة» (mail.message) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Content | Content | `content` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Reacting Partner | Reacting Partner | `partner_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Reacting Guest | Reacting Guest | `guest_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «ضيف» (mail.guest) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** ID

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `mail_message_reaction_partner_unique`: 
- قاعدة في قاعدة البيانات `mail_message_reaction_guest_unique`: 
- قاعدة في قاعدة البيانات `mail_message_reaction_partner_or_guest_exists`: A message reaction must be from a partner or from a guest.

<a id="s114"></a>

### 10.44 جلسات RTC — RTC sessions

- **المسار:** الإعدادات / تقني / المحادثات / جلسات RTC
- **Path:** Settings / Technical / Discuss / RTC sessions
- **البيانات:** جلسة بريد RTC (`discuss.channel.rtc.session`، الجدول `discuss_channel_rtc_session`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «جلسة بريد RTC».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / البريد الإلكتروني / القنوات/الأعضاء؛ الإعدادات / تقني / المحادثات / ضيوف؛ المحادثات / القنوات؛ المشتريات / الطلبات / الموردون

![جلسات RTC: قائمة السجلات](images/m114_1.jpg)

*الصورة: جلسات RTC — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | المُعرف | عمود | رقم صحيح |
| 5 | عضو القناة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «عضو القناة» (discuss.channel.member) |
| 6 | القناة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «قناة المناقشة» (discuss.channel)؛ منقول آلياً من channel_member_id.channel_id |
| 7 | آخر تحديث في | عمود | تاريخ ووقت |

![جلسات RTC: سجل جديد (لم يُحفظ)](images/m114_2.jpg)

*الصورة: جلسات RTC — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | Channel Member | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «عضو القناة» (discuss.channel.member) |
| 4 | مشاركة الشاشة | حقل | نعم / لا (مربع اختيار)، اختياري |
| 5 | إرسال فيديو المستخدم | حقل | نعم / لا (مربع اختيار)، اختياري |
| 6 | المايكروفون مكتوم | حقل | نعم / لا (مربع اختيار)، اختياري |
| 7 | يحتوي على صوت تعطيل الوارد | حقل | نعم / لا (مربع اختيار)، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Channel Member | Channel Member | `channel_member_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «عضو القناة» (discuss.channel.member) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Channel | Channel | `channel_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «قناة المناقشة» (discuss.channel)؛ منقول آلياً من channel_member_id.channel_id | لا يُدخل (للعرض فقط) | الهوية  |  |
| Partner | Partner | `partner_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner)؛ منقول آلياً من channel_member_id.partner_id | لا يُدخل (للعرض فقط) | الهوية  |  |
| Guest | Guest | `guest_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «ضيف» (mail.guest)؛ منقول آلياً من channel_member_id.guest_id | لا يُدخل (للعرض فقط) | الهوية  |  |
| Is sharing the screen | Is sharing the screen | `is_screen_sharing_on` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الحالة  |  |
| Is sending user video | Is sending user video | `is_camera_on` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الحالة  |  |
| Is microphone muted | Is microphone muted | `is_muted` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الحالة  |  |
| Has disabled incoming sound | Has disabled incoming sound | `is_deaf` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الحالة  |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Channel Member
- **فلاتر جاهزة:** القناة
- **تجميع حسب:** القناة

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `discuss_channel_rtc_session_channel_member_unique`: There can only be one rtc session per channel member

<a id="s115"></a>

### 10.45 خوادم ICE — ICE Servers

- **المسار:** الإعدادات / تقني / المحادثات / خوادم ICE
- **Path:** Settings / Technical / Discuss / ICE Servers
- **البيانات:** خادم ICE (`mail.ice.server`، الجدول `mail_ice_server`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form,kanban
- **الهدف (من نص المساعدة في الشاشة):** لم يتم العثور على خوادم ICE. فلنقم بإنشائها!               استخدم خوادمك الخاصة للمكالمات لإدارة ضغط العمل وضمان الموثوقية في حالة عدم توفر Twilio.
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)

> لا توجد سجلات في هذه القائمة في نسخة الاختبار (يعرض Odoo بيانات مثال غير قابلة للفتح)، فلم تُلتقط صورة لسجل. حقول السجل موثقة أدناه من تعريف الشاشة.

![خوادم ICE: قائمة السجلات](images/m115_1.jpg)

*الصورة: خوادم ICE — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | النوع | عمود | قائمة اختيارات ثابتة؛ الخيارات: إيقاف:، الدوران: |
| 5 | URI | عمود | نص قصير |
| 6 | اسم المستخدم | عمود | نص قصير |
| 7 | بيانات الاعتماد | عمود | نص قصير |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Type | Type | `server_type` | قائمة اختيارات ثابتة | إلزامي | إيقاف: | الخيارات: إيقاف:، الدوران: | يُختار من القائمة المنسدلة |   |  |
| URI | URI | `uri` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Username | Username | `username` | نص قصير | اختياري |  |  | يُكتب باليد | المصادقة  |  |
| Credential | Credential | `credential` | نص قصير | اختياري |  |  | يُكتب باليد | المصادقة  |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** URI، Username، Credential
- **فلاتر جاهزة:** STUN، TURN، نوع الخادم
- **تجميع حسب:** نوع الخادم

<a id="s113"></a>

### 10.46 ضيوف — Guests

- **المسار:** الإعدادات / تقني / المحادثات / ضيوف
- **Path:** Settings / Technical / Discuss / Guests
- **البيانات:** ضيف (`mail.guest`، الجدول `mail_guest`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «ضيف».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** المحادثات / القنوات

![ضيوف: قائمة السجلات](images/m113_1.jpg)

*الصورة: ضيوف — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | المُعرف | عمود | رقم صحيح |
| 5 | الاسم | عمود | نص قصير |
| 6 | الدولة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «res.country» (res.country) |
| 7 | اللغة | عمود | قائمة اختيارات ثابتة؛ الخيارات: Arabic / الْعَرَبيّة |
| 8 | المنطقة الزمنية | عمود | قائمة اختيارات ثابتة؛ الخيارات: Africa/Abidjan، Africa/Accra، Africa/Addis_Ababa، Africa/Algiers، Africa/Asmara، Africa/Bamako، Africa/Bangui، Africa/Banjul، Africa/Bissau، Africa/Blantyre، Africa/Brazzaville، Africa/Bujumbura … |

![ضيوف: سجل جديد (لم يُحفظ)](images/m113_2.jpg)

*الصورة: ضيوف — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | Image 128 | حقل | ملف أو صورة، اختياري؛ منقول آلياً من image_1920 |
| 4 | الاسم | حقل | نص قصير، إلزامي |
| 5 | الدولة | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «res.country» (res.country) |
| 6 | اللغة | حقل | قائمة اختيارات ثابتة، اختياري؛ الخيارات: Arabic / الْعَرَبيّة |
| 7 | المنطقة الزمنية | حقل | قائمة اختيارات ثابتة، اختياري؛ الخيارات: Africa/Abidjan، Africa/Accra، Africa/Addis_Ababa، Africa/Algiers، Africa/Asmara، Africa/Bamako، Africa/Bangui، Africa/Banjul، Africa/Bissau، Africa/Blantyre، Africa/Brazzaville، Africa/Bujumbura … |
| 8 | القنوات | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «قناة المناقشة» (discuss.channel) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Image 128 | Image 128 | `image_128` | ملف أو صورة | اختياري |  | منقول آلياً من image_1920 | لا يُدخل (للعرض فقط) |   |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Country | Country | `country_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «res.country» (res.country) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Language | Language | `lang` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: Arabic / الْعَرَبيّة | يُختار من القائمة المنسدلة |   |  |
| Timezone | Timezone | `timezone` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: Africa/Abidjan، Africa/Accra، Africa/Addis_Ababa، Africa/Algiers، Africa/Asmara، Africa/Bamako، Africa/Bangui، Africa/Banjul، Africa/Bissau، Africa/Bl | يُختار من القائمة المنسدلة |   |  |
| Channels | Channels | `channel_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «قناة المناقشة» (discuss.channel) | يُختار واحد أو أكثر من القائمة |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name

<a id="s117"></a>

### 10.47 معاينات الروابط — Link Previews

- **المسار:** الإعدادات / تقني / المحادثات / معاينات الروابط
- **Path:** Settings / Technical / Discuss / Link Previews
- **البيانات:** تخزين بيانات معاينة الرابط (`mail.link.preview`، الجدول `mail_link_preview`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «تخزين بيانات معاينة الرابط».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): صلاحيات الوصول (عتإح)

![معاينات الروابط: قائمة السجلات](images/m117_1.jpg)

*الصورة: معاينات الروابط — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | المُعرف | عمود | رقم صحيح |
| 5 | رابط URL | عمود | نص قصير |
| 6 | العنوان | عمود | نص قصير |
| 7 | النوع | عمود | نص قصير |
| 8 | نوع MIME الصورة | عمود | نص قصير |

![معاينات الروابط: سجل جديد (لم يُحفظ)](images/m117_2.jpg)

*الصورة: معاينات الروابط — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | رابط URL | حقل | نص قصير، إلزامي |
| 4 | النوع | حقل | نص قصير، اختياري |
| 5 | العنوان | حقل | نص قصير، اختياري |
| 6 | صورة | حقل | نص قصير، اختياري |
| 7 | نوع MIME | حقل | نص قصير، اختياري |
| 8 | نوع MIME الصورة | حقل | نص قصير، اختياري |
| 9 | تاريخ الإنشاء | حقل | تاريخ ووقت، اختياري |
| 10 | الوصف | حقل | نص طويل، اختياري |
| 11 | Message Link Preview | حقل | جدول أسطر تابعة، اختياري؛ من «mail.message.link.preview» (mail.message.link.preview) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| URL | URL | `source_url` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Type | Type | `og_type` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Title | Title | `og_title` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Image | Image | `og_image` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| MIME type | MIME type | `og_mimetype` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Image MIME type | Image MIME type | `image_mimetype` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Create Date | Create Date | `create_date` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |   |  |
| Description | Description | `og_description` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |
| Message Link Preview | Message Link Preview | `message_link_preview_ids` | جدول أسطر تابعة | اختياري |  | من «mail.message.link.preview» (mail.message.link.preview) | «إضافة سطر» داخل الجدول |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** URL

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `mail_link_preview_unique_source_url`: 

<a id="s60"></a>

### 10.48 معايير النظام — System Parameters

- **المسار:** الإعدادات / تقني / المعايير / معايير النظام
- **Path:** Settings / Technical / Parameters / System Parameters
- **البيانات:** معيار النظام (`ir.config_parameter`، الجدول `ir_config_parameter`)
- **عدد السجلات في نسخة الاختبار:** 30
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «معيار النظام».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)

![معايير النظام: قائمة السجلات](images/m60_1.jpg)

*الصورة: معايير النظام — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | المفتاح | عمود | نص قصير |
| 5 | القيمة | عمود | نص طويل؛ قيمة متغير بايثون بصيغة نصية. الأنواع المدعومة: str، bool، int، float. تركه فارغًا يعني أنه غير معرّف. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Key | Key | `key` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Value | Value | `value` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   | قيمة متغير بايثون بصيغة نصية. الأنواع المدعومة: str، bool، int، float. تركه فارغًا يعني أنه غير معرّف. |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** المفتاح، Value

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `ir_config_parameter_key_uniq`: Key must be unique.

<a id="s77"></a>

### 10.49 إجازة المَورِد — Resource Time Off

- **المسار:** الإعدادات / تقني / المورد / إجازة المَورِد
- **Path:** Settings / Technical / Resource / Resource Time Off
- **البيانات:** تفاصيل إجازة المَورد (`resource.calendar.leaves`، الجدول `resource_calendar_leaves`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form,calendar
- **الهدف:** عرض وإدارة سجلات «تفاصيل إجازة المَورد».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإنتاج / المستخدم (ع)؛ الإنتاج / المستخدم (تإح)؛ الإجازات / المسؤول: إدارة كافة الطلبات (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ الدور / مستخدم بصلاحيات محدودة (تإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ صلاحيات الوصول (تإح)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإجازات / وقتي / أيام الإجازة؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / تقني / المورد / الموارد؛ الإعدادات / تقني / المورد / جداول الدوام

![إجازة المَورِد: قائمة السجلات](images/m77_1.jpg)

*الصورة: إجازة المَورِد — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | السبب | عمود | نص قصير |
| 5 | المورد | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المورد» (resource.resource)؛ إذا كان فارغاً، هذا يعني أنه هناك أيام إجازة عامة للشركة. إذا كان هناك مَورِد معين، تكون الإجازة للمَورِد فقط |
| 6 | ساعات العمل | عمود | اختيار سجل واحد من شاشة أخرى؛ من «فترة عمل المَورِد» (resource.calendar)؛ يُحسب آلياً (_compute_calendar_id) ويُحفظ |
| 7 | تاريخ البدء | عمود | تاريخ ووقت |
| 8 | تاريخ الانتهاء | عمود | تاريخ ووقت؛ يُحسب آلياً (_compute_date_to) ويُحفظ |
| 9 | نوع الوقت | عمود | اختيار سجل واحد من شاشة أخرى؛ من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_work_entry_type_id) ويُحفظ |

![إجازة المَورِد: سجل جديد (لم يُحفظ)](images/m77_2.jpg)

*الصورة: إجازة المَورِد — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | السبب | حقل | نص قصير، اختياري |
| 4 | طلبات الإجازة | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «الإجازات» (hr.leave) |
| 5 | ساعات العمل | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «فترة عمل المَورِد» (resource.calendar)؛ يُحسب آلياً (_compute_calendar_id) ويُحفظ |
| 6 | المورد? | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «المورد» (resource.resource)؛ إذا كان فارغاً، هذا يعني أنه هناك أيام إجازة عامة للشركة. إذا كان هناك مَورِد معين، تكون الإجازة للمَورِد فقط |
| 7 | نوع الوقت | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «نوع الوقت» (hr.work.entry.type)؛ يُحسب آلياً (_compute_work_entry_type_id) ويُحفظ |
| 8 | تاريخ البدء | حقل | تاريخ ووقت، إلزامي |
| 9 | تاريخ الانتهاء | حقل | تاريخ ووقت، إلزامي؛ يُحسب آلياً (_compute_date_to) ويُحفظ |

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

<a id="s78"></a>

### 10.50 الموارد — Resources

- **المسار:** الإعدادات / تقني / المورد / الموارد
- **Path:** Settings / Technical / Resource / Resources
- **البيانات:** المورد (`resource.resource`، الجدول `resource_resource`)
- **عدد السجلات في نسخة الاختبار:** 4
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** تسمح لك الموارد بإنشاء وإدارة الموارد التي ينبغي أن تشارك في مرحلة مشروع معين. كما يمكنك أيضًا تعيين مستوى الكفاءة وعبء العمل حسب ساعات عملهم الأسبوعية.
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإنتاج / المستخدم (ع)؛ الإنتاج / المدير (عتإح)؛ الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('company_id', 'in', company_ids + [False])]` فقط
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / المورد / جداول الدوام؛ الموظفون / شؤون الموظفين

![الموارد: قائمة السجلات](images/m78_1.jpg)

*الصورة: الموارد — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Avatar 128 | عمود | ملف أو صورة؛ يُحسب آلياً (_compute_avatar_128) ولا يُحفظ |
| 5 | الاسم | عمود | نص قصير |
| 6 | المستخدم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users)؛ اسم المستخدم المرتبط بالمورد لإدارة وصوله. |
| 7 | وقت العمل | عمود | اختيار سجل واحد من شاشة أخرى؛ من «فترة عمل المَورِد» (resource.calendar)؛ يُحسب آلياً (_compute_calendar_id) ويُحفظ؛ حدّد جدول ساعات العمل للمورد، أو عيّن جدولًا مرنًا في حال كانت ساعات العمل مرنة بالكامل. |
| 8 | النوع | عمود | قائمة اختيارات ثابتة؛ الخيارات: إنسان، المادة |
| 9 | عامل الكفاءة | عمود | رقم عشري؛ يستخدم هذا الحقل لاحتساب المدة المتوقع أن يستغرقها إتمام أمر العمل في مركز العمل هذا. مثلًا، إذا كان أمر العمل يستغرق ساعة واحدة وكان عامل الكفاءة 100%، ستكون المدة المتوقعة ساعة و |

![الموارد: السجل](images/m78_2.jpg)

*الصورة: الموارد — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Name | حقل | نص قصير، إلزامي |
| 2 | User | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «المستخدم» (res.users)؛ اسم المستخدم المرتبط بالمورد لإدارة وصوله. |
| 3 | Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: إنسان، المادة |
| 4 | Working Time | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «فترة عمل المَورِد» (resource.calendar)؛ يُحسب آلياً (_compute_calendar_id) ويُحفظ؛ حدّد جدول ساعات العمل للمورد، أو عيّن جدولًا مرنًا في حال كانت ساعات العمل مرنة بالكامل. |
| 5 | Timezone | حقل | قائمة اختيارات ثابتة، إلزامي؛ يُحسب آلياً (_compute_tz) ويُحفظ؛ الخيارات: Africa/Abidjan، Africa/Accra، Africa/Addis_Ababa، Africa/Algiers، Africa/Asmara، Africa/Bamako، Africa/Bangui، Africa/Banjul، Africa/Bissau، Africa/Blantyre، Africa/Brazzaville، Africa/Bujumbura … |
| 6 | Efficiency Factor | حقل | رقم عشري، إلزامي؛ يستخدم هذا الحقل لاحتساب المدة المتوقع أن يستغرقها إتمام أمر العمل في مركز العمل هذا. مثلًا، إذا كان أمر العمل يستغرق ساعة واحدة وكان عامل الكفاءة 100%، ستكون المدة المتوقعة ساعة و |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |  يظهر بشرط | إذا تم تحويل قيمة الحقل النشط إلى خطأ، يمكنك إخفاء سجل مورد دون إزالته. |
| Company | Company | `company_id` | اختيار سجل واحد من شاشة أخرى | اختياري | مطعم الريف اليمني | من «الشركة» (res.company) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| User | User | `user_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط | اسم المستخدم المرتبط بالمورد لإدارة وصوله. |
| Type | Type | `resource_type` | قائمة اختيارات ثابتة | إلزامي | إنسان | الخيارات: إنسان، المادة | يُختار من القائمة المنسدلة |   |  |
| Working Time | Working Time | `calendar_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | 40 hours/week | من «فترة عمل المَورِد» (resource.calendar)؛ يُحسب آلياً (_compute_calendar_id) ويُحفظ | لا يُدخل (للعرض فقط) |   | حدّد جدول ساعات العمل للمورد، أو عيّن جدولًا مرنًا في حال كانت ساعات العمل مرنة بالكامل. |
| Timezone | Timezone | `tz` | قائمة اختيارات ثابتة | إلزامي | UTC | يُحسب آلياً (_compute_tz) ويُحفظ؛ الخيارات: Africa/Abidjan، Africa/Accra، Africa/Addis_Ababa، Africa/Algiers، Africa/Asmara، Africa/Bamako، Africa/Bangui، Afric | لا يُدخل (للعرض فقط)، وللقراءة فقط في بعض الحالات |   |  |
| Efficiency Factor | Efficiency Factor | `time_efficiency` | رقم عشري | إلزامي | 100.0 |  | يُكتب رقماً |   | يستخدم هذا الحقل لاحتساب المدة المتوقع أن يستغرقها إتمام أمر العمل في مركز العمل هذا. مثلًا، إذا كان أمر العمل يستغرق ساعة واحدة وكان عامل الكفاءة 100%، ستكون المدة المتوقعة ساعة واحدة. وإذا كان عامل الكفاءة 200%، ستكون المدة المتوقعة 30 دقيقة. |
| Employee | Employee | `employee_id` | جدول أسطر تابعة | اختياري |  | من «الموظف» (hr.employee) | «إضافة سطر» داخل الجدول، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name، Type، User، Working Time
- **فلاتر جاهزة:** إنسان، المادة، مؤرشف، المستخدم، النوع، وقت العمل
- **تجميع حسب:** المستخدم، النوع، وقت العمل

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `resource_resource_check_time_efficiency`: Time efficiency must be strictly positive

<a id="s76"></a>

### 10.51 جداول الدوام — Working Schedules

- **المسار:** الإعدادات / تقني / المورد / جداول الدوام
- **Path:** Settings / Technical / Resource / Working Schedules
- **البيانات:** فترة عمل المَورِد (`resource.calendar`، الجدول `resource_calendar`)
- **عدد السجلات في نسخة الاختبار:** 3
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** حدد ساعات العمل والجدول الزمني الذي يمكن جدولته لأعضاء المشروع
- **تعرض فقط:** السجلات التي تحقق الشرط `['\|', ('company_id', '=', False), ('company_id', 'in', allowed_company_ids)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الإنتاج / المستخدم (ع)؛ الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ الموظفون / المسؤول: إدارة كافة الموظفين (عتإح)؛ الموظفون / المسؤول: إدارة كافة الموظفين (ع)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإجازات / التهيئة / خطط الاستحقاق؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / تقني / المورد / جداول الدوام

![جداول الدوام: قائمة السجلات](images/m76_1.jpg)

*الصورة: جداول الدوام — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | وقت العمل | عمود | نص قصير |
| 5 | معاينة | عمود | جدول أسطر تابعة؛ من «resource.calendar.attendance» (resource.calendar.attendance)؛ يُحسب آلياً (_compute_attendance_ids) ويُحفظ |
| 6 | معدل وقت العمل | عمود | رقم عشري؛ يُحسب آلياً (_compute_work_time_rate) ويُحفظ؛ Work time rate versus the full time working schedule: above 100 % when working more than the full time. |

![جداول الدوام: السجل](images/m76_2.jpg)

*الصورة: جداول الدوام — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | 0 الإجازات الرسمية | زر إحصائي | يفتح شاشة مرتبطة. |
| 2 | 4 الموظفون | زر إحصائي | يعرض السجلات المرتبطة. |
| 3 | 0 المواد والمعدات | زر إحصائي | يفتح شاشة «Material Resources». |
| 4 | Name | حقل | نص قصير، إلزامي |
| 5 | Company | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «الشركة» (res.company) |
| 6 | Fixed | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: Fixed، Variable، Undefined؛      - Fixed: a weekly attendance pattern that repeats identically every week.     - Variable: attendances set on specific dates rather than a repeating weekly pattern, such as a o |
| 7 | Hours per Week | حقل | رقم عشري، اختياري؛ يُحسب آلياً (_compute_hours_per_week) ويُحفظ |
| 8 | Average Hour per Day | حقل | رقم عشري، اختياري؛ يُحسب آلياً (_compute_hours_per_day) ويُحفظ؛ متوسط عدد الساعات التي ينبغي أن يعملها هذا المَورِد في اليوم بهذا التقويم. |
| 9 | Days per Week | حقل | رقم عشري، اختياري؛ يُحسب آلياً (_compute_days_per_week) ويُحفظ |
| 10 | Working Time | حقل | جدول أسطر تابعة، اختياري؛ من «resource.calendar.attendance» (resource.calendar.attendance)؛ يُحسب آلياً (_compute_attendance_ids) ويُحفظ |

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

<a id="s140"></a>

### 10.52 الرسائل النصية القصيرة — SMS

- **المسار:** الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / الرسائل النصية القصيرة
- **Path:** Settings / Technical / Phone / SMS / SMS
- **البيانات:** الرسائل النصية القصيرة الصادرة (`sms.sms`، الجدول `sms_sms`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «الرسائل النصية القصيرة الصادرة».
- **تعرض فقط:** السجلات التي تحقق الشرط `[('to_delete', '!=', True)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / المحادثات / الرسائل؛ المشتريات / الطلبات / الموردون

![الرسائل النصية القصيرة: قائمة السجلات](images/m140_1.jpg)

*الصورة: الرسائل النصية القصيرة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | عدد | عمود | نص قصير |
| 5 | العميل | عمود | اختيار سجل واحد من شاشة أخرى؛ من «جهة الاتصال» (res.partner) |
| 6 | نوع الفشل | عمود | قائمة اختيارات ثابتة؛ الخيارات: خطأ غير معروف، الرقم مفقود، صيغة الرقم خطأ، الدولة غير مدعومة، مطلوب التسجيل الخاص بكل بلد، الرصيد غير كافٍ، Database non active، خطأ في الخادم، حساب غير مسجل، مدرج في القائمة السوداء، نسخ، انسحب |
| 7 | حالة الرسائل النصية القصيرة | عمود | قائمة اختيارات ثابتة؛ الخيارات: في قائمة الانتظار، معالجة، تم الإرسال، تم التوصيل، خطأ، تم الإلغاء |

![الرسائل النصية القصيرة: سجل جديد (لم يُحفظ)](images/m140_2.jpg)

*الصورة: الرسائل النصية القصيرة — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | إرسال الآن | زر | زر «إرسال الآن»: يرسل السجل (بريد أو رسالة). |
| 4 | إلغاء | زر | زر «إلغاء»: يلغي السجل. |
| 5 | تم الإلغاء خطأ تم التوصيل في قائمة الانتظار | مراحل السجل | مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً. |
| 6 | جهة الاتصال | حقل | اختيار سجل واحد من شاشة أخرى، اختياري؛ من «جهة الاتصال» (res.partner) |
| 7 | عدد | حقل | نص قصير، اختياري |
| 8 | الرسالة | حقل | نص طويل، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Marked for deletion | Marked for deletion | `to_delete` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط | سيتم حذفه تلقائياً، بينما لن يتم حذف الإشعارات تحت أي ظرف من الظروف. |
| SMS Status | SMS Status | `state` | قائمة اختيارات ثابتة | إلزامي | في قائمة الانتظار | الخيارات: في قائمة الانتظار، معالجة، تم الإرسال، تم التوصيل، خطأ، تم الإلغاء | يُختار من القائمة المنسدلة |   |  |
| جهة الاتصال | Customer | `partner_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «جهة الاتصال» (res.partner) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Mail Message | Mail Message | `mail_message_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «الرسالة» (mail.message) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Number | Number | `number` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Failure Type | Failure Type | `failure_type` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: خطأ غير معروف، الرقم مفقود، صيغة الرقم خطأ، الدولة غير مدعومة، مطلوب التسجيل الخاص بكل بلد، الرصيد غير كافٍ، Database non active، خطأ في الخادم، حساب  | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| الرسالة | Body | `body` | نص طويل | إلزامي |  |  | يُكتب باليد (عدة أسطر)، وللقراءة فقط في بعض الحالات |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إرسال الآن | إجراء برمجي `send` | بحسب حالة السجل | لا | زر «إرسال الآن»: يرسل السجل (بريد أو رسالة). | Main API method to send SMS.  This contacts an external server. If the transaction fails, it may be retried which can result in sending multiple SMS messages!    :param unlink_sent: unlink sent SMS after IAP feedback;   :param raise_exception: raise if there is an issue contacting IAP; (`sms/models/sms_sms.py`) |
| إعادة المحاولة | إجراء برمجي `action_set_outgoing` | بحسب حالة السجل | لا | زر «إعادة المحاولة»: ينفذ الإجراء `action_set_outgoing` على «الرسائل النصية القصيرة الصادرة». |  (`sms/models/sms_sms.py`) |
| إلغاء | إجراء برمجي `action_set_canceled` | بحسب حالة السجل | لا | زر «إلغاء»: يلغي السجل. |  (`sms/models/sms_sms.py`) |

#### حالات السجل

في قائمة الانتظار ← معالجة ← تم الإرسال ← تم التوصيل ← خطأ ← تم الإلغاء

تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.

#### البحث والفلاتر

- **يُبحث في:** Number، Customer

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `sms_sms_uuid_unique`: UUID must be unique

<a id="s137"></a>

### 10.53 القائمة السوداء لأرقام الهواتف — Phone Blacklist

- **المسار:** الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / القائمة السوداء لأرقام الهواتف
- **Path:** Settings / Technical / Phone / SMS / Phone Blacklist
- **البيانات:** القائمة السوداء لأرقام الهواتف (`phone.blacklist`، الجدول `phone_blacklist`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** إضافة رقم هاتف إلى القائمة السوداء                                لن تستلم أرقام الهواتف المدرجة في القائمة السوداء رسائل نصية قصيرة بعد الآن.
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)

> لا توجد سجلات في هذه القائمة في نسخة الاختبار (يعرض Odoo بيانات مثال غير قابلة للفتح)، فلم تُلتقط صورة لسجل. حقول السجل موثقة أدناه من تعريف الشاشة.

![القائمة السوداء لأرقام الهواتف: قائمة السجلات](images/m137_1.jpg)

*الصورة: القائمة السوداء لأرقام الهواتف — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | تاريخ القائمة السوداء | عمود | تاريخ ووقت |
| 5 | رقم الهاتف | عمود | نص قصير؛ يجب أن يكون الرقم بصيغة E164 |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Phone Number | Phone Number | `number` | نص قصير | إلزامي |  |  | يُكتب باليد |   | يجب أن يكون الرقم بصيغة E164 |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إزالة من القائمة السوداء | إجراء برمجي `phone_action_blacklist_remove` | بحسب حالة السجل | لا | زر «إزالة من القائمة السوداء»: ينفذ الإجراء `phone_action_blacklist_remove` على «القائمة السوداء لأرقام الهواتف». |  (`phone_validation/models/phone_blacklist.py`) |
| القائمة السوداء | إجراء برمجي `action_add` | بحسب حالة السجل | لا | زر «القائمة السوداء»: ينفذ الإجراء `action_add` على «القائمة السوداء لأرقام الهواتف». |  (`phone_validation/models/phone_blacklist.py`) |

#### البحث والفلاتر

- **يُبحث في:** Phone Number
- **فلاتر جاهزة:** مؤرشف

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `phone_blacklist_unique_number`: Number already exists

<a id="s141"></a>

### 10.54 قوالب الرسائل النصية القصيرة — SMS Templates

- **المسار:** الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / قوالب الرسائل النصية القصيرة
- **Path:** Settings / Technical / Phone / SMS / SMS Templates
- **البيانات:** قوالب الرسائل النصية القصيرة (`sms.template`، الجدول `sms_template`)
- **عدد السجلات في نسخة الاختبار:** 2
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «قوالب الرسائل النصية القصيرة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المخزون / المدير (ع)؛ المخزون / المدير (تإح)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / الإجراءات / إجراءات النافذة؛ الإعدادات / تقني / هيكل قاعدة البيانات / النماذج

![قوالب الرسائل النصية القصيرة: قائمة السجلات](images/m141_1.jpg)

*الصورة: قوالب الرسائل النصية القصيرة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | ينطبق على | عمود | اختيار سجل واحد من شاشة أخرى؛ من «النموذج» (ir.model)؛ نوع المستندات التي يمكن استخدام هذا القالب معها |

![قوالب الرسائل النصية القصيرة: السجل](images/m141_2.jpg)

*الصورة: قوالب الرسائل النصية القصيرة — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | إعادة ضبط القالب | زر | يفتح شاشة «إعادة ضبط قالب الرسائل النصية القصيرة». |
| 2 | معاينة | زر إحصائي | يفتح شاشة «معاينة القالب». |
| 3 | المحتوى | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | Name | حقل | نص قصير، اختياري |
| 5 | Applies to | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model)؛ نوع المستندات التي يمكن استخدام هذا القالب معها |
| 6 | Body | حقل | نص قصير، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Template Filename | Template Filename | `template_fs` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط | الملف الذي يأتي منه القالب. يُستخدَم لإعادة تعيين القالب الذي به خلل. |
| Sidebar action | Sidebar action | `sidebar_action_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «نافذة الإجراء» (ir.actions.act_window) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط | إجراء الشريط الجانبي الذي يجعل القالب متاحاً في السجلات المتعلقة بنموذج المستند |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Applies to | Applies to | `model_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   | نوع المستندات التي يمكن استخدام هذا القالب معها |
| Related Document Model | Related Document Model | `model` | نص قصير | اختياري |  | منقول آلياً من model_id.model | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Language | Language | `lang` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط | Optional translation language (ISO code) to select when sending out an email. If not set, the main partner's language will be used. This should usually be a placeholder expression that provides the appropriate language, e.g. {{ object.partner_id.lang }}. |
| Body | Body | `body` | نص قصير | إلزامي |  |  | يُكتب باليد | المحتوى  |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إعادة ضبط القالب | يفتح شاشة `226` | بحسب حالة السجل | لا | يفتح شاشة «إعادة ضبط قالب الرسائل النصية القصيرة». |  |
| add | إجراء برمجي `action_create_sidebar_action` | بحسب حالة السجل | لا | ينشئ سجلاً. |  (`sms/models/sms_template.py`) |
| remove | إجراء برمجي `action_unlink_sidebar_action` | بحسب حالة السجل | لا | ينفذ `action_unlink_sidebar_action`. |  (`sms/models/sms_template.py`) |
| zoom_in | يفتح شاشة `225` | دائماً | لا | يفتح شاشة «معاينة القالب». |  |

#### البحث والفلاتر

- **يُبحث في:** Name، Applies to، Related Document Model

<a id="s71"></a>

### 10.55 حسابات عمليات الشراء داخل التطبيق — In-App Purchase Accounts

- **المسار:** الإعدادات / تقني / الوكيل المدرك للهوية (IAP) / حسابات عمليات الشراء داخل التطبيق
- **Path:** Settings / Technical / IAP / In-App Purchase Accounts
- **البيانات:** حساب IAP (`iap.account`، الجدول `iap_account`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «حساب IAP».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (عإ)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون

![حسابات عمليات الشراء داخل التطبيق: قائمة السجلات](images/m71_1.jpg)

*الصورة: حسابات عمليات الشراء داخل التطبيق — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | الخدمة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «iap.service» (iap.service) |
| 6 | الوصف | عمود | نص قصير؛ منقول آلياً من service_id.description |
| 7 | الشركة | عمود | اختيار عدة سجلات (وسوم)؛ من «الشركة» (res.company) |
| 8 | الرصيد | عمود | نص قصير؛ يُحسب آلياً (_compute_balance) ولا يُحفظ |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Balance | Balance | `balance` | نص قصير | اختياري |  | يُحسب آلياً (_compute_balance) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Price Description | Price Description | `service_price_description` | نص قصير | اختياري |  | منقول آلياً من service_id.price_description | لا يُدخل (للعرض فقط) |   |  |
| Service | Service | `service_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «iap.service» (iap.service) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات | معلومات الحساب  |  |
| Description | Description | `description` | نص قصير | اختياري |  | منقول آلياً من service_id.description | لا يُدخل (للعرض فقط) | معلومات الحساب  |  |
| Company | Company | `company_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «الشركة» (res.company) | يُختار واحد أو أكثر من القائمة | معلومات الحساب  |  |
| Account Token | Account Token | `account_token` | نص قصير | اختياري | c6de937bddf74ec99cd5980d816c11ee |  | يُكتب باليد | معلومات الحساب يظهر بشرط | رمز الحساب هو مفتاح المصادقة الخاص بك لهذه الخدمة. لا تشاركه. |
| Sender Name | Sender Name | `sender_name` | نص قصير | اختياري |  |  | يُكتب باليد | تنبيه عبر البريد الإلكتروني يظهر بشرط | هذا هو الاسم الذي سيتم عرضه كمرسل الرسالة النصية القصيرة. |
| Email Alert Threshold | Email Alert Threshold | `warning_threshold` | رقم عشري | اختياري | 1.0 |  | يُكتب رقماً | تنبيه عبر البريد الإلكتروني  | بمجرد أن يتبقى لديك هذا القدر من الرصيد أو أقل، سيقوم النظام بإخطار المستلمين التاليين تلقائياً عبر البريد الإلكتروني. عيّن القيمة كـ 0 لتعطيل تحذيرات البريد الإلكتروني. |
| Email Alert Recipients | Email Alert Recipients | `warning_user_ids` | اختيار عدة سجلات (وسوم) | إلزامي بشرط |  | من «المستخدم» (res.users) | يُختار واحد أو أكثر من القائمة، وللقراءة فقط في بعض الحالات | تنبيه عبر البريد الإلكتروني  |  |
| State | State | `state` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: محظور، مُسجل، غير مسجل | يُختار من القائمة المنسدلة |  يظهر بشرط |  |
| Technical Name | Technical Name | `service_name` | نص قصير | اختياري |  | منقول آلياً من service_id.technical_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Is Balance Below Warning Threshold | Is Balance Below Warning Threshold | `is_balance_below_warning_threshold` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_balance_below_warning_threshold) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Service Locked | Service Locked | `service_locked` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| شراء رصيد | إجراء برمجي `action_buy_credits` | بحسب حالة السجل | لا | زر «شراء رصيد»: ينفذ الإجراء `action_buy_credits` على «حساب IAP». |  (`iap/models/iap_account.py`) |
| action_open_registration_wizard | إجراء برمجي `action_open_registration_wizard` | دائماً | لا | يفتح شاشة مرتبطة. |  (`sms/models/iap_account.py`) |
| action_open_sender_name_wizard | إجراء برمجي `action_open_sender_name_wizard` | بحسب حالة السجل | لا | يرسل السجل (بريد أو رسالة). |  (`sms/models/iap_account.py`) |

#### حالات السجل

محظور ← مُسجل ← غير مسجل

#### البحث والفلاتر

- **يُبحث في:** Name

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `validate_warning_alerts` في `iap/models/iap_account.py`

<a id="s54"></a>

### 10.56 الإجراءات المجدولة — Scheduled Actions

- **المسار:** الإعدادات / تقني / تشغيل تلقائي / الإجراءات المجدولة
- **Path:** Settings / Technical / Automation / Scheduled Actions
- **البيانات:** إجراء مجدول (`ir.cron`، الجدول `ir_cron`)
- **عدد السجلات في نسخة الاختبار:** 41
- **طرق العرض:** list,form,calendar
- **الهدف:** عرض وإدارة سجلات «إجراء مجدول».
- **تعرض فقط:** السجلات التي تحقق الشرط `[('id', '!=', 6)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الأنشطة؛ الإعدادات / المستخدمون والشركات / المجموعات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / الإجراءات / إجراءات الخادم؛ الإعدادات / تقني / البريد الإلكتروني / قوالب البريد الإلكتروني؛ الإعدادات / تقني / المحادثات / الأنواع الفرعية؛ الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / قوالب الرسائل النصية القصيرة؛ الإعدادات / تقني / تشغيل تلقائي / الإجراءات المجدولة؛ الإعدادات / تقني / هيكل قاعدة البيانات / اختيار الحقول؛ الإعدادات / تقني / هيكل قاعدة البيانات / الحقول

![الإجراءات المجدولة: قائمة السجلات](images/m54_1.jpg)

*الصورة: الإجراءات المجدولة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الأولوية | عمود | رقم صحيح؛ أولوية المهمة كرقم: 0 تعني أعلى أولوية، و10 تعني أقل أولوية. |
| 5 | اسم الإجراء | عمود | نص قصير؛ منقول آلياً من ir_actions_server_id.name |
| 6 | النموذج | عمود | اختيار سجل واحد من شاشة أخرى؛ من «النموذج» (ir.model)؛ منقول آلياً من ir_actions_server_id.model_id؛ النموذج الذي تجرى فيه إجراءات الخادم. |
| 7 | تاريخ التنفيذ القادم | عمود | تاريخ ووقت؛ تاريخ الحدث المقرر لاحقا لهذه الوظيفة. |
| 8 | رقم الفترة | عمود | رقم صحيح؛ تكرار كل س. |
| 9 | وحدة الفترة | عمود | قائمة اختيارات ثابتة؛ الخيارات: الدقائق، ساعات، الأيام، أسابيع، شهور |
| 10 | نشط | عمود | نعم / لا (مربع اختيار) |

![الإجراءات المجدولة: السجل](images/m54_2.jpg)

*الصورة: الإجراءات المجدولة — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | التشغيل يدويًا | زر | زر «التشغيل يدويًا»: ينفذ الإجراء `method_direct_trigger` على «إجراء مجدول». |
| 2 | رمز | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | المساعدة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الشرح التوضيحي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Action Name | حقل | نص قصير، إلزامي؛ منقول آلياً من ir_actions_server_id.name |
| 6 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model)؛ منقول آلياً من ir_actions_server_id.model_id؛ النموذج الذي تجرى فيه إجراءات الخادم. |
| 7 | Scheduler User | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «المستخدم» (res.users) |
| 8 | Interval Number | حقل | رقم صحيح، إلزامي؛ تكرار كل س. |
| 9 | Interval Unit | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: الدقائق، ساعات، الأيام، أسابيع، شهور |
| 10 | نشط | حقل | نعم / لا (مربع اختيار)، اختياري |
| 11 | Next Execution Date | حقل | تاريخ ووقت، إلزامي؛ تاريخ الحدث المقرر لاحقا لهذه الوظيفة. |
| 12 | Priority | حقل | رقم صحيح، اختياري؛ أولوية المهمة كرقم: 0 تعني أعلى أولوية، و10 تعني أقل أولوية. |
| 13 | Python Code | حقل | نص طويل، اختياري؛ منقول آلياً من ir_actions_server_id.code؛ اكتب كود بايثون سيتمكن الإجراء من تنفيذه. بعض المتغيرات متاحة للاستخدام؛ وستجد المساعدة فيما يتعلق بكيفية الكتابة بلغة بايثون في علامة تبويب المساعدة. |

![الإجراءات المجدولة: السجل — تبويب «المساعدة»](images/m54_2_1.jpg)

*الصورة: الإجراءات المجدولة — السجل — تبويب «المساعدة»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | التشغيل يدويًا | زر | زر «التشغيل يدويًا»: ينفذ الإجراء `method_direct_trigger` على «إجراء مجدول». |
| 2 | رمز | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | المساعدة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الشرح التوضيحي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Action Name | حقل | نص قصير، إلزامي؛ منقول آلياً من ir_actions_server_id.name |
| 6 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model)؛ منقول آلياً من ir_actions_server_id.model_id؛ النموذج الذي تجرى فيه إجراءات الخادم. |
| 7 | Scheduler User | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «المستخدم» (res.users) |
| 8 | Interval Number | حقل | رقم صحيح، إلزامي؛ تكرار كل س. |
| 9 | Interval Unit | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: الدقائق، ساعات، الأيام، أسابيع، شهور |
| 10 | نشط | حقل | نعم / لا (مربع اختيار)، اختياري |
| 11 | Next Execution Date | حقل | تاريخ ووقت، إلزامي؛ تاريخ الحدث المقرر لاحقا لهذه الوظيفة. |
| 12 | Priority | حقل | رقم صحيح، اختياري؛ أولوية المهمة كرقم: 0 تعني أعلى أولوية، و10 تعني أقل أولوية. |

![الإجراءات المجدولة: السجل — تبويب «الشرح التوضيحي»](images/m54_2_2.jpg)

*الصورة: الإجراءات المجدولة — السجل — تبويب «الشرح التوضيحي»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | التشغيل يدويًا | زر | زر «التشغيل يدويًا»: ينفذ الإجراء `method_direct_trigger` على «إجراء مجدول». |
| 2 | رمز | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | المساعدة | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الشرح التوضيحي | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | Action Name | حقل | نص قصير، إلزامي؛ منقول آلياً من ir_actions_server_id.name |
| 6 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model)؛ منقول آلياً من ir_actions_server_id.model_id؛ النموذج الذي تجرى فيه إجراءات الخادم. |
| 7 | Scheduler User | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «المستخدم» (res.users) |
| 8 | Interval Number | حقل | رقم صحيح، إلزامي؛ تكرار كل س. |
| 9 | Interval Unit | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: الدقائق، ساعات، الأيام، أسابيع، شهور |
| 10 | نشط | حقل | نعم / لا (مربع اختيار)، اختياري |
| 11 | Next Execution Date | حقل | تاريخ ووقت، إلزامي؛ تاريخ الحدث المقرر لاحقا لهذه الوظيفة. |
| 12 | Priority | حقل | رقم صحيح، اختياري؛ أولوية المهمة كرقم: 0 تعني أعلى أولوية، و10 تعني أقل أولوية. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Automated Name | Automated Name | `automated_name` | نص قصير | اختياري |  | منقول آلياً من ir_actions_server_id.automated_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Action Name | Action Name | `name` | نص قصير | إلزامي |  | منقول آلياً من ir_actions_server_id.name | لا يُدخل (للعرض فقط) |   |  |
| Model | Model | `model_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «النموذج» (ir.model)؛ منقول آلياً من ir_actions_server_id.model_id | لا يُدخل (للعرض فقط) |  يظهر بشرط | النموذج الذي تجرى فيه إجراءات الخادم. |
| Allowed Groups | Allowed Groups | `group_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعات الوصول» (res.groups)؛ منقول آلياً من ir_actions_server_id.group_ids | لا يُدخل (للعرض فقط) |   | المجموعات التي يمكنها تنفيذ إجراء الخادم. اتركها فارغة للسماح للجميع. |
| Allowed states | Allowed states | `allowed_states` | بيانات JSON | اختياري |  | منقول آلياً من ir_actions_server_id.allowed_states | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Type | Type | `state` | قائمة اختيارات ثابتة | إلزامي | تنفيذ الكود | منقول آلياً من ir_actions_server_id.state؛ الخيارات: تحديث السجل، إنشاء سجل، نسخ السجل، إنشاء نشاط، إرسال رسالة، ملاحظة داخلية، إرسال رسالة نصية قصيرة، إضافة مت | لا يُدخل (للعرض فقط) |  يظهر بشرط | نوع إجراء الخادم. القيم التالية متاحة: - 'تحديث السجل': قم بتحديث قيم السجل - 'إنشاء نشاط': أنشئ نشاطاً (المناقشة) - 'إرسال بريد إلكتروني': قم بنشر رسالة أو ملاحظة أو أرسل بريداً إلكترونياً (المناقشة) - 'إرسال الرسائل النصية القصيرة': قم بإرسال الرسائل النصية  |
| Warning | Warning | `warning` | نص طويل | اختياري |  | منقول آلياً من ir_actions_server_id.warning | لا يُدخل (للعرض فقط) |   |  |
| Value Type | Value Type | `evaluation_type` | قائمة اختيارات ثابتة | اختياري | تحديث | منقول آلياً من ir_actions_server_id.evaluation_type؛ الخيارات: تحديث، تسلسل، احتساب | لا يُدخل (للعرض فقط) |   |  |
| Property to Update | Property to Update | `update_property` | نص قصير | اختياري |  | منقول آلياً من ir_actions_server_id.update_property | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Field to Update Path | Field to Update Path | `update_path` | نص قصير | إلزامي بشرط |  | منقول آلياً من ir_actions_server_id.update_path | لا يُدخل (للعرض فقط) |   | مسار للحقل الذي يجب تحديثه. مثال: 'partner_id.name' |
| Field to Update | Field to Update | `update_field_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «حقل» (ir.model.fields)؛ منقول آلياً من ir_actions_server_id.update_field_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Update Related Model | Update Related Model | `update_related_model_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «النموذج» (ir.model)؛ منقول آلياً من ir_actions_server_id.update_related_model_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Many2many Operations | Many2many Operations | `update_m2m_operation` | قائمة اختيارات ثابتة | إلزامي بشرط | جاري إضافة | منقول آلياً من ir_actions_server_id.update_m2m_operation؛ الخيارات: جاري إضافة، جاري الإزالة، التعيين إلى، جاري المسح | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| قيمة العميل | Value | `value` | نص طويل | اختياري |  | منقول آلياً من ir_actions_server_id.value | لا يُدخل (للعرض فقط) |  يظهر بشرط | بالنسبة لتعابير بايثون، قد يحتوي هذا الحقل على تعبير بايثون بوسعه استخدام نفس القيم لحقل الكود في إجراء الخادم. مثال: `env.user.name` لتعيين اسم المستخدم الحالي كالقيمة أو `record.id` لتعيين معرف السجل الذي يعمل فيه الإجراء.  بالنسبة إلى القيم الثابتة، سيتم اس |
| قيمة العميل | Html Value | `html_value` | نص منسق | اختياري |  | منقول آلياً من ir_actions_server_id.html_value | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Sequence to use | Sequence to use | `sequence_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «تسلسل» (ir.sequence)؛ منقول آلياً من ir_actions_server_id.sequence_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| قيمة العميل | Record | `resource_ref` | مرجع لسجل | اختياري |  | منقول آلياً من ir_actions_server_id.resource_ref | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Custom Value | Custom Value | `selection_value` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «اختيار الحقول» (ir.model.fields.selection)؛ منقول آلياً من ir_actions_server_id.selection_value | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Property Selection | Property Selection | `property_selection` | نص قصير | اختياري |  | منقول آلياً من ir_actions_server_id.property_selection | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Boolean Value | Boolean Value | `update_boolean_value` | قائمة اختيارات ثابتة | إلزامي بشرط | نعم (صحيح) | منقول آلياً من ir_actions_server_id.update_boolean_value؛ الخيارات: نعم (صحيح)، لا (خطأ) | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Record to Create | Record to Create | `crud_model_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «النموذج» (ir.model)؛ منقول آلياً من ir_actions_server_id.crud_model_id | لا يُدخل (للعرض فقط) |   | حدد نوع السجل الذي يجب أن يتم إنشاؤه. قم بإعداد هذا الحقل فقط لتحديد نموذج مختلف عن النموذج الأساسي. |
| Link Field | Link Field | `link_field_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «حقل» (ir.model.fields)؛ منقول آلياً من ir_actions_server_id.link_field_id | لا يُدخل (للعرض فقط) |   | حدد الحقل المستخدَم لربط السجل المُنشأ حديثاً في السجل المستخدَم من قِبَل إجراء الخادم. |
| رابط URL | Webhook URL | `webhook_url` | نص قصير | اختياري |  | منقول آلياً من ir_actions_server_id.webhook_url | لا يُدخل (للعرض فقط) |   | رابط URL الذي سيتم إرسال طلب النشر إليه. |
| الحقول | Webhook Fields | `webhook_field_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «حقل» (ir.model.fields)؛ منقول آلياً من ir_actions_server_id.webhook_field_ids | لا يُدخل (للعرض فقط) |   | حقول لإرسال طلب POST. يتم دائماً إرسال معرف ونموذج السجل كـ '_id' و '_model'. يتم إرسال اسم الإجراء الذي قام بتشغيل webhook كـ as '_name'. |
| حمولة العينة | Sample Payload | `webhook_sample_payload` | نص طويل | اختياري |  | منقول آلياً من ir_actions_server_id.webhook_sample_payload | لا يُدخل (للعرض فقط) |   |  |
| Child Actions | Child Actions | `child_ids` | جدول أسطر تابعة | اختياري |  | من «إجراء الخادم» (ir.actions.server)؛ منقول آلياً من ir_actions_server_id.child_ids | لا يُدخل (للعرض فقط) |   | إجراءات الخادم الفرعية التي سوف يتم تنفيذها. لاحظ أن القيمة المُعادة من إجراء الإعادة الأخير ستستخدم كقيمة معادة عامة. |
| Activity Plan | Activity Plan | `activity_plan_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «خطة النشاط» (mail.activity.plan)؛ منقول آلياً من ir_actions_server_id.activity_plan_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Next Activity Type | Next Activity Type | `activity_type_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «نوع النشاط» (mail.activity.type)؛ منقول آلياً من activity_ids.activity_type_id | لا يُدخل (للعرض فقط) |   |  |
| Next Activity Summary | Next Activity Summary | `activity_summary` | نص قصير | اختياري |  | منقول آلياً من activity_ids.summary | لا يُدخل (للعرض فقط) |   |  |
| Due In | Due In | `activity_date_deadline_range` | رقم صحيح | اختياري |  | منقول آلياً من ir_actions_server_id.activity_date_deadline_range | لا يُدخل (للعرض فقط) |   |  |
| Due type | Due type | `activity_date_deadline_range_type` | قائمة اختيارات ثابتة | إلزامي بشرط |  | منقول آلياً من ir_actions_server_id.activity_date_deadline_range_type؛ الخيارات: الأيام، أسابيع، شهور | لا يُدخل (للعرض فقط) |   |  |
| User Type | User Type | `activity_user_type` | قائمة اختيارات ثابتة | إلزامي بشرط |  | منقول آلياً من ir_actions_server_id.activity_user_type؛ الخيارات: مستخدم معين، Specific Role، Dynamic User | لا يُدخل (للعرض فقط) |   | استخدم القيمة 'مستخدم محدد' لتعيين نفس المستخدم على النشاط التالي. واستخدم 'مستخدم ديناميكي' لتحديد اسم حقل المستخدم المراد من السجل. |
| User Field | User Field | `activity_user_field_name` | نص قصير | إلزامي بشرط |  | منقول آلياً من ir_actions_server_id.activity_user_field_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Responsible User | Responsible User | `activity_user_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «المستخدم» (res.users)؛ يُحسب آلياً (_compute_activity_user_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Responsible Role | Responsible Role | `activity_role_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «يُمثّل الدور في النظام الذي يُستخدم لتصنيف المستخدمين. لكل دور اسم فريد ويمكن ربطه بعدة مستخدمين. يمكن ذكر الأدوار في الرسائل لإعلام كافة المستخدمين المرتبط | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Note | Note | `activity_note` | نص منسق | اختياري |  | منقول آلياً من ir_actions_server_id.activity_note | لا يُدخل (للعرض فقط) |   |  |
| Followers Type | Followers Type | `followers_type` | قائمة اختيارات ثابتة | إلزامي بشرط |  | منقول آلياً من ir_actions_server_id.followers_type؛ الخيارات: متابعين محددين، المتابعون الديناميكيون | لا يُدخل (للعرض فقط) |   | - متابعون محددون: حدد جهات اتصال محددة لإضافتها/إزالتها من متابعي السجل.             - المتابعون الديناميكيون: ستتم إضافة/إزالة كافة جهات الاتصال الخاصة بحقل السجل المختار من قائمة المتابعين. |
| المتابعين | Partner | `partner_ids` | اختيار عدة سجلات (وسوم) | إلزامي بشرط |  | من «جهة الاتصال» (res.partner)؛ منقول آلياً من ir_actions_server_id.partner_ids | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Followers Field | Followers Field | `followers_partner_field_name` | نص قصير | إلزامي بشرط |  | منقول آلياً من ir_actions_server_id.followers_partner_field_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Subscriptions | Subscriptions | `subtype_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «Message Subtype» (mail.message.subtype)؛ منقول آلياً من ir_actions_server_id.subtype_ids | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| القالب | Mail Template | `template_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «قالب البريد الإلكتروني» (mail.template)؛ منقول آلياً من ir_actions_server_id.template_id | لا يُدخل (للعرض فقط) |   |  |
| Subscribe Recipients | Subscribe Recipients | `mail_post_autofollow` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من ir_actions_server_id.mail_post_autofollow | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Internal Note | Internal Note | `log_note_note` | نص منسق | إلزامي بشرط |  | منقول آلياً من ir_actions_server_id.log_note_note | لا يُدخل (للعرض فقط) |   |  |
| القالب | SMS Template | `sms_template_id` | اختيار سجل واحد من شاشة أخرى | إلزامي بشرط |  | من «قوالب الرسائل النصية القصيرة» (sms.template)؛ منقول آلياً من ir_actions_server_id.sms_template_id | لا يُدخل (للعرض فقط) |   |  |
| Scheduler User | Scheduler User | `user_id` | اختيار سجل واحد من شاشة أخرى | إلزامي | Administrator | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Interval Number | Interval Number | `interval_number` | رقم صحيح | إلزامي | 1 |  | يُكتب رقماً |   | تكرار كل س. |
| Interval Unit | Interval Unit | `interval_type` | قائمة اختيارات ثابتة | إلزامي | شهور | الخيارات: الدقائق، ساعات، الأيام، أسابيع، شهور | يُختار من القائمة المنسدلة |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Next Execution Date | Next Execution Date | `nextcall` | تاريخ ووقت | إلزامي | 2026-12-31 20:53:34 |  | من التقويم والساعة |   | تاريخ الحدث المقرر لاحقا لهذه الوظيفة. |
| Priority | Priority | `priority` | رقم صحيح | اختياري | 5 |  | يُكتب رقماً |   | أولوية المهمة كرقم: 0 تعني أعلى أولوية، و10 تعني أقل أولوية. |
| Python Code | Python Code | `code` | نص طويل | اختياري |  | منقول آلياً من ir_actions_server_id.code | لا يُدخل (للعرض فقط) | رمز يظهر بشرط | اكتب كود بايثون سيتمكن الإجراء من تنفيذه. بعض المتغيرات متاحة للاستخدام؛ وستجد المساعدة فيما يتعلق بكيفية الكتابة بلغة بايثون في علامة تبويب المساعدة. |
| Explanation | Explanation | `explanation` | نص طويل | اختياري |  | منقول آلياً من ir_actions_server_id.explanation | لا يُدخل (للعرض فقط) | الشرح التوضيحي  | وصف تفصيلي يوضح الوظيفة الفعلية لهذا الإجراء |
| Parent Action | Parent Action | `parent_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «إجراء الخادم» (ir.actions.server)؛ منقول آلياً من ir_actions_server_id.parent_id | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Scheduled Action | Scheduled Action | `ir_cron_ids` | جدول أسطر تابعة | اختياري |  | من «إجراء مجدول» (ir.cron)؛ منقول آلياً من ir_actions_server_id.ir_cron_ids | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Available Models | Available Models | `available_model_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «النموذج» (ir.model)؛ منقول آلياً من ir_actions_server_id.available_model_ids | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Value Field To Show | Value Field To Show | `value_field_to_show` | قائمة اختيارات ثابتة | اختياري |  | منقول آلياً من ir_actions_server_id.value_field_to_show؛ الخيارات: قيمة، html_value، sequence_id، المرجع، update_boolean_value، selection_value، property_select | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Target Model Name | Target Model Name | `crud_model_name` | نص قصير | اختياري |  | منقول آلياً من ir_actions_server_id.crud_model_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Has Activity Plans | Has Activity Plans | `has_activity_plans` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من ir_actions_server_id.has_activity_plans | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Has on demand responsible | Has on demand responsible | `activity_plan_has_user_on_demand` | نعم / لا (مربع اختيار) | اختياري |  | منقول آلياً من ir_actions_server_id.activity_plan_has_user_on_demand | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Model Name | Model Name | `model_name` | نص قصير | اختياري |  | منقول آلياً من ir_actions_server_id.model_name | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| التشغيل يدويًا | إجراء برمجي `method_direct_trigger` | بحسب حالة السجل | لا | زر «التشغيل يدويًا»: ينفذ الإجراء `method_direct_trigger` على «إجراء مجدول». | Run the CRON job in the current (HTTP) thread.  The job is still ran as it would be by the scheduler: a new cursor is used for the execution of the job.  :raises UserError: when the job is already running (`base/models/ir_cron.py`) |
| database | إجراء برمجي `action_open_parent_action` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`base/models/ir_cron.py`) |
| refresh | إجراء برمجي `action_open_scheduled_action` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`base/models/ir_cron.py`) |

#### حالات السجل

تحديث السجل ← إنشاء سجل ← نسخ السجل ← إنشاء نشاط ← إرسال رسالة ← ملاحظة داخلية ← إرسال رسالة نصية قصيرة ← إضافة متابعين ← إزالة المتابعين ← تنفيذ الكود ← أرسل إشعارات Webhook ← الإجراءات المتعددة

#### البحث والفلاتر

- **يُبحث في:** إجراء مجدول، Scheduler User، Model، Next Execution Date، Active
- **فلاتر جاهزة:** الكل، مؤرشف، المستخدم، تنفيذ، النموذج
- **تجميع حسب:** المستخدم، تنفيذ، النموذج

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `ir_cron_check_strictly_positive_interval`: The interval number must be a strictly positive number.

<a id="s55"></a>

### 10.57 مشغلات الإجراءات المجدولة — Scheduled Actions Triggers

- **المسار:** الإعدادات / تقني / تشغيل تلقائي / مشغلات الإجراءات المجدولة
- **Path:** Settings / Technical / Automation / Scheduled Actions Triggers
- **البيانات:** الإجراء المُشغَّل (`ir.cron.trigger`، الجدول `ir_cron_trigger`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «الإجراء المُشغَّل».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / تشغيل تلقائي / الإجراءات المجدولة

![مشغلات الإجراءات المجدولة: قائمة السجلات](images/m55_1.jpg)

*الصورة: مشغلات الإجراءات المجدولة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Cron | عمود | اختيار سجل واحد من شاشة أخرى؛ من «إجراء مجدول» (ir.cron) |
| 5 | اتصال في | عمود | تاريخ ووقت |

![مشغلات الإجراءات المجدولة: سجل جديد (لم يُحفظ)](images/m55_2.jpg)

*الصورة: مشغلات الإجراءات المجدولة — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | Cron | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «إجراء مجدول» (ir.cron) |
| 4 | اتصال في | حقل | تاريخ ووقت، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Cron | Cron | `cron_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «إجراء مجدول» (ir.cron) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Call At | Call At | `call_at` | تاريخ ووقت | إلزامي |  |  | من التقويم والساعة |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Cron، Call At

<a id="s222"></a>

### 10.58 عوامل تصفية لوحات المتابعة — User-defined Dashboard Filters

- **المسار:** الإعدادات / تقني / لوحات المتابعة / عوامل تصفية لوحات المتابعة
- **Path:** Settings / Technical / Dashboards / User-defined Dashboard Filters
- **البيانات:** Dashboard Favorite Filter (`spreadsheet.dashboard.favorite.filters`، الجدول `spreadsheet_dashboard_favorite_filters`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «Dashboard Favorite Filter».
- **من يرى الشاشة في القائمة:** لوحة المتابعة / مدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): لوحة المتابعة / مدير (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون؛ لوحات المتابعة / التهيئة / لوحات المتابعة

![عوامل تصفية لوحات المتابعة: قائمة السجلات](images/m222_1.jpg)

*الصورة: عوامل تصفية لوحات المتابعة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اسم التصفية | عمود | نص قصير |
| 5 | لوحة المتابعة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «لوحة بيانات جداول البيانات» (spreadsheet.dashboard) |
| 6 | المستخدمون | عمود | اختيار عدة سجلات (وسوم)؛ من «المستخدم» (res.users)؛ The users the filter is shared with. If empty, the filter is shared with all users. |
| 7 | التصفية الافتراضية | عمود | نعم / لا (مربع اختيار) |

![عوامل تصفية لوحات المتابعة: سجل جديد (لم يُحفظ)](images/m222_2.jpg)

*الصورة: عوامل تصفية لوحات المتابعة — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | اسم التصفية | حقل | نص قصير، إلزامي |
| 4 | مشترك مع? | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «المستخدم» (res.users)؛ The users the filter is shared with. If empty, the filter is shared with all users. |
| 5 | التصفية الافتراضية | حقل | نعم / لا (مربع اختيار)، اختياري |
| 6 | لوحة المتابعة | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «لوحة بيانات جداول البيانات» (spreadsheet.dashboard) |
| 7 | Global Filters | حقل | بيانات JSON، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Filter Name | Filter Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| مشترك مع | Users | `user_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «المستخدم» (res.users) | يُختار واحد أو أكثر من القائمة |   | The users the filter is shared with. If empty, the filter is shared with all users. |
| Default Filter | Default Filter | `is_default` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Dashboard | Dashboard | `dashboard_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «لوحة بيانات جداول البيانات» (spreadsheet.dashboard) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Global Filters | Global Filters | `global_filters` | بيانات JSON | اختياري |  |  |  |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Filter Name، Dashboard، Users
- **فلاتر جاهزة:** Global، My filters، Archived، User، لوحة المتابعة
- **تجميع حسب:** User، لوحة المتابعة

<a id="s44"></a>

### 10.59 أصول — Assets

- **المسار:** الإعدادات / تقني / هيكل قاعدة البيانات / أصول
- **Path:** Settings / Technical / Database Structure / Assets
- **البيانات:** أصل (`ir.asset`، الجدول `ir_asset`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «أصل».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)

![أصول: قائمة السجلات](images/m44_1.jpg)

*الصورة: أصول — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | الاسم | عمود | نص قصير |
| 5 | اسم الحزمة | عمود | نص قصير |
| 6 | تسلسل | عمود | رقم صحيح |
| 7 | نشط | عمود | نعم / لا (مربع اختيار) |

![أصول: سجل جديد (لم يُحفظ)](images/m44_2.jpg)

*الصورة: أصول — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | الاسم | حقل | نص قصير، إلزامي |
| 4 | اسم الحزمة | حقل | نص قصير، إلزامي |
| 5 | التوجيه | حقل | قائمة اختيارات ثابتة، اختياري؛ الخيارات: إضافة، إضافة إلى البداية، بعد، قبل، إزالة، استبدال، تضمين |
| 6 | تسلسل | حقل | رقم صحيح، إلزامي |
| 7 | نشط | حقل | نعم / لا (مربع اختيار)، اختياري |
| 8 | Path (or glob pattern) | حقل | نص قصير، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Bundle name | Bundle name | `bundle` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Directive | Directive | `directive` | قائمة اختيارات ثابتة | اختياري | إضافة | الخيارات: إضافة، إضافة إلى البداية، بعد، قبل، إزالة، استبدال، تضمين | يُختار من القائمة المنسدلة |   |  |
| Sequence | Sequence | `sequence` | رقم صحيح | إلزامي | 16 |  | يُكتب رقماً |   |  |
| active | active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Target | Target | `target` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط |  |
| Path (or glob pattern) | Path (or glob pattern) | `path` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name، Bundle name، Directive، Sequence، Path (or glob pattern)
- **فلاتر جاهزة:** نشط

<a id="s47"></a>

### 10.60 اختيار الحقول — Fields Selection

- **المسار:** الإعدادات / تقني / هيكل قاعدة البيانات / اختيار الحقول
- **Path:** Settings / Technical / Database Structure / Fields Selection
- **البيانات:** اختيار الحقول (`ir.model.fields.selection`، الجدول `ir_model_fields_selection`)
- **عدد السجلات في نسخة الاختبار:** 2805
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «اختيار الحقول».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): صلاحيات الوصول (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / هيكل قاعدة البيانات / الحقول

![اختيار الحقول: قائمة السجلات](images/m47_1.jpg)

*الصورة: اختيار الحقول — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | حقل | عمود | اختيار سجل واحد من شاشة أخرى؛ من «حقل» (ir.model.fields) |
| 6 | القيمة | عمود | نص قصير |
| 7 | الاسم | عمود | نص قصير |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Field | Field | `field_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «حقل» (ir.model.fields) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Value | Value | `value` | نص قصير | إلزامي |  |  | يُكتب باليد |  يظهر بشرط |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Sequence | Sequence | `sequence` | رقم صحيح | اختياري | 1000 |  | يُكتب رقماً |  يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** حقل، قائمة خيارات
- **فلاتر جاهزة:** حقل
- **تجميع حسب:** حقل

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `ir_model_fields_selection_selection_field_uniq`: Selections values must be unique per field

<a id="s52"></a>

### 10.61 التحليل — Profiling

- **المسار:** الإعدادات / تقني / هيكل قاعدة البيانات / التحليل
- **Path:** Settings / Technical / Database Structure / Profiling
- **البيانات:** نتيجة تحليل الأداء (`ir.profile`، الجدول `ir_profile`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «نتيجة تحليل الأداء».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)

![التحليل: قائمة السجلات](images/m52_1.jpg)

*الصورة: التحليل — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | تاريخ الإنشاء | عمود | تاريخ ووقت |
| 4 | الجلسة | عمود | نص قصير |
| 5 | الوصف | عمود | نص قصير |
| 6 | عدد القيود | عمود | رقم صحيح |
| 7 | فتح | عمود | نص طويل؛ يُحسب آلياً (_compute_speedscope_url) ولا يُحفظ |
| 8 | فتح تهيئة الملفات التعريفية | عمود | نص طويل؛ يُحسب آلياً (_compute_config_url) ولا يُحفظ |
| 9 | المدة | عمود | رقم عشري؛ الوقت الفعلي المقضي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| SQL queries | Queries Count | `sql_count` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   |  |
| Description | Description | `name` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Session | Session | `session` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| CPU Duration | CPU Duration | `cpu_duration` | رقم عشري | اختياري |  |  | يُكتب رقماً |   | ساعة وحدة المعالجة المركزية (لا تشمل العمليات الأخرى أو SQL) |
| Entry count | Entry count | `entry_count` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   |  |
| Open | Open | `speedscope_url` | نص طويل | اختياري |  | يُحسب آلياً (_compute_speedscope_url) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Open profiles config | Open profiles config | `config_url` | نص طويل | اختياري |  | يُحسب آلياً (_compute_config_url) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Qweb | Qweb | `qweb` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| database | إجراء برمجي `action_open_sql_queries` | بحسب حالة السجل | لا | يفتح شاشة مرتبطة. |  (`base/models/ir_profile.py`) |

#### البحث والفلاتر

- **يُبحث في:** الاسم، الجلسة
- **فلاتر جاهزة:** الجلسة
- **تجميع حسب:** الجلسة

<a id="s46"></a>

### 10.62 الحقول — Fields

- **المسار:** الإعدادات / تقني / هيكل قاعدة البيانات / الحقول
- **Path:** Settings / Technical / Database Structure / Fields
- **البيانات:** حقل (`ir.model.fields`، الجدول `ir_model_fields`)
- **عدد السجلات في نسخة الاختبار:** 13236
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «حقل».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): صلاحيات الوصول (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المجموعات؛ الإعدادات / تقني / هيكل قاعدة البيانات / اختيار الحقول؛ الإعدادات / تقني / هيكل قاعدة البيانات / النماذج

![الحقول: قائمة السجلات](images/m46_1.jpg)

*الصورة: الحقول — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اسم الحقل | عمود | نص قصير |
| 5 | ملصق الحقل | عمود | نص قصير |
| 6 | النموذج | عمود | اختيار سجل واحد من شاشة أخرى؛ من «النموذج» (ir.model)؛ النموذج الذي ينتمي إليه هذا الحقل |
| 7 | نوع الحقل | عمود | قائمة اختيارات ثابتة؛ الخيارات: ثنائي، قيمة منطقية، حرف، التاريخ، التاريخ والوقت، عدد عشري، html، عدد صحيح، json، علاقة متعدد لمتعدد، علاقة متعدد لواحد، many2one_reference … |
| 8 | النوع | عمود | قائمة اختيارات ثابتة؛ الخيارات: حقل مخصص، الحقل الأساسي |
| 9 | مُخزّن | عمود | نعم / لا (مربع اختيار)؛ ما إذا كانت القيمة مخزنة في قاعدة البيانات أم لا. |
| 10 | للقراءة فقط | عمود | نعم / لا (مربع اختيار) |
| 11 | النموذج ذو الصلة | عمود | نص قصير؛ لحقول العلاقة، للاسم التقني للنموذج المستهدف |

![الحقول: السجل](images/m46_2.jpg)

*الصورة: الحقول — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الخصائص | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 2 | صلاحيات الوصول | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | Field Name | حقل | نص قصير، إلزامي |
| 4 | Field Label | حقل | نص قصير، إلزامي |
| 5 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model)؛ النموذج الذي ينتمي إليه هذا الحقل |
| 6 | Field Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: ثنائي، قيمة منطقية، حرف، التاريخ، التاريخ والوقت، عدد عشري، html، عدد صحيح، json، علاقة متعدد لمتعدد، علاقة متعدد لواحد، many2one_reference … |
| 7 | مطلوب | حقل | نعم / لا (مربع اختيار)، اختياري |
| 8 | للقراءة فقط | حقل | نعم / لا (مربع اختيار)، اختياري |
| 9 | Enable Ordered Tracking | حقل | رقم صحيح، اختياري؛ إذا تم تعيينه، يتم تعقب كل تعديل يتم إجراؤه على هذا الحقل. تُستخدم القيمة لترتيب قيم التعقب. |
| 10 | Related Model | حقل | نص قصير، اختياري؛ لحقول العلاقة، للاسم التقني للنموذج المستهدف |

![الحقول: السجل — تبويب «صلاحيات الوصول»](images/m46_2_1.jpg)

*الصورة: الحقول — السجل — تبويب «صلاحيات الوصول»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الخصائص | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 2 | صلاحيات الوصول | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | Field Name | حقل | نص قصير، إلزامي |
| 4 | Field Label | حقل | نص قصير، إلزامي |
| 5 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model)؛ النموذج الذي ينتمي إليه هذا الحقل |
| 6 | Field Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: ثنائي، قيمة منطقية، حرف، التاريخ، التاريخ والوقت، عدد عشري، html، عدد صحيح، json، علاقة متعدد لمتعدد، علاقة متعدد لواحد، many2one_reference … |
| 7 | Groups | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «مجموعات الوصول» (res.groups) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Field Name | Field Name | `name` | نص قصير | إلزامي | x_ |  | يُكتب باليد |   |  |
| Field Label | Field Label | `field_description` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Model | Model | `model_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)، وللقراءة فقط في بعض الحالات |   | النموذج الذي ينتمي إليه هذا الحقل |
| Field Type | Field Type | `ttype` | قائمة اختيارات ثابتة | إلزامي |  | الخيارات: ثنائي، قيمة منطقية، حرف، التاريخ، التاريخ والوقت، عدد عشري، html، عدد صحيح، json، علاقة متعدد لمتعدد، علاقة متعدد لواحد، many2one_reference … | يُختار من القائمة المنسدلة |   |  |
| Field Help | Field Help | `help` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   |  |
| Required | Required | `required` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الخصائص  |  |
| Readonly | Readonly | `readonly` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | الخصائص  |  |
| Stored | Stored | `store` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع | الخصائص يظهر بشرط | ما إذا كانت القيمة مخزنة في قاعدة البيانات أم لا. |
| Allowed Index Types | Allowed Index Types | `allowed_index_types` | بيانات JSON | اختياري |  | يُحسب آلياً (_compute_allowed_index_types) ولا يُحفظ | لا يُدخل (للعرض فقط) | الخصائص يظهر بشرط |  |
| Index | Index | `index` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: شجرة B (B-tree)، شجرة B (B-tree)، باستثناء القيم الفارغة، ثلاثي الحروف (Trigram) | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | نوع فهرس قاعدة البيانات المطلوب لهذا الحقل. تدعم فهارس B-tree عمليات البحث بالمطابقة والنطاق؛ ويساعد استبعاد القيم الفارغة على تقليص حجم الفهرس عندما تكون معظم القيم فارغة؛ بينما تُسرّع فهارس الثلاثيات (Trigram) البحث في الأنماط النصية. ترك هذا الخيار فارغًا ل |
| Copied | Copied | `copied` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_copied) ويُحفظ | لا يُدخل (للعرض فقط) | الخصائص يظهر بشرط | ما إذا كان يتم نسخ القيمة عند استنساخ السجل أم لا. |
| Type | Type | `state` | قائمة اختيارات ثابتة | إلزامي | حقل مخصص | الخيارات: حقل مخصص، الحقل الأساسي | يُختار من القائمة المنسدلة | الخصائص يظهر بشرط |  |
| Enable Ordered Tracking | Enable Ordered Tracking | `tracking` | رقم صحيح | اختياري |  |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | إذا تم تعيينه، يتم تعقب كل تعديل يتم إجراؤه على هذا الحقل. تُستخدم القيمة لترتيب قيم التعقب. |
| In Apps | In Apps | `modules` | نص قصير | اختياري |  | يُحسب آلياً (_in_modules) ولا يُحفظ | لا يُدخل (للعرض فقط) | الخصائص يظهر بشرط | قائمة التطبيقات التي يكون الحقل فيها معرفاً |
| Translatable | Translatable | `translate` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: الترجمة ككل، ترجمة مصطلحات HTML، ترجمة مصطلحات XML | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | ما إذا كان يمكن ترجمة قيم هذا الحقل أم لا (تمكين آلية الترجمة لهذا الحقل) |
| Size | Size | `size` | رقم صحيح | اختياري |  |  | يُكتب رقماً، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط |  |
| Related Model | Related Model | `relation` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | لحقول العلاقة، للاسم التقني للنموذج المستهدف |
| Expand Groups | Expand Groups | `group_expand` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | إذا كان محدداً، ستكون كافة السجلات للنموذج المستهدف مشمولة في نتيجة مجمعة (مثال: عوامل تصفية "التجميع حسب"، أعمدة كانبان، إلخ). يرجى الملاحظة بأنه قد يخفض ذلك من الأداء بشكل كبير إذا كان النموذج المستهدف للحقل يحتوي على الكثير من السجلات؛ يُستخدم عادةً في النم |
| On Delete | On Delete | `on_delete` | قائمة اختيارات ثابتة | اختياري | التعيين كقيمة باطلة | الخيارات: تعاقُب، التعيين كقيمة باطلة، تقييد | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | خاصية عند الحذف لحقول متعدد إلى واحد |
| Relation Field | Relation Field | `relation_field` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | بالنسبة لحقول one2many، يمثل الحقل في النموذج المستهدف الذي يربط العلاقة العكسية many2one |
| Relation Model Field | Relation Model Field | `relation_model_field` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | بالنسبة لحقول many2one_reference، يمثل هذا الحقل الاسم البرمجي للنموذج المستهدف |
| Relation Table | Relation Table | `relation_table` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | يُستَخدم لحقول متعدد إلى متعدد المخصصة لتحديد اسم جدول علاقة مخصص |
| Column 1 | Column 1 | `column1` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | عمود يشير إلى السجل في جدول النموذج |
| Column 2 | Column 2 | `column2` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | عمود يشير إلى السجل في جدول comodel |
| Domain | Domain | `domain` | نص قصير | اختياري | [] |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | النطاق الاختياري لتقييد القيم الممكنة لحقل العلاقة، يعرف في لغة بايثون بطريقة ثلاثية، مثال: [('color','=','red')] |
| Currency field | Currency field | `currency_field` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات | الخصائص يظهر بشرط | اسم حقل متعدد إلى واحد، الذي يحتوي على res.currency |
| Sanitize HTML | Sanitize HTML | `sanitize` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات | الخصائص / HTML/خصائص التعقيم يظهر بشرط |  |
| Sanitize HTML overridable | Sanitize HTML overridable | `sanitize_overridable` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات | الخصائص / HTML/خصائص التعقيم يظهر بشرط |  |
| Sanitize HTML Tags | Sanitize HTML Tags | `sanitize_tags` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات | الخصائص / HTML/خصائص التعقيم يظهر بشرط |  |
| Sanitize HTML Attributes | Sanitize HTML Attributes | `sanitize_attributes` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات | الخصائص / HTML/خصائص التعقيم يظهر بشرط |  |
| Sanitize HTML Style | Sanitize HTML Style | `sanitize_style` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات | الخصائص / HTML/خصائص التعقيم يظهر بشرط |  |
| Sanitize HTML Form | Sanitize HTML Form | `sanitize_form` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات | الخصائص / HTML/خصائص التعقيم يظهر بشرط |  |
| Strip Style Attribute | Strip Style Attribute | `strip_style` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات | الخصائص / HTML/خصائص التعقيم يظهر بشرط |  |
| Strip Class Attribute | Strip Class Attribute | `strip_classes` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات | الخصائص / HTML/خصائص التعقيم يظهر بشرط |  |
| Selection Options | Selection Options | `selection_ids` | جدول أسطر تابعة | اختياري |  | من «اختيار الحقول» (ir.model.fields.selection) | «إضافة سطر» داخل الجدول | الخصائص  |  |
| Related Field Definition | Related Field Definition | `related` | نص قصير | اختياري |  |  | يُكتب باليد | احتساب  | الحقل المقابل ذو الصلة، إن وجد. يجب أن تكون قائمة أسماء حقول مفصولة بنقاط. |
| Dependencies | Dependencies | `depends` | نص قصير | إلزامي بشرط |  |  | يُكتب باليد | احتساب  | تبعيات طريقة الاحتساب؛ قائمة بأسماء حقول مفصولة بفواصل، مثل      الاسم، partner_id.name |
| Compute | Compute | `compute` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | احتساب  | Code to compute the value of the field. Iterate on the recordset 'self' and assign the field's value:      for record in self:         record['size'] = len(record.name)  Modules time, datetime, dateutil are available. |
| Groups | Groups | `groups` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعات الوصول» (res.groups) | يُختار واحد أو أكثر من القائمة | صلاحيات الوصول  |  |

<!--/detail-->
**أسطر «Selection Options»** (اختيار الحقول): sequence (رقم صحيح)، value (نص قصير)، Field Name (نص قصير)

#### حالات السجل

حقل مخصص ← الحقل الأساسي

#### البحث والفلاتر

- **يُبحث في:** حقل، Model، Field Type، Required، Readonly، Related Model
- **فلاتر جاهزة:** مطلوب، للقراءة فقط، مُخصص، قاعدة، ترجِم، النموذج، نوع الحقل
- **تجميع حسب:** النموذج، نوع الحقل

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_currency_field` في `base/models/ir_model.py`
- Check whether all fields in dependencies are valid. (`_check_depends`)
- تحقق برمجي `_check_domain` في `base/models/ir_model.py`
- تحقق برمجي `_check_index` في `base/models/ir_model.py`
- تحقق برمجي `_check_name` في `base/models/ir_model.py`
- تحقق برمجي `_check_on_delete_required_m2o` في `base/models/ir_model.py`
- تحقق برمجي `_check_related` في `base/models/ir_model.py`
- تحقق برمجي `_check_relation` في `base/models/ir_model.py`
- تحقق برمجي `_check_relation_field` في `base/models/ir_model.py`
- تحقق برمجي `_check_relation_table` في `base/models/ir_model.py`
- قاعدة في قاعدة البيانات `ir_model_fields_name_unique`: Field names must be unique per model.
- قاعدة في قاعدة البيانات `ir_model_fields_size_gt_zero`: Size of the field cannot be negative.
- قاعدة في قاعدة البيانات `ir_model_fields_name_manual_field`: Custom fields must have a name that starts with 'x_'!

<a id="s43"></a>

### 10.63 الدقة العشرية — Decimal Accuracy

- **المسار:** الإعدادات / تقني / هيكل قاعدة البيانات / الدقة العشرية
- **Path:** Settings / Technical / Database Structure / Decimal Accuracy
- **البيانات:** الدقة العشرية (`decimal.precision`، الجدول `decimal_precision`)
- **عدد السجلات في نسخة الاختبار:** 7
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «الدقة العشرية».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): نقطة البيع / المستخدم (ع)؛ المنصب / المدير (عت)

![الدقة العشرية: قائمة السجلات](images/m43_1.jpg)

*الصورة: الدقة العشرية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | الاستخدام | عمود | نص قصير |
| 4 | خانات الأرقام | عمود | رقم صحيح |

![الدقة العشرية: السجل](images/m43_2.jpg)

*الصورة: الدقة العشرية — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Usage | حقل | نص قصير، إلزامي |
| 2 | Digits | حقل | رقم صحيح، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Usage | Usage | `name` | نص قصير | إلزامي |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |   |  |
| Digits | Digits | `digits` | رقم صحيح | إلزامي | 2 |  | يُكتب رقماً |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Usage

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `decimal_precision_name_uniq`: Only one value can be defined for each given usage!

<a id="s50"></a>

### 10.64 المرفقات — Attachments

- **المسار:** الإعدادات / تقني / هيكل قاعدة البيانات / المرفقات
- **Path:** Settings / Technical / Database Structure / Attachments
- **البيانات:** مرفق (`ir.attachment`، الجدول `ir_attachment`)
- **عدد السجلات في نسخة الاختبار:** 14
- **طرق العرض:** kanban,list,form
- **الهدف (من نص المساعدة في الشاشة):** Attach a new document
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ الدور / مستخدم بصلاحيات محدودة (ع)؛ الدور / مستخدم بصلاحيات محدودة (تإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون

![المرفقات: قائمة السجلات](images/m50_1.jpg)

*الصورة: المرفقات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر |  |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | بطاقة سجل | بطاقة | بطاقة سجل: الضغط عليها يفتح السجل. |

![المرفقات: السجل](images/m50_2.jpg)

*الصورة: المرفقات — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Name | حقل | نص قصير، إلزامي |
| 2 | Type | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: رابط URL، الملف؛ يمكنك أن ترفع ملفًا من جهازك أو تنسخ وتلصق رابط الملف. |
| 3 | File Content (raw) | حقل | ملف أو صورة، اختياري؛ يُحسب آلياً (_compute_raw) ولا يُحفظ |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Type | Type | `type` | قائمة اختيارات ثابتة | إلزامي | الملف | الخيارات: رابط URL، الملف | يُختار من القائمة المنسدلة |   | يمكنك أن ترفع ملفًا من جهازك أو تنسخ وتلصق رابط الملف. |
| File Content (raw) | File Content (raw) | `raw` | ملف أو صورة | اختياري |  | يُحسب آلياً (_compute_raw) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Url | Url | `url` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط |  |
| Mime Type | Mime Type | `mimetype` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط |  |
| Resource Model | Resource Model | `res_model` | نص قصير | اختياري |  |  | يُكتب باليد | مرفق بـ  |  |
| Resource Field | Resource Field | `res_field` | نص قصير | اختياري |  |  | يُكتب باليد | مرفق بـ  |  |
| Resource ID | Resource ID | `res_id` | مرجع | اختياري |  |  |  | مرفق بـ  |  |
| Resource Name | Resource Name | `res_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_res_name) ولا يُحفظ | لا يُدخل (للعرض فقط) | مرفق بـ  |  |
| Is public document | Is public document | `public` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | مرفق بـ  |  |
| Created by | Created by | `create_uid` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | السجل  |  |
| Created on | Created on | `create_date` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة | السجل  |  |
| Description | Description | `description` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الوصف  |  |
| Indexed Content | Indexed Content | `index_content` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | المحتوى المفهرس  |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** مرفق، Created on، أنشأه، Type
- **فلاتر جاهزة:** مستنداتي، رابط URL، مُخزّن، المالك، النوع، تاريخ الإنشاء
- **تجميع حسب:** المالك، النوع، تاريخ الإنشاء

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_circular_attachment` في `base/models/ir_attachment.py`
- تحقق برمجي `_check_unsplash` في `web_unsplash/models/ir_attachment.py`
- قاعدة في قاعدة البيانات `ir_attachment_res_idx`: 
- قاعدة في قاعدة البيانات `ir_attachment_mail_call_artifact_uniq`: Only one attachment per call artifact is allowed.

<a id="s45"></a>

### 10.65 النماذج — Models

- **المسار:** الإعدادات / تقني / هيكل قاعدة البيانات / النماذج
- **Path:** Settings / Technical / Database Structure / Models
- **البيانات:** النموذج (`ir.model`، الجدول `ir_model`)
- **عدد السجلات في نسخة الاختبار:** 632
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «النموذج».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المحاسبة / المدير (ع)؛ صلاحيات الوصول (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / الأمن / صلاحيات الوصول؛ الإعدادات / تقني / هيكل قاعدة البيانات / الحقول؛ الإعدادات / تقني / واجهة المستخدم / أدوات العرض

![النماذج: قائمة السجلات](images/m45_1.jpg)

*الصورة: النماذج — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | النموذج | عمود | نص قصير |
| 5 | وصف النموذج | عمود | نص قصير |
| 6 | النوع | عمود | قائمة اختيارات ثابتة؛ الخيارات: مُخصص، قاعدة |
| 7 | نموذج عابر | عمود | نعم / لا (مربع اختيار) |

![النماذج: السجل](images/m45_2.jpg)

*الصورة: النماذج — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحقول | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 2 | صلاحيات الوصول | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | Model Description | حقل | نص قصير، إلزامي |
| 4 | Explanation | حقل | نص طويل، اختياري؛ وصف تفصيلي يوضح الغرض من هذا النموذج |
| 5 | Model | حقل | نص قصير، إلزامي |
| 6 | Order | حقل | نص قصير، إلزامي؛ تعبير SQL لسجلات الطلب في النموذج؛ مثال: "x_sequence asc, id desc" |
| 7 | Fields | حقل | جدول أسطر تابعة، إلزامي؛ من «حقل» (ir.model.fields) |

![النماذج: السجل — تبويب «صلاحيات الوصول»](images/m45_2_1.jpg)

*الصورة: النماذج — السجل — تبويب «صلاحيات الوصول»*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحقول | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 2 | صلاحيات الوصول | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 3 | Model Description | حقل | نص قصير، إلزامي |
| 4 | Explanation | حقل | نص طويل، اختياري؛ وصف تفصيلي يوضح الغرض من هذا النموذج |
| 5 | Model | حقل | نص قصير، إلزامي |
| 6 | Order | حقل | نص قصير، إلزامي؛ تعبير SQL لسجلات الطلب في النموذج؛ مثال: "x_sequence asc, id desc" |
| 7 | Access | حقل | جدول أسطر تابعة، اختياري؛ من «قاعدة» (ir.access) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Model Description | Model Description | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Explanation | Explanation | `explanation` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) |   | وصف تفصيلي يوضح الغرض من هذا النموذج |
| Model | Model | `model` | نص قصير | إلزامي | x_ |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |   |  |
| Order | Order | `order` | نص قصير | إلزامي | id |  | يُكتب باليد |   | تعبير SQL لسجلات الطلب في النموذج؛ مثال: "x_sequence asc, id desc" |
| Abstract Model | Abstract Model | `abstract` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Transient Model | Transient Model | `transient` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Has Mail Thread | Has Mail Thread | `is_mail_thread` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Has Mail Activity | Has Mail Activity | `is_mail_activity` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Has Mail Blacklist | Has Mail Blacklist | `is_mail_blacklist` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Type | Type | `state` | قائمة اختيارات ثابتة | اختياري | مُخصص | الخيارات: مُخصص، قاعدة | يُختار من القائمة المنسدلة |  يظهر بشرط |  |
| In Apps | In Apps | `modules` | نص قصير | اختياري |  | يُحسب آلياً (_in_modules) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | قائمة التطبيقات التي يكون الكائن فيها معرفاً أو مورثاً |
| Fields | Fields | `field_id` | جدول أسطر تابعة | إلزامي |  | من «حقل» (ir.model.fields) | «إضافة سطر» داخل الجدول | الحقول  |  |
| Access | Access | `access_ids` | جدول أسطر تابعة | اختياري |  | من «قاعدة» (ir.access) | «إضافة سطر» داخل الجدول | صلاحيات الوصول  |  |
| Information | Information | `info` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | الملاحظات  |  |
| Views | Views | `view_ids` | جدول أسطر تابعة | اختياري |  | من «أداة العرض» (ir.ui.view)؛ يُحسب آلياً (_view_ids) ولا يُحفظ | لا يُدخل (للعرض فقط) | أدوات العرض  |  |

<!--/detail-->
**أسطر «Fields»** (حقل): Model Description (نص قصير)، field_description (نص قصير)، ttype (قائمة اختيارات ثابتة)، required (نعم / لا (مربع اختيار))، readonly (نعم / لا (مربع اختيار))، index (قائمة اختيارات ثابتة)، Type (قائمة اختيارات ثابتة)، help (نص طويل)، store (نعم / لا (مربع اختيار))، allowed_index_types (بيانات JSON)، copied (نعم / لا (مربع اختيار))، tracking (رقم صحيح)، In Apps (نص قصير)، translate (قائمة اختيارات ثابتة)، size (رقم صحيح)، relation (نص قصير)، on_delete (قائمة اختيارات ثابتة)، relation_field (نص قصير)، relation_table (نص قصير)، column1 (نص قصير)، column2 (نص قصير)، domain (نص قصير)، selection_ids (جدول أسطر تابعة)، related (نص قصير)، depends (نص قصير)

**أسطر «Access»** (قاعدة): Model Description (نص قصير)، domain (نص قصير)، kind (قائمة اختيارات ثابتة)، group_id (اختيار سجل واحد من شاشة أخرى)، for_create (نعم / لا (مربع اختيار))، for_read (نعم / لا (مربع اختيار))، for_write (نعم / لا (مربع اختيار))، for_unlink (نعم / لا (مربع اختيار))، operation (قائمة اختيارات ثابتة)، is_standard (نعم / لا (مربع اختيار))

**أسطر «Views»** (أداة العرض): Model Description (نص قصير)، تسلسل (رقم صحيح)، type (قائمة اختيارات ثابتة)، Model (نص قصير)، xml_id (نص قصير)، inherit_id (اختيار سجل واحد من شاشة أخرى)، technical_usage (قائمة اختيارات ثابتة)

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| إنشاء قائمة | يفتح شاشة `2` | بحسب حالة السجل | لا | يفتح شاشة «إنشاء القائمة». |  |
| تخصيص | إجراء برمجي `customize` | بحسب حالة السجل | لا | زر «تخصيص»: ينفذ الإجراء `customize` على «النموذج». |  |

#### حالات السجل

مُخصص ← قاعدة

#### البحث والفلاتر

- **يُبحث في:** النموذج، الاسم التقني
- **فلاتر جاهزة:** محادثة البريد، نشاط البريد، القائمة السوداء للبريد، تجريدي، عابر، مُخصص، قاعدة

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_fold_name` في `base/models/ir_model.py`
- تحقق برمجي `_check_model_name` في `base/models/ir_model.py`
- تحقق برمجي `_check_order` في `base/models/ir_model.py`
- قاعدة في قاعدة البيانات `ir_model_obj_name_uniq`: Each model must have a unique name.

<a id="s51"></a>

### 10.66 تسجيل — Logging

- **المسار:** الإعدادات / تقني / هيكل قاعدة البيانات / تسجيل
- **Path:** Settings / Technical / Database Structure / Logging
- **البيانات:** تسجيل (`ir.logging`، الجدول `ir_logging`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «تسجيل».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): صلاحيات الوصول (عتإح)

![تسجيل: قائمة السجلات](images/m51_1.jpg)

*الصورة: تسجيل — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | تاريخ الإنشاء | عمود | تاريخ ووقت |
| 5 | أنشأه | عمود | رقم صحيح |
| 6 | اسم قاعدة البيانات | عمود | نص قصير |
| 7 | النوع | عمود | قائمة اختيارات ثابتة؛ الخيارات: العميل، الخادم |
| 8 | الاسم | عمود | نص قصير |
| 9 | المستوى | عمود | نص قصير |
| 10 | المسار | عمود | نص قصير |
| 11 | البند | عمود | نص قصير |
| 12 | وظيفة | عمود | نص قصير |

![تسجيل: سجل جديد (لم يُحفظ)](images/m51_2.jpg)

*الصورة: تسجيل — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | Created by | حقل | رقم صحيح، اختياري |
| 4 | اسم قاعدة البيانات | حقل | نص قصير، اختياري |
| 5 | النوع | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: العميل، الخادم |
| 6 | الاسم | حقل | نص قصير، إلزامي |
| 7 | المستوى | حقل | نص قصير، اختياري |
| 8 | المسار | حقل | نص قصير، إلزامي |
| 9 | البند | حقل | نص قصير، إلزامي |
| 10 | وظيفة | حقل | نص قصير، إلزامي |
| 11 | الرسالة | حقل | نص طويل، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Created on | Created on | `create_date` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة | تفاصيل الإنشاء  |  |
| Created by | Created by | `create_uid` | رقم صحيح | اختياري |  |  | يُكتب رقماً | تفاصيل الإنشاء  |  |
| Database Name | Database Name | `dbname` | نص قصير | اختياري |  |  | يُكتب باليد | تفاصيل الإنشاء  |  |
| Type | Type | `type` | قائمة اختيارات ثابتة | إلزامي |  | الخيارات: العميل، الخادم | يُختار من القائمة المنسدلة | تفاصيل التسجيل  |  |
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد | تفاصيل التسجيل  |  |
| Level | Level | `level` | نص قصير | اختياري |  |  | يُكتب باليد | تفاصيل التسجيل  |  |
| Path | Path | `path` | نص قصير | إلزامي |  |  | يُكتب باليد | تفاصيل التسجيل  |  |
| Line | Line | `line` | نص قصير | إلزامي |  |  | يُكتب باليد | تفاصيل التسجيل  |  |
| Function | Function | `func` | نص قصير | إلزامي |  |  | يُكتب باليد | تفاصيل التسجيل  |  |
| Message | Message | `message` | نص طويل | إلزامي |  |  | يُكتب باليد (عدة أسطر) | تفاصيل التسجيل  |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Database Name، Type، Name، Level، Message
- **فلاتر جاهزة:** قاعدة البيانات، المستوى، النوع، تاريخ الإنشاء
- **تجميع حسب:** قاعدة البيانات، المستوى، النوع، تاريخ الإنشاء

<a id="s49"></a>

### 10.67 علاقات متعدد لمتعدد — ManyToMany Relations

- **المسار:** الإعدادات / تقني / هيكل قاعدة البيانات / علاقات متعدد لمتعدد
- **Path:** Settings / Technical / Database Structure / ManyToMany Relations
- **البيانات:** نموذج العلاقة (`ir.model.relation`، الجدول `ir_model_relation`)
- **عدد السجلات في نسخة الاختبار:** 265
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «نموذج العلاقة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): صلاحيات الوصول (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / هيكل قاعدة البيانات / النماذج؛ التطبيقات / التطبيقات / التطبيقات الرئيسية

![علاقات متعدد لمتعدد: قائمة السجلات](images/m49_1.jpg)

*الصورة: علاقات متعدد لمتعدد — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اسم العلاقة | عمود | نص قصير؛ PostgreSQL table name implementing a many2many relation. |
| 5 | التطبيق | عمود | اختيار سجل واحد من شاشة أخرى؛ من «التطبيق» (ir.module.module) |
| 6 | النموذج | عمود | اختيار سجل واحد من شاشة أخرى؛ من «النموذج» (ir.model) |

![علاقات متعدد لمتعدد: السجل](images/m49_2.jpg)

*الصورة: علاقات متعدد لمتعدد — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Relation Name | حقل | نص قصير، إلزامي؛ PostgreSQL table name implementing a many2many relation. |
| 2 | Module | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «التطبيق» (ir.module.module) |
| 3 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Relation Name | Relation Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   | PostgreSQL table name implementing a many2many relation. |
| Module | Module | `module` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «التطبيق» (ir.module.module) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Model | Model | `model` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Relation Name

<a id="s48"></a>

### 10.68 قيود النموذج — Model Constraints

- **المسار:** الإعدادات / تقني / هيكل قاعدة البيانات / قيود النموذج
- **Path:** Settings / Technical / Database Structure / Model Constraints
- **البيانات:** قيود النموذج (`ir.model.constraint`، الجدول `ir_model_constraint`)
- **عدد السجلات في نسخة الاختبار:** 3008
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «قيود النموذج».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): صلاحيات الوصول (عتح)
- **شاشات مرتبطة:** الإعدادات / تقني / هيكل قاعدة البيانات / النماذج؛ التطبيقات / التطبيقات / التطبيقات الرئيسية

![قيود النموذج: قائمة السجلات](images/m48_1.jpg)

*الصورة: قيود النموذج — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | نوع التقييد | عمود | نص قصير؛ Type of the constraint: `f` for a foreign key, `u` for other constraints. |
| 4 | التقييد | عمود | نص قصير؛ PostgreSQL constraint or foreign key name. |
| 5 | التطبيق | عمود | اختيار سجل واحد من شاشة أخرى؛ من «التطبيق» (ir.module.module) |
| 6 | النموذج | عمود | اختيار سجل واحد من شاشة أخرى؛ من «النموذج» (ir.model) |

![قيود النموذج: السجل](images/m48_2.jpg)

*الصورة: قيود النموذج — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Constraint Type | حقل | نص قصير، إلزامي؛ Type of the constraint: `f` for a foreign key, `u` for other constraints. |
| 2 | Constraint | حقل | نص قصير، إلزامي؛ PostgreSQL constraint or foreign key name. |
| 3 | Module | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «التطبيق» (ir.module.module) |
| 4 | Model | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «النموذج» (ir.model) |
| 5 | Message | حقل | نص قصير، اختياري؛ رسالة خطأ تظهر عندما يتم اختراق القيود. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Constraint Type | Constraint Type | `type` | نص قصير | إلزامي |  |  | يُكتب باليد |   | Type of the constraint: `f` for a foreign key, `u` for other constraints. |
| Constraint | Constraint | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   | PostgreSQL constraint or foreign key name. |
| Module | Module | `module` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «التطبيق» (ir.module.module) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Model | Model | `model` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «النموذج» (ir.model) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Message | Message | `message` | نص قصير | اختياري |  |  | يُكتب باليد |   | رسالة خطأ تظهر عندما يتم اختراق القيود. |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Model، Constraint، Message
- **فلاتر جاهزة:** التطبيق، النموذج، نوع التقييد
- **تجميع حسب:** التطبيق، النموذج، نوع التقييد

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `ir_model_constraint_module_name_uniq`: Constraints with the same name are unique per module.

<a id="s36"></a>

### 10.69 أدوات العرض — Views

- **المسار:** الإعدادات / تقني / واجهة المستخدم / أدوات العرض
- **Path:** Settings / Technical / User Interface / Views
- **البيانات:** أداة العرض (`ir.ui.view`، الجدول `ir_ui_view`)
- **عدد السجلات في نسخة الاختبار:** 1979
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** تتيح لك أدوات العرض تخصيص كل عرض من النظام. يمكنك إضافة حقول جديدة أو نقل الحقول أو إعادة تسميتها أو حذف الحقول التي لا تحتاجها.
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المجموعات؛ الإعدادات / تقني / هيكل قاعدة البيانات / النماذج؛ الإعدادات / تقني / واجهة المستخدم / أدوات العرض؛ الإعدادات / تقني / واجهة المستخدم / التسلسلات والمُعرّفات / مُعرفات خارجية

![أدوات العرض: قائمة السجلات](images/m36_1.jpg)

*الصورة: أدوات العرض — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | اسم واجهة العرض | عمود | نص قصير |
| 6 | نوع واجهة العرض | عمود | قائمة اختيارات ثابتة؛ الخيارات: القائمة، الاستمارة، الرسم البياني، محور، التقويم، كانبان، بحث، بطاقة، QWeb، التسلسل الهرمي، النشاط |
| 7 | النموذج | عمود | نص قصير |
| 8 | أداة العرض الموروثة | عمود | اختيار سجل واحد من شاشة أخرى؛ من «أداة العرض» (ir.ui.view) |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| View Name | View Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| View Type | View Type | `type` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: القائمة، الاستمارة، الرسم البياني، محور، التقويم، كانبان، بحث، بطاقة، QWeb، التسلسل الهرمي، النشاط | يُختار من القائمة المنسدلة |   |  |
| Model of the view | Model of the view | `model_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «النموذج» (ir.model)؛ يُحسب آلياً (_compute_model_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Sequence | Sequence | `priority` | رقم صحيح | إلزامي | 16 |  | يُكتب رقماً |   |  |
| Technical Usage | Technical Usage | `technical_usage` | قائمة اختيارات ثابتة | اختياري |  | الخيارات: Message Post Source | يُختار من القائمة المنسدلة |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   | ما إن كانت أداة العرض هذه موروثة، * إذا كانت قيمة هذه الخاصية صحيح، ستظهر الأداة دائمًا بنفس خصائص أداتها الأم * إذا كانت خطأ، فإن الأداة لا تظهر بخصائص أداتها الأم ولكن يمكن تفعيلها |
| Inherited View | Inherited View | `inherit_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «أداة العرض» (ir.ui.view) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| View inheritance mode | View inheritance mode | `mode` | قائمة اختيارات ثابتة | إلزامي | واجهة العرض الأساسية | الخيارات: واجهة العرض الأساسية، معاينة الامتداد | يُختار من القائمة المنسدلة |   | لا ينطبق إلا إذا كانت الواجهة ترث من أخرى (بحيث لا تكون القيمة inherit_id فارغة/خاطئة).   * إذا كانت ترث (إضافة) (وهي الحالة الافتراضية)، إذا طلب هذا العرض،  يتم البحث عن أقرب واجهة أساسية (من خلال المعرف inherit_id)، ويتم تطبيق كافة الواجهات التي ترث منها باس |
| Model Data | Model Data | `model_data_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «بيانات النموذج» (ir.model.data)؛ يُحسب آلياً (_compute_model_data_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| External ID | External ID | `xml_id` | نص قصير | اختياري |  | يُحسب آلياً (_compute_xml_id) ولا يُحفظ | لا يُدخل (للعرض فقط) |   | معرف طريقة العرض المحدد في ملف XML |
| Invalid Locators | Invalid Locators | `invalid_locators` | بيانات JSON | اختياري |  | يُحسب آلياً (_compute_invalid_locators) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Warning information | Warning information | `warning_info` | نص منسق | اختياري |  | يُحسب آلياً (_compute_warning_info) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Arch Blob | Arch Blob | `arch_db` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر) | أسلوب البناء  | يخزن هذا الحقل بناء العرض |
| بنية واجهة العرض | Base View Architecture | `arch_base` | نص طويل | إلزامي |  | يُحسب آلياً (_compute_arch_base) ولا يُحفظ | لا يُدخل (للعرض فقط) | أسلوب البناء  | هذا الحقل هو نفس حقل  `قوس` دون الترجمات |
| Groups | Groups | `group_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعات الوصول» (res.groups) | يُختار واحد أو أكثر من القائمة | صلاحيات الوصول  | إذا كان هذا الحقل فارغًا، ستُطبق واجهة العرض على كل المستخدمين. وإلا، ستُطبق فقط على المستخدمين المشتركين في هذه المجموعات. |
| Views which inherit from this one | Views which inherit from this one | `inherit_children_ids` | جدول أسطر تابعة | اختياري |  | من «أداة العرض» (ir.ui.view) | «إضافة سطر» داخل الجدول | أدوات العرض الموروثة  |  |
| Notes | Notes | `notes` | نص منسق | اختياري |  |  | يُكتب في محرر النصوص | Notes  |  |
| Model | Model | `model` | نص قصير | اختياري |  |  | يُكتب باليد، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
**أسطر «Views which inherit from this one»** (أداة العرض): View Name (نص قصير)، ID (رقم صحيح)، Sequence (رقم صحيح)، External ID (نص قصير)، Active (نعم / لا (مربع اختيار))

#### البحث والفلاتر

- **يُبحث في:** أداة العرض، Key، Model، Inherited View، View Type، Usage، بنية واجهة العرض
- **فلاتر جاهزة:** الاستمارة، القائمة، كانبان، بحث، QWeb، أسلوب البناء المحسّن، نشط، غير نشط، النموذج، النوع، يرث، Technical Usage
- **تجميع حسب:** النموذج، النوع، يرث، Technical Usage

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_000_inheritance` في `base/models/ir_ui_view.py`
- تحقق برمجي `_check_groups` في `base/models/ir_ui_view.py`
- قاعدة في قاعدة البيانات `ir_ui_view_inheritance_mode`: Invalid inheritance mode: if the mode is 'extension', the view must extend an other view
- قاعدة في قاعدة البيانات `ir_ui_view_qweb_required_key`: Invalid key: QWeb view should have a key
- قاعدة في قاعدة البيانات `ir_ui_view_model_type_inherit_id`: 

<a id="s73"></a>

### 10.70 التأهيلات — Onboardings

- **المسار:** الإعدادات / تقني / واجهة المستخدم / التأهيلات
- **Path:** Settings / Technical / User Interface / Onboardings
- **البيانات:** تهيئة المتقدمين (`onboarding.onboarding`، الجدول `onboarding_onboarding`)
- **عدد السجلات في نسخة الاختبار:** 2
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «تهيئة المتقدمين».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / واجهة المستخدم / خطوات التأهيل

![التأهيلات: قائمة السجلات](images/m73_1.jpg)

*الصورة: التأهيلات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | اسم عملية التمهيد | عمود | نص قصير |
| 6 | حالة الإنجاز | عمود | قائمة اختيارات ثابتة؛ يُحسب آلياً (_compute_current_progress) ولا يُحفظ؛ الخيارات: غير منتهي، انتهت للتو، منتهي |
| 7 | كانت اللوحة مغلقة؟ | عمود | نعم / لا (مربع اختيار)؛ يُحسب آلياً (_compute_current_progress) ولا يُحفظ |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Onboarding Progress | Onboarding Progress | `current_progress_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «onboarding.progress» (onboarding.progress)؛ يُحسب آلياً (_compute_current_progress) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط | تقدم التأهيل للسياق الحالي (الشركة). |
| Name of the onboarding | Name of the onboarding | `name` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| One word name | One word name | `route_name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Should be done per company? | Should be done per company? | `is_per_company` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_is_per_company) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Was panel closed? | Was panel closed? | `is_onboarding_closed` | نعم / لا (مربع اختيار) | اختياري |  | يُحسب آلياً (_compute_current_progress) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Onboarding steps | Onboarding steps | `step_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «خطة تمهيدية» (onboarding.onboarding.step) | يُختار واحد أو أكثر من القائمة | الخطوات  |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| قابلية ظهور Toggle | إجراء برمجي `action_toggle_visibility` | بحسب حالة السجل | لا | زر «قابلية ظهور Toggle»: ينفذ الإجراء `action_toggle_visibility` على «تهيئة المتقدمين». |  (`onboarding/models/onboarding_onboarding.py`) |

#### البحث والفلاتر

- **يُبحث في:** Name of the onboarding

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `onboarding_onboarding_route_name_uniq`: Onboarding alias must be unique.

<a id="s41"></a>

### 10.71 التسلسلات — Sequences

- **المسار:** الإعدادات / تقني / واجهة المستخدم / التسلسلات والمُعرّفات / التسلسلات
- **Path:** Settings / Technical / User Interface / Sequences & Identifiers / Sequences
- **البيانات:** تسلسل (`ir.sequence`، الجدول `ir_sequence`)
- **عدد السجلات في نسخة الاختبار:** 35
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «تسلسل».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)

![التسلسلات: قائمة السجلات](images/m41_1.jpg)

*الصورة: التسلسلات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | رمز التسلسل | عمود | نص قصير |
| 5 | الاسم | عمود | نص قصير |
| 6 | بادئة | عمود | نص قصير؛ القيمة السابقة لسجل للتسلسل |
| 7 | حجم التسلسل | عمود | رقم صحيح؛ يقوم النظام تلقائياً بإضافة بعض "0" يسار "العدد التالي" للحصول على المقاس المطلوب. |
| 8 | الرقم التالي | عمود | رقم صحيح؛ يُحسب آلياً (_get_number_next_actual) ولا يُحفظ؛ العدد التالي سيتم استخدامه. يمكن زيادة هذا العدد بشكل متكرر عندما تصبح القيمة المعروضة بالفعل قديمة |
| 9 | خطوة | عمود | رقم صحيح؛ ستتم زيادة الرقم التالي للتسلسل بهذا الرقم |
| 10 | التطبيق | عمود | قائمة اختيارات ثابتة؛ الخيارات: قياسي، لا توجد فجوة؛ عند تعيين رقم التسلسل لسجل ما، يضمن لك تنفيذ التسلسل 'بلا ثغرات' أن كل رقم تسلسل سابق قد تم تعيينه بالفعل. لن تتخطى عملية تطبيق التسلسل أي رقم تسلسل عند التعيين، ولكن يمكن أن تكون |

![التسلسلات: السجل](images/m41_2.jpg)

*الصورة: التسلسلات — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | تسلسل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 2 | Name | حقل | نص قصير، إلزامي |
| 3 | Implementation | حقل | قائمة اختيارات ثابتة، إلزامي؛ الخيارات: قياسي، لا توجد فجوة؛ عند تعيين رقم التسلسل لسجل ما، يضمن لك تنفيذ التسلسل 'بلا ثغرات' أن كل رقم تسلسل سابق قد تم تعيينه بالفعل. لن تتخطى عملية تطبيق التسلسل أي رقم تسلسل عند التعيين، ولكن يمكن أن تكون |
| 4 | Sequence Code | حقل | نص قصير، اختياري |
| 5 | نشط | حقل | نعم / لا (مربع اختيار)، اختياري |
| 6 | Prefix | حقل | نص قصير، اختياري؛ القيمة السابقة لسجل للتسلسل |
| 7 | استخدم المتتابعات لكل date_range | حقل | نعم / لا (مربع اختيار)، اختياري |
| 8 | Sequence Size | حقل | رقم صحيح، إلزامي؛ يقوم النظام تلقائياً بإضافة بعض "0" يسار "العدد التالي" للحصول على المقاس المطلوب. |
| 9 | Step | حقل | رقم صحيح، إلزامي؛ ستتم زيادة الرقم التالي للتسلسل بهذا الرقم |
| 10 | Actual Next Number | حقل | رقم صحيح، اختياري؛ يُحسب آلياً (_get_number_next_actual) ولا يُحفظ؛ العدد التالي سيتم استخدامه. يمكن زيادة هذا العدد بشكل متكرر عندما تصبح القيمة المعروضة بالفعل قديمة |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Implementation | Implementation | `implementation` | قائمة اختيارات ثابتة | إلزامي | قياسي | الخيارات: قياسي، لا توجد فجوة | يُختار من القائمة المنسدلة |   | عند تعيين رقم التسلسل لسجل ما، يضمن لك تنفيذ التسلسل 'بلا ثغرات' أن كل رقم تسلسل سابق قد تم تعيينه بالفعل. لن تتخطى عملية تطبيق التسلسل أي رقم تسلسل عند التعيين، ولكن يمكن أن تكون هناك ثغرات في التسلسل إذا تم حذف السجلات. نظام التنفيذ 'بلا ثغرات' أبطأ من النظا |
| Sequence Code | Sequence Code | `code` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Prefix | Prefix | `prefix` | نص قصير | اختياري |  |  | يُكتب باليد | تسلسل  | القيمة السابقة لسجل للتسلسل |
| Suffix | Suffix | `suffix` | نص قصير | اختياري |  |  | يُكتب باليد | تسلسل  | قيمة لاحقة من السجل للتسلسل |
| Use subsequences per date_range | Use subsequences per date_range | `use_date_range` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | تسلسل  |  |
| Sequence Size | Sequence Size | `padding` | رقم صحيح | إلزامي |  |  | يُكتب رقماً | تسلسل  | يقوم النظام تلقائياً بإضافة بعض "0" يسار "العدد التالي" للحصول على المقاس المطلوب. |
| Step | Step | `number_increment` | رقم صحيح | إلزامي | 1 |  | يُكتب رقماً | تسلسل  | ستتم زيادة الرقم التالي للتسلسل بهذا الرقم |
| الرقم التالي | Actual Next Number | `number_next_actual` | رقم صحيح | اختياري |  | يُحسب آلياً (_get_number_next_actual) ولا يُحفظ | لا يُدخل (للعرض فقط) | تسلسل يظهر بشرط | العدد التالي سيتم استخدامه. يمكن زيادة هذا العدد بشكل متكرر عندما تصبح القيمة المعروضة بالفعل قديمة |
| Subsequences | Subsequences | `date_range_ids` | جدول أسطر تابعة | اختياري |  | من «ir.sequence.date_range» (ir.sequence.date_range) | «إضافة سطر» داخل الجدول | تسلسل يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** تسلسل، Sequence Code
- **فلاتر جاهزة:** مؤرشف

<a id="s40"></a>

### 10.72 مُعرفات خارجية — External Identifiers

- **المسار:** الإعدادات / تقني / واجهة المستخدم / التسلسلات والمُعرّفات / مُعرفات خارجية
- **Path:** Settings / Technical / User Interface / Sequences & Identifiers / External Identifiers
- **البيانات:** بيانات النموذج (`ir.model.data`، الجدول `ir_model_data`)
- **عدد السجلات في نسخة الاختبار:** 29480
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «بيانات النموذج».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): صلاحيات الوصول (عتإح)

![مُعرفات خارجية: قائمة السجلات](images/m40_1.jpg)

*الصورة: مُعرفات خارجية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | المعرف الكامل | عمود | نص قصير؛ يُحسب آلياً (_compute_complete_name) ولا يُحفظ |
| 5 | اسم العرض | عمود | نص قصير؛ يُحسب آلياً (_compute_display_name) ولا يُحفظ |
| 6 | معرف السجل | عمود | مرجع؛ معرف السجل الهدف في قاعدة البيانات |

![مُعرفات خارجية: السجل](images/m40_2.jpg)

*الصورة: مُعرفات خارجية — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Complete ID | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_complete_name) ولا يُحفظ |
| 2 | Module | حقل | نص قصير، إلزامي |
| 3 | External Identifier | حقل | نص قصير، إلزامي؛ مفتاح/مُعرف خارجي يمكن استخدامه لتكامل البيانات مع أنظمة طرف خارجي |
| 4 | لا يمكن تحديثه | حقل | نعم / لا (مربع اختيار)، اختياري |
| 5 | Last Updated on | حقل | تاريخ ووقت، اختياري |
| 6 | Created on | حقل | تاريخ ووقت، اختياري |
| 7 | Display Name | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_display_name) ولا يُحفظ |
| 8 | Model Name | حقل | نص قصير، إلزامي |
| 9 | Record ID | حقل | مرجع، اختياري؛ معرف السجل الهدف في قاعدة البيانات |
| 10 | Reference | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_reference) ولا يُحفظ |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Complete ID | Complete ID | `complete_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_complete_name) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Module | Module | `module` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| External Identifier | External Identifier | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   | مفتاح/مُعرف خارجي يمكن استخدامه لتكامل البيانات مع أنظمة طرف خارجي |
| Non Updatable | Non Updatable | `noupdate` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Last Updated on | Last Updated on | `write_date` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |   |  |
| Created on | Created on | `create_date` | تاريخ ووقت | اختياري |  |  | من التقويم والساعة |   |  |
| Display Name | Display Name | `display_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_display_name) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Model Name | Model Name | `model` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Record ID | Record ID | `res_id` | مرجع | اختياري |  |  |  |   | معرف السجل الهدف في قاعدة البيانات |
| السجل | Reference | `reference` | نص قصير | اختياري |  | يُحسب آلياً (_compute_reference) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** مُعرف خارجي، Module، Model Name، Record ID، Non Updatable
- **فلاتر جاهزة:** قابل للتحديث، التطبيق، النموذج
- **تجميع حسب:** التطبيق، النموذج

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `ir_model_data_name_nospaces`: External IDs cannot contain spaces
- قاعدة في قاعدة البيانات `ir_model_data_module_name_uniq_index`: 
- قاعدة في قاعدة البيانات `ir_model_data_model_res_id_index`: 

<a id="s38"></a>

### 10.73 التصفية التي يحددها المستخدم — User-defined Filters

- **المسار:** الإعدادات / تقني / واجهة المستخدم / التصفية التي يحددها المستخدم
- **Path:** Settings / Technical / User Interface / User-defined Filters
- **البيانات:** تصفية (`ir.filters`، الجدول `ir_filters`)
- **عدد السجلات في نسخة الاختبار:** 9
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «تصفية».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / الجميع (عتإح)؛ الدور / مستخدم بصلاحيات محدودة (عتإح)؛ صلاحيات الوصول (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / الإجراءات / الإجراءات

![التصفية التي يحددها المستخدم: قائمة السجلات](images/m38_1.jpg)

*الصورة: التصفية التي يحددها المستخدم — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | اسم التصفية | عمود | نص قصير |
| 5 | النموذج | عمود | قائمة اختيارات ثابتة؛ الخيارات: A-NZ BIS Billing 3.0، API الوصف الرئيسي، Advance installment on a payslip، Approval، Audit rule، BIS3 DE (XRechnung)، Base Label Report، Base helpers for UBL، Bus Mixin، Calendar Event Archive Or Unlink Wizard، Calendar Event Multi Archive Or Unlink Wizard، Calendar U |
| 6 | المستخدمون | عمود | اختيار عدة سجلات (وسوم)؛ من «المستخدم» (res.users)؛ المستخدمون الذين تتم مشاركة الفلتر معهم. إذا كان فارغاً، تتم مشاركة الفلتر مع كافة المستخدمين. |
| 7 | التصفية الافتراضي | عمود | نعم / لا (مربع اختيار) |
| 8 | إجراء | عمود | اختيار سجل واحد من شاشة أخرى؛ من «إجراء» (ir.actions.actions)؛ إجراء القائمة الذي يُطبق عليه التصفية هذا. إذا تُرك هذا الحقل خالياً، يُطبق التصفية على كافة قوائم النموذج. |

![التصفية التي يحددها المستخدم: السجل](images/m38_2.jpg)

*الصورة: التصفية التي يحددها المستخدم — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | Filter Name | حقل | نص قصير، إلزامي |
| 2 | Users | حقل | اختيار عدة سجلات (وسوم)، اختياري؛ من «المستخدم» (res.users)؛ المستخدمون الذين تتم مشاركة الفلتر معهم. إذا كان فارغاً، تتم مشاركة الفلتر مع كافة المستخدمين. |
| 3 | التصفية الافتراضي | حقل | نعم / لا (مربع اختيار)، اختياري |
| 4 | Domain | حقل | نص طويل، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Model | Model | `model_id` | قائمة اختيارات ثابتة | إلزامي |  | الخيارات: A-NZ BIS Billing 3.0، API الوصف الرئيسي، Advance installment on a payslip، Approval، Audit rule، BIS3 DE (XRechnung)، Base Label Report، Base helpers  | يُختار من القائمة المنسدلة |  يظهر بشرط |  |
| Filter Name | Filter Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| مشترك مع | Users | `user_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «المستخدم» (res.users) | يُختار واحد أو أكثر من القائمة |   | المستخدمون الذين تتم مشاركة الفلتر معهم. إذا كان فارغاً، تتم مشاركة الفلتر مع كافة المستخدمين. |
| Default Filter | Default Filter | `is_default` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Action | Action | `action_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «إجراء» (ir.actions.actions) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط | إجراء القائمة الذي يُطبق عليه التصفية هذا. إذا تُرك هذا الحقل خالياً، يُطبق التصفية على كافة قوائم النموذج. |
| Domain | Domain | `domain` | نص طويل | إلزامي | [] |  | يُكتب باليد (عدة أسطر) |   |  |
| Context | Context | `context` | نص طويل | إلزامي | {} |  | يُكتب باليد (عدة أسطر) |  يظهر بشرط |  |
| Sort | Sort | `sort` | نص قصير | إلزامي | [] |  | يُكتب باليد |  يظهر بشرط |  |
| Active | Active | `active` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** اسم التصفية، Model، Users
- **فلاتر جاهزة:** شامل، مرشحاتي، مؤرشف، المستخدم، النموذج
- **تجميع حسب:** المستخدم، النموذج

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `_check_sort` في `base/models/ir_filters.py`
- قاعدة في قاعدة البيانات `ir_filters_get_filters_index`: 
- قاعدة في قاعدة البيانات `ir_filters_check_res_id_only_when_embedded_action`: Constraint to ensure that the embedded_parent_res_id is only defined when a top_action_id is defined.
- قاعدة في قاعدة البيانات `ir_filters_check_sort_json`: Invalid sort definition

<a id="s69"></a>

### 10.74 الجولات — Tours

- **المسار:** الإعدادات / تقني / واجهة المستخدم / الجولات
- **Path:** Settings / Technical / User Interface / Tours
- **البيانات:** الجولة (`web_tour.tour`، الجدول `web_tour_tour`)
- **عدد السجلات في نسخة الاختبار:** 5
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «الجولة».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)

![الجولات: قائمة السجلات](images/m69_1.jpg)

*الصورة: الجولات — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | السجل | زر |  |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | الاسم | عمود | نص قصير |
| 6 | رابط البداية | عمود | نص قصير |
| 7 | مُخصص | عمود | نعم / لا (مربع اختيار) |
| 8 | Name | عمود | نص قصير |

![الجولات: السجل](images/m69_2.jpg)

*الصورة: الجولات — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | تهيئة المتقدمين | زر |  |
| 2 | اختبار | زر |  |
| 3 | Name | حقل | نص قصير، إلزامي |
| 4 | Sequence | حقل | رقم صحيح، اختياري |
| 5 | Starting URL | حقل | نص قصير، اختياري |
| 6 | مُخصص | حقل | نعم / لا (مربع اختيار)، اختياري |
| 7 | Sharing URL | حقل | نص قصير، اختياري؛ يُحسب آلياً (_compute_sharing_url) ولا يُحفظ |
| 8 | Rainbow Man Message | حقل | نص منسق، اختياري |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Name | Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Sequence | Sequence | `sequence` | رقم صحيح | اختياري | 1000 |  | يُكتب رقماً |   |  |
| Starting URL | Starting URL | `url` | نص قصير | اختياري | /odoo |  | يُكتب باليد |   |  |
| Custom | Custom | `custom` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |   |  |
| Sharing URL | Sharing URL | `sharing_url` | نص قصير | اختياري |  | يُحسب آلياً (_compute_sharing_url) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Step | Step | `step_ids` | جدول أسطر تابعة | اختياري |  | من «web_tour.tour.step» (web_tour.tour.step) | «إضافة سطر» داخل الجدول | الخطوات  |  |
| Rainbow Man Message | Rainbow Man Message | `rainbow_man_message` | نص منسق | اختياري | <span><b>Good job!</b> You went through all steps of this to |  | يُكتب في محرر النصوص |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** Name

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `web_tour_tour_uniq_name`: A tour already exists with this name . Tour's name must be unique!

<a id="s74"></a>

### 10.75 خطوات التأهيل — Onboardings Steps

- **المسار:** الإعدادات / تقني / واجهة المستخدم / خطوات التأهيل
- **Path:** Settings / Technical / User Interface / Onboardings Steps
- **البيانات:** خطة تمهيدية (`onboarding.onboarding.step`، الجدول `onboarding_onboarding_step`)
- **عدد السجلات في نسخة الاختبار:** 5
- **طرق العرض:** list,form
- **الهدف:** عرض وإدارة سجلات «خطة تمهيدية».
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / تقني / واجهة المستخدم / التأهيلات

![خطوات التأهيل: قائمة السجلات](images/m74_1.jpg)

*الصورة: خطوات التأهيل — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | اللقب | عمود | نص قصير |
| 6 | حالة الإنجاز | عمود | قائمة اختيارات ثابتة؛ يُحسب آلياً (_compute_current_progress) ولا يُحفظ؛ الخيارات: غير منتهي، انتهت للتو، منتهي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Title | Title | `title` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Completion State | Completion State | `current_step_state` | قائمة اختيارات ثابتة | اختياري |  | يُحسب آلياً (_compute_current_progress) ولا يُحفظ؛ الخيارات: غير منتهي، انتهت للتو، منتهي | لا يُدخل (للعرض فقط) |   |  |
| Opening action | Opening action | `panel_step_open_action_name` | نص قصير | اختياري |  |  | يُكتب باليد |   | اسم إجراء نموذج خطوة التأهيل لتنفيذها عند فتح الخطوة، مثال: action_open_onboarding_1_step_1 |
| Is per company | Is per company | `is_per_company` | نعم / لا (مربع اختيار) | اختياري | True |  | ضغطة على المربع |   |  |
| Onboardings | Onboardings | `onboarding_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «تهيئة المتقدمين» (onboarding.onboarding) | يُختار واحد أو أكثر من القائمة | التأهيلات  |  |
| Description | Description | `description` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Button text | Button text | `button_text` | نص قصير | إلزامي | فلنقم بذلك |  | يُكتب باليد |   | النص على زر اللوحة لبدء هذه الخطوة |
| Text to show when step is completed | Text to show when step is completed | `done_text` | نص قصير | اختياري | تم اكتمال الخطوة! |  | يُكتب باليد |   |  |
| Material Symbols Icon when completed | Material Symbols Icon when completed | `done_icon` | نص قصير | اختياري | star |  | يُكتب باليد |   |  |
| Step Image Filename | Step Image Filename | `step_image_filename` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط |  |
| Step Image | Step Image | `step_image` | ملف أو صورة | اختياري |  |  | رفع ملف |   |  |
| Alt Text for the Step Image | Alt Text for the Step Image | `step_image_alt` | نص قصير | اختياري | Onboarding Step Image |  | يُكتب باليد |   | إظهار عندما لا يكون من الممكن تحميل الصورة |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| قابلية ظهور Toggle | إجراء برمجي `action_toggle_visibility` | دائماً | لا | زر «قابلية ظهور Toggle»: ينفذ الإجراء `action_toggle_visibility` على «خطة تمهيدية». |  |

#### البحث والفلاتر

- **يُبحث في:** Title

#### التحققات ورسائل الخطأ المحتملة

- تحقق برمجي `check_step_on_onboarding_has_action` في `onboarding/models/onboarding_onboarding_step.py`

<a id="s37"></a>

### 10.76 طرق العرض المخصصة — Customized Views

- **المسار:** الإعدادات / تقني / واجهة المستخدم / طرق العرض المخصصة
- **Path:** Settings / Technical / User Interface / Customized Views
- **البيانات:** طريقة عرض مخصصة (`ir.ui.view.custom`، الجدول `ir_ui_view_custom`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** إنشاء طريقة عرض مخصصة  تستخدم طرق العرض المخصصة عندما يقوم المستخدم بإعادة ترتيب محتويات لوحات البيانات الخاصة به (أثناء استخدام عميل الويب)
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)؛ قيد على كل المستخدمين: السجلات التي تحقق `[('user_id','=',user.id)]` فقط
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / واجهة المستخدم / أدوات العرض

![طرق العرض المخصصة: قائمة السجلات](images/m37_1.jpg)

*الصورة: طرق العرض المخصصة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | المستخدم | عمود | اختيار سجل واحد من شاشة أخرى؛ من «المستخدم» (res.users) |
| 5 | طريقة العرض الأصلية | عمود | اختيار سجل واحد من شاشة أخرى؛ من «أداة العرض» (ir.ui.view) |

![طرق العرض المخصصة: سجل جديد (لم يُحفظ)](images/m37_2.jpg)

*الصورة: طرق العرض المخصصة — سجل جديد (لم يُحفظ)*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | المستخدم | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «المستخدم» (res.users) |
| 4 | طريقة العرض الأصلية | حقل | اختيار سجل واحد من شاشة أخرى، إلزامي؛ من «أداة العرض» (ir.ui.view) |
| 5 | View Architecture | حقل | نص طويل، إلزامي |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| User | User | `user_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «المستخدم» (res.users) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| Original View | Original View | `ref_id` | اختيار سجل واحد من شاشة أخرى | إلزامي |  | من «أداة العرض» (ir.ui.view) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |   |  |
| View Architecture | View Architecture | `arch` | نص طويل | إلزامي |  |  | يُكتب باليد (عدة أسطر) |   |  |

<!--/detail-->
#### البحث والفلاتر

- **يُبحث في:** User، Original View

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `ir_ui_view_custom_user_id_ref_id`: 

<a id="s35"></a>

### 10.77 عناصر القائمة — Menu Items

- **المسار:** الإعدادات / تقني / واجهة المستخدم / عناصر القائمة
- **Path:** Settings / Technical / User Interface / Menu Items
- **البيانات:** القائمة (`ir.ui.menu`، الجدول `ir_ui_menu`)
- **عدد السجلات في نسخة الاختبار:** 452
- **طرق العرض:** list,form
- **الهدف (من نص المساعدة في الشاشة):** قم بإدارة وتخصيص العناصر المتوفرة والمعروضة في قائمة نظام النظام الخاصة بك. بإمكانك حذف عنصر عن طريق الضغط على المربع في بداية كل سطر ثم حذفه من خلال الزر الذي يظهر. يمكن إسناد العناصر إلى مجموعات محددة لجعلها متاحة لبعض المستخدمين ضمن النظام.
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)
- **شاشات مرتبطة:** الإعدادات / المستخدمون والشركات / المجموعات؛ الإعدادات / تقني / واجهة المستخدم / عناصر القائمة

![عناصر القائمة: قائمة السجلات](images/m35_1.jpg)

*الصورة: عناصر القائمة — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | جديد | زر | «جديد»: يفتح سجلاً جديداً فارغاً. |
| 2 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 3 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 4 | Sequence | عمود | رقم صحيح |
| 5 | القائمة | عمود | نص قصير؛ يُحسب آلياً (_compute_complete_name) ولا يُحفظ |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Menu | Menu | `name` | نص قصير | إلزامي |  |  | يُكتب باليد |   |  |
| Parent Menu | Parent Menu | `parent_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «القائمة» (ir.ui.menu) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») |  يظهر بشرط |  |
| Sequence | Sequence | `sequence` | رقم صحيح | اختياري | 10 |  | يُكتب رقماً |  يظهر بشرط |  |
| الظهور | Groups | `group_ids` | اختيار عدة سجلات (وسوم) | اختياري |  | من «مجموعات الوصول» (res.groups) | يُختار واحد أو أكثر من القائمة |   | إذا كانت لديك مجموعات، ستعتمد إمكانية رؤية هذه القائمة على هذه المجموعات. إذا كان هذا الحقل فارغاً، سيقوم النظام باحتساب مدى الظهور بناءً على صلاحية القراءة للكائن ذو الصلة. |
| Full Path | Full Path | `complete_name` | نص قصير | اختياري |  | يُحسب آلياً (_compute_complete_name) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Action | Action | `action` | مرجع لسجل | اختياري |  |  |  |   |  |
| Web Icon File | Web Icon File | `web_icon` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Web Icon Image | Web Icon Image | `web_icon_data` | ملف أو صورة | اختياري |  |  | رفع ملف |   |  |
| Child IDs | Child IDs | `child_id` | جدول أسطر تابعة | اختياري |  | من «القائمة» (ir.ui.menu) | «إضافة سطر» داخل الجدول | القوائم الفرعية  |  |

<!--/detail-->
**أسطر «Child IDs»** (القائمة): Sequence (رقم صحيح)، القائمة (نص قصير)

#### البحث والفلاتر

- **يُبحث في:** القائمة، Parent Menu
- **فلاتر جاهزة:** مؤرشف


## الإعدادات / لوحة المطور

<a id="s423"></a>

### 10.78 لوحة المطور

- **المسار:** الإعدادات / لوحة المطور
- **Path:** Settings / لوحة المطور
- **البيانات:** لوحة المطور (`gs.dev.panel`، الجدول `gs_dev_panel`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «لوحة المطور».
- **من يرى الشاشة في القائمة:** المنصب / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإح)

![لوحة المطور: السجل](images/m423_1.jpg)

*الصورة: لوحة المطور — السجل*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | الحفظ يدوياً | زر | «حفظ»: يحفظ السجل. |
| 2 | إلغاء كافة التغييرات | زر | «تجاهل»: يلغي التعديلات غير المحفوظة. |
| 3 | الشاشات | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 4 | الفواتير والتقارير | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 5 | وضع المطور الكامل | تبويب | تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت). |
| 6 | الشاشات المعدّلة | حقل | رقم صحيح، اختياري؛ يُحسب آلياً (_compute_counts) ولا يُحفظ |
| 7 | الحقول المضافة | حقل | رقم صحيح، اختياري؛ يُحسب آلياً (_compute_counts) ولا يُحفظ |
| 8 | تعديل شاشة جديدة | زر | يبدأ تعديل شاشة جديدة. |
| 9 | الشاشات المعدّلة | زر | يفتح تعديل الشاشات. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| الشاشات المعدّلة |  | `screen_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_counts) ولا يُحفظ | لا يُدخل (للعرض فقط) | الشاشات  |  |
| الحقول المضافة |  | `field_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_counts) ولا يُحفظ | لا يُدخل (للعرض فقط) | الشاشات  |  |
| تصاميم فواتير الكاشير |  | `design_count` | رقم صحيح | اختياري |  | يُحسب آلياً (_compute_counts) ولا يُحفظ | لا يُدخل (للعرض فقط) | الفواتير والتقارير / فاتورة الكاشير الحرارية  |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| تعديل شاشة جديدة | إجراء برمجي `action_new_screen` | دائماً | لا | يبدأ تعديل شاشة جديدة. |  (`gs_devpanel/models/dev_panel.py`) |
| الشاشات المعدّلة | إجراء برمجي `action_screens` | دائماً | لا | يفتح تعديل الشاشات. |  (`gs_devpanel/models/dev_panel.py`) |
| تصميم فواتير الكاشير (كامل ومختصر) | إجراء برمجي `action_receipts` | دائماً | لا | يفتح تصميم فواتير الكاشير. |  (`gs_devpanel/models/dev_panel.py`) |
| شكل الترويسة: الشعار، الألوان، الخط | إجراء برمجي `action_document_layout` | دائماً | لا | يفتح إعداد ترويسة مستندات A4 (الشعار والألوان والخط). |  (`gs_devpanel/models/dev_panel.py`) |
| التقارير المطبوعة | إجراء برمجي `action_reports` | دائماً | لا | يفتح قوالب الطباعة. |  (`gs_devpanel/models/dev_panel.py`) |
| تفعيل وضع المطور | إجراء برمجي `action_debug` | دائماً | لا | يشغل وضع المطور الكامل. |  (`gs_devpanel/models/dev_panel.py`) |
| إيقاف وضع المطور | إجراء برمجي `action_debug_off` | دائماً | لا | يوقف وضع المطور. |  (`gs_devpanel/models/dev_panel.py`) |
| الشاشات (XML) | إجراء برمجي `action_views` | دائماً | لا | يفتح الشاشات (Views) في وضع المطور. |  (`gs_devpanel/models/dev_panel.py`) |
| قوالب الطباعة (QWeb) | إجراء برمجي `action_qweb` | دائماً | لا | يفتح قوالب QWeb. |  (`gs_devpanel/models/dev_panel.py`) |
| الحقول المضافة | إجراء برمجي `action_fields` | دائماً | لا | يفتح الحقول في وضع المطور. |  (`gs_devpanel/models/dev_panel.py`) |

#### البحث والفلاتر

- **يُبحث في:** ID


## التطبيقات / استيراد تطبيق

<a id="s67"></a>

### 10.79 استيراد تطبيق — Import Module

- **المسار:** التطبيقات / استيراد تطبيق
- **Path:** Apps / Import Module
- **البيانات:** استيراد تطبيق (`base.import.module`، الجدول `base_import_module`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «استيراد تطبيق».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإ)

![استيراد تطبيق: السجل](images/m67_1.jpg)

*الصورة: استيراد تطبيق — السجل*

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Status | Status | `state` | قائمة اختيارات ثابتة | اختياري | إطلاق | الخيارات: إطلاق، تم | يُختار من القائمة المنسدلة |  يظهر بشرط |  |
| Modules Dependencies | Modules Dependencies | `modules_dependencies` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر)، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| ملف التطبيق (.zip) | Module .ZIP file | `module_file` | ملف أو صورة | إلزامي |  |  | رفع ملف |  يظهر بشرط |  |
| Force init | Force init | `force` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |  يظهر بشرط | فرض وضع الإطلاق حتى لو كان مثبتاً. (سوف يقوم بتحديث السجلات التي تحمل وسم 'noupdate=1') |
| تحميل البيانات التجريبية | Import demo data of module | `with_demo` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع |   |  |
| Import Message | Import Message | `import_message` | نص طويل | اختياري |  |  | يُكتب باليد (عدة أسطر)، وللقراءة فقط في بعض الحالات |   |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| تثبيت | إجراء برمجي `import_module` | دائماً | لا | زر «تثبيت»: يستورد. |  (`base_import_module/models/base_import_module.py`) |
| إغلاق |  `` | دائماً | لا | زر «إغلاق»: ينفذ الإجراء `None` على «استيراد تطبيق». |  |

#### حالات السجل

إطلاق ← تم

#### البحث والفلاتر

- **يُبحث في:** ID


## التطبيقات / التطبيقات

<a id="s3"></a>

### 10.80 التطبيقات الرئيسية — Main Apps

- **المسار:** التطبيقات / التطبيقات / التطبيقات الرئيسية
- **Path:** Apps / Apps / Main Apps
- **البيانات:** التطبيق (`ir.module.module`، الجدول `ir_module_module`)
- **عدد السجلات في نسخة الاختبار:** 756
- **طرق العرض:** kanban,list,form
- **الهدف (من نص المساعدة في الشاشة):** لم يتم العثور على تطبيق!                                  عليك تجربة معايير بحث أخرى.
- **تعرض فقط:** السجلات التي تحقق الشرط `[("to_buy", "=", False)]`
- **من يرى الشاشة في القائمة:** كل من له حق قراءة بياناتها
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): الدور / مستخدم بصلاحيات محدودة (ع)؛ المنصب / المدير (عتإح)

![التطبيقات الرئيسية: قائمة السجلات](images/m3_1.jpg)

*الصورة: التطبيقات الرئيسية — قائمة السجلات*

| رقم | العنصر | النوع | الشرح |
|---|---|---|---|
| 1 | بحث | بحث | مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه. |
| 2 | الفلاتر والتجميع | بحث | يفتح الفلاتر والتجميع والمفضلة. |
| 3 | بطاقة سجل | بطاقة | بطاقة سجل: الضغط عليها يفتح السجل. |

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Icon | Icon | `icon_image` | ملف أو صورة | اختياري |  | يُحسب آلياً (_get_icon_image) ولا يُحفظ | لا يُدخل (للعرض فقط) |   |  |
| Module Name | Module Name | `shortdesc` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Summary | Summary | `summary` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط |  |
| Author | Author | `author` | نص قصير | اختياري |  |  | يُكتب باليد |   |  |
| Website | Website | `website` | نص قصير | اختياري |  |  | يُكتب باليد |  يظهر بشرط |  |
| Category | Category | `category_id` | اختيار سجل واحد من شاشة أخرى | اختياري |  | من «ir.module.category» (ir.module.category) | يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء») | معلومات  |  |
| Technical Name | Technical Name | `name` | نص قصير | إلزامي |  |  | يُكتب باليد | معلومات  |  |
| License | License | `license` | قائمة اختيارات ثابتة | اختياري | LGPL الإصدار 3 | الخيارات: GPL الإصدار 2، GPL-2 أو أحدث، GPL الإصدار 3، GPL-3 أو أحدث، رخصة Affero GPL-3، LGPL الإصدار 3، رخصة OSI معتمدة أخرى، رخصة إصدار أودو للمؤسسات V1.0، رخ | يُختار من القائمة المنسدلة | معلومات  |  |
| Latest Version | Latest Version | `installed_version` | نص قصير | اختياري |  | يُحسب آلياً (_get_latest_version) ولا يُحفظ | لا يُدخل (للعرض فقط) | معلومات  |  |
| Extra lines of Code | Extra lines of Code | `total_lines_of_code` | رقم صحيح | اختياري |  |  | يُكتب رقماً | معلومات يظهر بشرط | Number of lines of code that may be billed under an Enterprise subscription. For exact pricing details, please contact your account manager or visit odoo.com/pricing. |
| Demo Data | Demo Data | `demo` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | البيانات التقنية  |  |
| Application | Application | `application` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع | البيانات التقنية  |  |
| Status | Status | `state` | قائمة اختيارات ثابتة | اختياري | يمكن إلغاء تثبيته | الخيارات: يمكن إلغاء تثبيته، غير مثبت، تم التثبيت، بانتظار الترقية، بانتظار الإزالة، بانتظار التثبيت | يُختار من القائمة المنسدلة | البيانات التقنية  |  |
| Dependencies | Dependencies | `dependencies_id` | جدول أسطر تابعة | اختياري |  | من «ir.module.module.dependency» (ir.module.module.dependency) | «إضافة سطر» داخل الجدول | البيانات التقنية / التبعيات  |  |
| Exclusions | Exclusions | `exclusion_ids` | جدول أسطر تابعة | اختياري |  | من «ir.module.module.exclusion» (ir.module.module.exclusion) | «إضافة سطر» داخل الجدول | البيانات التقنية / الاستثناءات  |  |
| Menus | Menus | `menus_by_module` | نص طويل | اختياري |  | يُحسب آلياً (_get_views) ويُحفظ | لا يُدخل (للعرض فقط) | الخصائص المثبتة  |  |
| Views | Views | `views_by_module` | نص طويل | اختياري |  | يُحسب آلياً (_get_views) ويُحفظ | لا يُدخل (للعرض فقط) | الخصائص المثبتة  |  |
| Reports | Reports | `reports_by_module` | نص طويل | اختياري |  | يُحسب آلياً (_get_views) ويُحفظ | لا يُدخل (للعرض فقط) | الخصائص المثبتة  |  |
| Description HTML | Description HTML | `description_html` | نص منسق | اختياري |  | يُحسب آلياً (_get_desc) ولا يُحفظ | لا يُدخل (للعرض فقط) |  يظهر بشرط |  |
| Odoo Enterprise Module | Odoo Enterprise Module | `to_buy` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Module Type | Module Type | `module_type` | قائمة اختيارات ثابتة | اختياري | التطبيقات الرسمية | الخيارات: التطبيقات الرسمية، مجالات العمل | يُختار من القائمة المنسدلة، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Imported Module | Imported Module | `imported` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |
| Contains In-App Purchases | Contains In-App Purchases | `iap_paid_service` | نعم / لا (مربع اختيار) | اختياري |  |  | ضغطة على المربع، وللقراءة فقط في بعض الحالات |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| تفعيل | إجراء برمجي `button_immediate_install` | بحسب حالة السجل | لا | زر «تفعيل»: ينفذ الإجراء `button_immediate_install` على «التطبيق». | Installs the selected module(s) immediately and fully, returns the next res.config action to execute  :returns: next res.config item to execute :rtype: dict[str, object] (`base/models/ir_module.py`) |
| تفعيل | إجراء برمجي `button_immediate_install_app` | بحسب حالة السجل | لا | زر «تفعيل»: ينفذ الإجراء `button_immediate_install_app` على «التطبيق». |  (`base_import_module/models/ir_module.py`) |
| ترقية | إجراء برمجي `button_immediate_install_app` | بحسب حالة السجل | لا | زر «ترقية»: ينفذ الإجراء `button_immediate_install_app` على «التطبيق». |  (`base_import_module/models/ir_module.py`) |
| ترقية | إجراء برمجي `button_immediate_upgrade` | بحسب حالة السجل | لا | زر «ترقية»: ينفذ الإجراء `button_immediate_upgrade` على «التطبيق». | Upgrade the selected module(s) immediately and fully, return the next res.config action to execute (`base/models/ir_module.py`) |
| إلغاء التثبيت | إجراء برمجي `button_uninstall_wizard` | بحسب حالة السجل | لا | زر «إلغاء التثبيت»: ينفذ الإجراء `button_uninstall_wizard` على «التطبيق». | Launch the wizard to uninstall the given module. (`base/models/ir_module.py`) |
| جاري الإزالة |  `` | بحسب حالة السجل | لا | زر «جاري الإزالة»: ينفذ الإجراء `None` على «التطبيق». |  |
| جاري الترقية |  `` | بحسب حالة السجل | لا | زر «جاري الترقية»: ينفذ الإجراء `None` على «التطبيق». |  |
| جاري التثبيت |  `` | بحسب حالة السجل | لا | زر «جاري التثبيت»: ينفذ الإجراء `None` على «التطبيق». |  |

#### حالات السجل

يمكن إلغاء تثبيته ← غير مثبت ← تم التثبيت ← بانتظار الترقية ← بانتظار الإزالة ← بانتظار التثبيت

#### البحث والفلاتر

- **يُبحث في:** التطبيق، Category، التطبيقات، الفئات
- **فلاتر جاهزة:** التطبيقات، إضافي، تم التثبيت، غير مثبت، الكاتب، الفئة، الحالة
- **تجميع حسب:** الكاتب، الفئة، الحالة

#### التحققات ورسائل الخطأ المحتملة

- قاعدة في قاعدة البيانات `ir_module_module_name_uniq`: The name of the module must be unique!


## التطبيقات / تحديث قائمة التطبيقات

<a id="s7"></a>

### 10.81 تحديث قائمة التطبيقات — Update Apps List

- **المسار:** التطبيقات / تحديث قائمة التطبيقات
- **Path:** Apps / Update Apps List
- **البيانات:** تحديث التطبيق (`base.module.update`، الجدول `base_module_update`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «تحديث التطبيق».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإ)

![تحديث قائمة التطبيقات: السجل](images/m7_1.jpg)

*الصورة: تحديث قائمة التطبيقات — السجل*

<!--detail-->
#### حقول الشاشة

| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |
|---|---|---|---|---|---|---|---|---|---|
| Number of modules updated | Number of modules updated | `updated` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   |  |
| Number of modules added | Number of modules added | `added` | رقم صحيح | اختياري |  |  | يُكتب رقماً |   |  |
| Status | Status | `state` | قائمة اختيارات ثابتة | اختياري | إطلاق | الخيارات: إطلاق، تم | يُختار من القائمة المنسدلة |  يظهر بشرط |  |

<!--/detail-->
#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| تحديث | إجراء برمجي `update_module` | دائماً | لا | زر «تحديث»: ينفذ الإجراء `update_module` على «تحديث التطبيق». |  (`base/wizard/base_module_update.py`) |
| فتح التطبيقات | إجراء برمجي `action_module_open` | دائماً | لا | زر «فتح التطبيقات»: يفتح شاشة مرتبطة. |  (`base/wizard/base_module_update.py`) |
| إغلاق |  `` | دائماً | لا | زر «إغلاق»: ينفذ الإجراء `None` على «تحديث التطبيق». |  |

#### حالات السجل

إطلاق ← تم

#### البحث والفلاتر

- **يُبحث في:** ID


## التطبيقات / تطبيق عمليات الترقية المجدولة

<a id="s8"></a>

### 10.82 تطبيق عمليات الترقية المجدولة — Apply Schedule Upgrades

- **المسار:** التطبيقات / تطبيق عمليات الترقية المجدولة
- **Path:** Apps / Apply Schedule Upgrades
- **البيانات:** ترقية التطبيق (`base.module.upgrade`، الجدول `base_module_upgrade`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «ترقية التطبيق».
- **من يرى الشاشة في القائمة:** الخصائص التقنية
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإ)

![تطبيق عمليات الترقية المجدولة: السجل](images/m8_1.jpg)

*الصورة: تطبيق عمليات الترقية المجدولة — السجل*

#### الأزرار والإجراءات

| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |
|---|---|---|---|---|---|
| Start Configuration | إجراء برمجي `config` | دائماً | لا | زر «Start Configuration»: ينفذ الإجراء `config` على «ترقية التطبيق». |  (`base/wizard/base_module_upgrade.py`) |
| Close |  `` | دائماً | لا | زر «Close»: ينفذ الإجراء `None` على «ترقية التطبيق». |  |

#### البحث والفلاتر

- **يُبحث في:** ID


## التقويم / التهيئة

<a id="s128"></a>

### 10.83 الإعدادات — Settings

- **المسار:** التقويم / التهيئة / الإعدادات
- **Path:** Calendar / Configuration / Settings
- **البيانات:** تهيئة الإعدادات (`res.config.settings`، الجدول `res_config_settings`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «تهيئة الإعدادات».
- **من يرى الشاشة في القائمة:** المنصب / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإ)
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإعدادات / الترجمات / اللغات؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / البريد الإلكتروني / رسائل البريد الإلكتروني الموجزة؛ الإعدادات / تقني / البريد الإلكتروني / نطاقات الألقاب؛ الإعدادات / تقني / المورد / جداول الدوام؛ الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / قوالب الرسائل النصية القصيرة؛ الإعدادات / تقني / هيكل قاعدة البيانات / المرفقات؛ الإعدادات / تقني / واجهة المستخدم / أدوات العرض

![الإعدادات: السجل](images/m128_1.jpg)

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


## نقطة البيع / التهيئة

<a id="s319"></a>

### 10.84 الإعدادات — Settings

- **المسار:** نقطة البيع / التهيئة / الإعدادات
- **Path:** Point of Sale / Configuration / Settings
- **البيانات:** تهيئة الإعدادات (`res.config.settings`، الجدول `res_config_settings`)
- **عدد السجلات في نسخة الاختبار:** 0
- **طرق العرض:** form
- **الهدف:** عرض وإدارة سجلات «تهيئة الإعدادات».
- **من يرى الشاشة في القائمة:** المنصب / المدير
- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): المنصب / المدير (عتإ)
- **شاشات مرتبطة:** الإجازات / التهيئة / أنواع الوقت؛ الإعدادات / الترجمات / اللغات؛ الإعدادات / المستخدمون والشركات / الشركات؛ الإعدادات / المستخدمون والشركات / المستخدمون؛ الإعدادات / تقني / البريد الإلكتروني / رسائل البريد الإلكتروني الموجزة؛ الإعدادات / تقني / البريد الإلكتروني / نطاقات الألقاب؛ الإعدادات / تقني / المورد / جداول الدوام؛ الإعدادات / تقني / الهاتف / الرسائل النصية القصيرة / قوالب الرسائل النصية القصيرة؛ الإعدادات / تقني / هيكل قاعدة البيانات / المرفقات؛ الإعدادات / تقني / واجهة المستخدم / أدوات العرض

![الإعدادات: السجل](images/m319_1.jpg)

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

