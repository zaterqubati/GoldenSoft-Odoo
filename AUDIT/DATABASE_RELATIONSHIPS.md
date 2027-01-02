# DATABASE_RELATIONSHIPS — بنية قاعدة البيانات والعلاقات

**قاعدة البيانات:** PostgreSQL، وكل نموذج Odoo جدول، اسمه النموذج مع شرطة سفلية بدل النقطة. المفتاح الأساسي `id` في كل جدول.
**أنواع العلاقات:** حقل «اختيار سجل» (many2one) مفتاح خارجي، والجدول التابع (one2many) عموده في الجدول التابع، والاختيار المتعدد (many2many) جدول وسيط.

**الحجم:** 263 نموذجاً تخدمها الشاشات، منها 45 من وحدات GOLDEN ERP.

## الجداول الأساسية وعلاقاتها

### الشركة — `res.company` (الجدول `res_company`)

- **مفاتيح خارجية:** `parent_id` ← `res.company` (restrict)، `partner_id` ← `res.partner` (restrict)، `currency_id` ← `res.currency` (restrict)، `paperformat_id` ← `report.paperformat`، `external_report_layout_id` ← `ir.ui.view`، `nomenclature_id` ← `barcode.nomenclature`، `resource_calendar_id` ← `resource.calendar` (restrict)، `alias_domain_id` ← `mail.alias.domain`، `transfer_account_id` ← `account.account`، `default_cash_difference_income_account_id` ← `account.account`، `default_cash_difference_expense_account_id` ← `account.account`، `account_journal_suspense_account_id` ← `account.account`، `account_journal_early_pay_discount_gain_account_id` ← `account.account`، `account_journal_early_pay_discount_loss_account_id` ← `account.account`، `account_sale_tax_id` ← `account.tax`، `account_purchase_tax_id` ← `account.tax`، `account_purchase_receipt_fiscal_position_id` ← `account.fiscal.position`، `currency_exchange_journal_id` ← `account.journal`، `income_currency_exchange_account_id` ← `account.account`، `expense_currency_exchange_account_id` ← `account.account`، `incoterm_id` ← `account.incoterms`، `batch_payment_sequence_id` ← `ir.sequence`، `account_opening_move_id` ← `account.move`، `account_default_pos_receivable_account_id` ← `account.account`، `expense_accrual_account_id` ← `account.account`، `revenue_accrual_account_id` ← `account.account`، `automatic_entry_default_journal_id` ← `account.journal`، `domestic_fiscal_position_id` ← `account.fiscal.position`، `account_fiscal_country_id` ← `res.country`، `tax_cash_basis_journal_id` ← `account.journal`
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `child_ids` → `res.company`، `all_child_ids` → `res.company`، `bank_ids` → `res.partner.bank`، `resource_calendar_ids` → `resource.calendar`، `bank_journal_ids` → `account.journal`، `fiscal_position_ids` → `account.fiscal.position`
- **اختيار متعدد:** `user_ids` ↔ `res.users`
- **حقول محسوبة مخزنة:** `name`، `company_details`، `logo_web`، `uses_default_logo`، `email`، `phone`، `tz`، `qr_code`، `invoice_terms_html`، `domestic_fiscal_position_id`، `account_fiscal_country_id`، `vat_disabled`، `account_storno`، `attendance_work_entry_type_id`
- **تحققات:** `_check_active`، `_check_audit_trail_restriction`، `_check_country_change_holidays`، `_check_default_taxes_type`، `_check_fiscalyear_last_day`، `wrapper`، `validate_lock_dates`
- **قواعد قاعدة البيانات:** `res_company_name_uniq`، `res_company_check_auto_check_out_specific_time_range`

### جهة الاتصال — `res.partner` (الجدول `res_partner`)

- **مفاتيح خارجية:** `parent_id` ← `res.partner`، `user_id` ← `res.users`، `state_id` ← `res.country.state` (restrict)، `country_id` ← `res.country` (restrict)، `industry_id` ← `res.partner.industry`، `company_id` ← `res.company`، `commercial_partner_id` ← `res.partner`، `city_id` ← `res.city`، `specific_property_product_pricelist` ← `product.pricelist`، `property_account_payable_id` ← `account.account` (restrict)، `property_account_receivable_id` ← `account.account` (restrict)، `property_account_position_id` ← `account.fiscal.position`، `property_payment_term_id` ← `account.payment.term` (restrict)، `property_supplier_payment_term_id` ← `account.payment.term`، `invoice_template_pdf_report_id` ← `ir.actions.report`، `property_outbound_payment_method_line_id` ← `account.payment.method.line`، `property_inbound_payment_method_line_id` ← `account.payment.method.line`، `property_stock_customer` ← `stock.location`، `property_stock_supplier` ← `stock.location`، `property_purchase_currency_id` ← `res.currency`، `buyer_id` ← `res.users`، `purchase_incoterm_id` ← `account.incoterms`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `child_ids` → `res.partner`، `bank_ids` → `res.partner.bank`، `user_ids` → `res.users`، `channel_member_ids` → `discuss.channel.member`، `rtc_session_ids` → `discuss.channel.rtc.session`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `payment_token_ids` → `payment.token`، `ref_company_ids` → `res.company`، `invoice_ids` → `account.move`، `contract_ids` → `account.analytic.account`، `available_invoice_template_pdf_report_ids` → `ir.actions.report`، `employee_ids` → `hr.employee`، `pos_order_ids` → `pos.order`
- **اختيار متعدد:** `category_id` ↔ `res.partner.category`، `channel_ids` ↔ `discuss.channel`، `meeting_ids` ↔ `calendar.event`
- **حقول محسوبة مخزنة:** `properties`، `image_1024`، `image_512`، `image_256`، `image_128`، `complete_name`، `lang`، `user_id`، `employee`، `is_company`، `partner_share`، `commercial_partner_id`، `commercial_company_name`، `street_name`، `street_number`، `street_number2`، `should_be_geolocalized`، `email_normalized`، `phone_sanitized`، `routing_scheme`
- **تحققات:** `_check_additional_identifiers`، `_check_barcode_prefix`، `_check_barcode_unicity`، `_check_identifier_combination`، `_check_parent_id`، `_check_partner_company`، `_check_users_email`
- **قواعد قاعدة البيانات:** `res_partner_check_name`، `res_partner_internal_active_idx`

### العملة — `res.currency` (الجدول `res_currency`)

- **جداول تابعة:** `rate_ids` → `res.currency.rate`
- **حقول محسوبة مخزنة:** `decimal_places`
- **تحققات:** `_check_company_currency_stays_active`
- **قواعد قاعدة البيانات:** `res_currency_unique_name`، `res_currency_rounding_gt_zero`

### الحساب — `account.account` (الجدول `account_account`)

- **مفاتيح خارجية:** `currency_id` ← `res.currency`، `parent_id` ← `account.account` (restrict)، `account_stock_variation_id` ← `account.account`، `account_stock_expense_id` ← `account.account`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `code_mapping_ids` → `account.code.mapping`
- **اختيار متعدد:** `tax_ids` ↔ `account.tax`، `company_ids` ↔ `res.company`، `tag_ids` ↔ `account.account.tag`
- **حقول محسوبة مخزنة:** `account_type`، `reconcile`، `tag_ids`
- **تحققات:** `_check_account_code`، `_check_account_is_bank_journal_bank_account`، `_check_account_type_sales_purchase_journal`، `_check_company_consistency`، `_check_journal_consistency`، `_check_reconcile`، `_constrains_reconcile`

### دفتر اليومية — `account.journal` (الجدول `account_journal`)

- **مفاتيح خارجية:** `alias_id` ← `mail.alias` (restrict)، `default_account_id` ← `account.account` (restrict)، `suspense_account_id` ← `account.account` (restrict)، `non_deductible_account_id` ← `account.account`، `currency_id` ← `res.currency`، `company_id` ← `res.company` (restrict)، `invoice_template_pdf_report_id` ← `ir.actions.report`، `profit_account_id` ← `account.account`، `loss_account_id` ← `account.account`، `bank_account_id` ← `res.partner.bank` (restrict)، `journal_group_id` ← `account.journal.group`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `available_invoice_template_pdf_report_ids` → `ir.actions.report`، `inbound_payment_method_line_ids` → `account.payment.method.line`، `outbound_payment_method_line_ids` → `account.payment.method.line`، `pos_payment_method_ids` → `pos.payment.method`
- **حقول محسوبة مخزنة:** `code`، `suspense_account_id`، `refund_sequence`، `payment_sequence`، `inbound_payment_method_line_ids`، `outbound_payment_method_line_ids`
- **تحققات:** `_check_auto_post_draft_entries`، `_check_bank_account`، `_check_company_consistency`، `_check_incoming_einvoice_notification_email`، `_check_payment_method_line_ids_multiplicity`، `_check_type`، `_check_type_default_account_id_type`
- **قواعد قاعدة البيانات:** `account_journal_code_company_uniq`

### قيد اليومية — `account.move` (الجدول `account_move`)

- **مفاتيح خارجية:** `message_main_attachment_id` ← `ir.attachment`، `journal_id` ← `account.journal` (restrict)، `company_id` ← `res.company`، `origin_payment_id` ← `account.payment`، `statement_line_id` ← `account.bank.statement.line`، `tax_cash_basis_rec_id` ← `account.partial.reconcile`، `tax_cash_basis_origin_move_id` ← `account.move`، `auto_post_origin_id` ← `account.move`، `invoice_payment_term_id` ← `account.payment.term`، `partner_id` ← `res.partner` (restrict)، `commercial_partner_id` ← `res.partner` (restrict)، `partner_shipping_id` ← `res.partner`، `partner_bank_id` ← `res.partner.bank` (restrict)، `fiscal_position_id` ← `account.fiscal.position` (restrict)، `preferred_payment_method_line_id` ← `account.payment.method.line`، `currency_id` ← `res.currency` (restrict)، `reversed_entry_id` ← `account.move`، `invoice_user_id` ← `res.users`، `import_source_attachment_id` ← `ir.attachment`، `invoice_incoterm_id` ← `account.incoterms`، `invoice_cash_rounding_id` ← `account.cash.rounding`، `reversed_pos_order_id` ← `pos.order`، `pos_session_sales_id` ← `pos.session`، `pos_session_refunds_id` ← `pos.session`، `pos_session_correction_id` ← `pos.session`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `line_ids` → `account.move.line`، `exchange_diff_partial_ids` → `account.partial.reconcile`، `tax_cash_basis_created_move_ids` → `account.move`، `attachment_ids` → `ir.attachment`، `audit_trail_message_ids` → `mail.message`، `invoice_line_ids` → `account.move.line`، `reversal_move_ids` → `account.move`، `payment_ids` → `account.payment`، `statement_line_ids` → `account.bank.statement.line`، `pos_order_ids` → `pos.order`، `pos_payment_ids` → `pos.payment`، `pos_session_ids` → `pos.session`
- **اختيار متعدد:** `matched_payment_ids` ↔ `account.payment`، `adjusting_entry_origin_move_ids` ↔ `account.move`، `adjusting_entries_move_ids` ↔ `account.move`، `transaction_ids` ↔ `payment.transaction`، `pos_refunded_invoice_ids` ↔ `account.move`، `wip_production_ids` ↔ `mrp.production`
- **حقول محسوبة مخزنة:** `sequence_prefix`، `sequence_number`، `name`، `date`، `journal_id`، `company_id`، `always_tax_exigible`، `auto_post_until`، `invoice_date_due`، `delivery_date`، `taxable_supply_date`، `invoice_payment_term_id`، `commercial_partner_id`، `partner_shipping_id`، `partner_bank_id`، `fiscal_position_id`، `payment_reference`، `qr_code_method`، `preferred_payment_method_line_id`، `currency_id`
- **تحققات:** `_check_invoice_currency_rate`، `_check_journal_move_type`، `_check_statement_journal`، `wrapper`، `_require_bill_date_for_autopost`، `_validate_taxes_country`
- **قواعد قاعدة البيانات:** `account_move_checked_idx`، `account_move_payment_idx`، `account_move_unique_name`، `account_move_journal_id_date_idx`، `account_move_journal_id_company_id_idx`، `account_move_made_gaps`، `account_move_duplicate_bills_idx`، `account_move_duplicate_invoices_idx`، `account_move_account_move_sanitize_payment_ref_idx`، `account_move_check_document_tax_mode_set`

### حركة القيد — `account.move.line` (الجدول `account_move_line`)

- **مفاتيح خارجية:** `product_id` ← `product.product` (restrict)، `move_id` ← `account.move` (cascade)، `journal_id` ← `account.journal`، `company_id` ← `res.company`، `company_currency_id` ← `res.currency`، `account_id` ← `account.account` (restrict)، `currency_id` ← `res.currency` (restrict)، `partner_id` ← `res.partner` (restrict)، `reconcile_model_id` ← `account.reconcile.model`، `payment_id` ← `account.payment`، `statement_line_id` ← `account.bank.statement.line`، `statement_id` ← `account.bank.statement`، `group_tax_id` ← `account.tax`، `tax_line_id` ← `account.tax` (restrict)، `tax_group_id` ← `account.tax.group`، `tax_repartition_line_id` ← `account.tax.repartition.line` (restrict)، `full_reconcile_id` ← `account.full.reconcile`، `product_uom_id` ← `uom.uom` (restrict)، `cogs_origin_id` ← `account.move.line`، `pos_order_line_id` ← `pos.order.line`، `purchase_line_id` ← `purchase.order.line`، `stock_move_id` ← `stock.move`
- **جداول تابعة:** `matched_debit_ids` → `account.partial.reconcile`، `matched_credit_ids` → `account.partial.reconcile`، `analytic_line_ids` → `account.analytic.line`
- **اختيار متعدد:** `tax_ids` ↔ `account.tax`، `tax_tag_ids` ↔ `account.account.tag`
- **حقول محسوبة مخزنة:** `analytic_distribution`، `journal_id`، `company_id`، `company_currency_id`، `move_name`، `parent_state`، `date`، `invoice_date`، `ref`، `is_storno`، `sequence`، `account_id`، `name`، `debit`، `credit`، `balance`، `amount_currency`، `currency_id`، `partner_id`، `payment_id`
- **تحققات:** `_check_analytic_distribution`، `_check_caba_non_caba_shared_tags`، `_check_off_balance`، `_check_payable_receivable`، `_constrains_deductible_percentage`، `_constrains_matching_number`
- **قواعد قاعدة البيانات:** `account_move_line_check_credit_debit`، `account_move_line_check_amount_currency_balance_sign`، `account_move_line_check_accountable_required_fields`، `account_move_line_check_non_accountable_fields_null`، `account_move_line_partner_id_ref_idx`، `account_move_line_date_name_id_idx`، `account_move_line_unreconciled_index`، `account_move_line_journal_id_neg_amnt_residual_idx`، `account_move_line_account_id_date_idx`

### الدفع — `account.payment` (الجدول `account_payment`)

- **مفاتيح خارجية:** `message_main_attachment_id` ← `ir.attachment`، `move_id` ← `account.move`، `journal_id` ← `account.journal` (restrict)، `company_id` ← `res.company` (restrict)، `partner_bank_id` ← `res.partner.bank` (restrict)، `return_partner_bank_id` ← `res.partner.bank` (restrict)، `paired_internal_transfer_payment_id` ← `account.payment`، `payment_method_line_id` ← `account.payment.method.line`، `payment_method_id` ← `account.payment.method`، `currency_id` ← `res.currency`، `partner_id` ← `res.partner` (restrict)، `commercial_partner_id` ← `res.partner` (restrict)، `outstanding_account_id` ← `account.account`، `destination_account_id` ← `account.account`، `payment_transaction_id` ← `payment.transaction`، `payment_token_id` ← `payment.token`، `source_payment_id` ← `account.payment`، `pos_payment_method_id` ← `pos.payment.method`، `force_outstanding_account_id` ← `account.account`، `pos_session_id` ← `pos.session`، `pos_order_id` ← `pos.order`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `attachment_ids` → `ir.attachment`
- **اختيار متعدد:** `invoice_ids` ↔ `account.move`
- **حقول محسوبة مخزنة:** `name`، `journal_id`، `company_id`، `state`، `is_reconciled`، `is_matched`، `partner_bank_id`، `return_partner_bank_id`، `transaction_uuid`، `payment_method_line_id`، `payment_method_id`، `currency_id`، `commercial_partner_id`، `outstanding_account_id`، `destination_account_id`، `amount_company_currency_signed`، `source_payment_id`
- **تحققات:** `_check_move_id`، `_check_payment_method_line_id`
- **قواعد قاعدة البيانات:** `account_payment_check_amount_not_negative`، `account_payment_journal_id_company_id_idx`، `account_payment_unmatched_idx`

### الضريبة — `account.tax` (الجدول `account_tax`)

- **مفاتيح خارجية:** `company_id` ← `res.company` (restrict)، `tax_group_id` ← `account.tax.group` (restrict)، `cash_basis_transition_account_id` ← `account.account`، `country_id` ← `res.country` (restrict)
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `invoice_repartition_line_ids` → `account.tax.repartition.line`، `refund_repartition_line_ids` → `account.tax.repartition.line`، `repartition_line_ids` → `account.tax.repartition.line`
- **اختيار متعدد:** `fiscal_position_ids` ↔ `account.fiscal.position`، `original_tax_ids` ↔ `account.tax`، `replacing_tax_ids` ↔ `account.tax`، `children_tax_ids` ↔ `account.tax`، `account_move_line_ids` ↔ `account.move.line`، `account_reconcile_model_line_ids` ↔ `account.reconcile.model.line`، `pos_order_line_ids` ↔ `pos.order.line`، `purchase_order_line_ids` ↔ `purchase.order.line`
- **حقول محسوبة مخزنة:** `is_domestic`، `tax_group_id`، `invoice_repartition_line_ids`، `refund_repartition_line_ids`، `country_id`
- **تحققات:** `_check_children_scope`، `_check_company_consistency`، `_check_default_taxes`، `_constrains_name`، `_validate_repartition_lines`، `validate_tax_group_id`

### الحساب التحليلي — `account.analytic.account` (الجدول `account_analytic_account`)

- **مفاتيح خارجية:** `plan_id` ← `account.analytic.plan` (restrict)، `root_plan_id` ← `account.analytic.plan`، `company_id` ← `res.company`، `partner_id` ← `res.partner`
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `line_ids` → `account.analytic.line`
- **اختيار متعدد:** `production_ids` ↔ `mrp.production`، `bom_ids` ↔ `mrp.bom`، `workcenter_ids` ↔ `mrp.workcenter`
- **حقول محسوبة مخزنة:** `root_plan_id`
- **تحققات:** `_check_company_consistency`

### الصنف — `product.template` (الجدول `product_template`)

- **مفاتيح خارجية:** `categ_id` ← `product.category`، `uom_id` ← `uom.uom` (restrict)، `company_id` ← `res.company`، `base_unit_id` ← `product.base.unit`، `property_account_income_id` ← `account.account` (restrict)، `property_account_expense_id` ← `account.account` (restrict)، `responsible_id` ← `res.users`، `property_stock_production` ← `stock.location`، `property_stock_inventory` ← `stock.location`، `lot_sequence_id` ← `ir.sequence`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `seller_ids` → `product.supplierinfo`، `variant_seller_ids` → `product.supplierinfo`، `attribute_line_ids` → `product.template.attribute.line`، `product_variant_ids` → `product.product`، `pricelist_rule_ids` → `product.pricelist.item`، `fixed_pricelist_rule_ids` → `product.pricelist.item`، `product_document_ids` → `product.document`، `bom_line_ids` → `mrp.bom.line`، `bom_ids` → `mrp.bom`
- **اختيار متعدد:** `combo_ids` ↔ `product.combo`، `uom_ids` ↔ `uom.uom`، `product_tag_ids` ↔ `product.tag`، `taxes_id` ↔ `account.tax`، `supplier_taxes_id` ↔ `account.tax`، `account_tag_ids` ↔ `account.account.tag`، `route_ids` ↔ `stock.route`، `pos_categ_ids` ↔ `pos.category`، `pos_optional_product_ids` ↔ `product.template`
- **حقول محسوبة مخزنة:** `image_1024`، `image_512`، `image_256`، `image_128`، `service_tracking`، `is_storable`، `volume`، `weight`، `purchase_ok`، `color`، `barcode`، `default_code`، `can_image_1024_be_zoomed`، `has_configurable_attributes`، `product_properties`، `base_unit_count`، `base_unit_id`، `tracking`، `purchase_method`، `lot_valuated`
- **تحققات:** `_check_combo_ids_not_empty`، `_check_combo_inclusions`، `_check_sale_combo_ids`، `_check_uom_not_in_invoice`
- **قواعد قاعدة البيانات:** `product_template_is_favorite_index`

### متغير الصنف — `product.product` (الجدول `product_product`)

- **مفاتيح خارجية:** `product_tmpl_id` ← `product.template` (cascade)، `base_unit_id` ← `product.base.unit`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `product_uom_ids` → `product.uom`، `pricelist_rule_ids` → `product.pricelist.item`، `product_document_ids` → `product.document`، `stock_quant_ids` → `stock.quant`، `stock_move_ids` → `stock.move`، `orderpoint_ids` → `stock.warehouse.orderpoint`، `putaway_rule_ids` → `stock.putaway.rule`، `storage_category_capacity_ids` → `stock.storage.category.capacity`، `variant_bom_ids` → `mrp.bom`، `bom_line_ids` → `mrp.bom.line`، `purchase_order_line_ids` → `purchase.order.line`، `seller_ids` → `product.supplierinfo`
- **اختيار متعدد:** `product_template_attribute_value_ids` ↔ `product.template.attribute.value`، `product_template_variant_value_ids` ↔ `product.template.attribute.value`، `extra_uom_ids` ↔ `uom.uom`، `additional_product_tag_ids` ↔ `product.tag`
- **حقول محسوبة مخزنة:** `lst_price`، `combination_indices`، `image_variant_1024`، `image_variant_512`، `image_variant_256`، `image_variant_128`، `can_image_variant_1024_be_zoomed`، `write_date`، `is_favorite`
- **تحققات:** `_check_base_unit_count`، `_check_company_id`
- **قواعد قاعدة البيانات:** `product_product_combination_unique`، `product_product_is_favorite_index`

### مجموعة الأصناف — `product.category` (الجدول `product_category`)

- **مفاتيح خارجية:** `parent_id` ← `product.category` (cascade)، `company_id` ← `res.company`، `property_account_income_categ_id` ← `account.account` (restrict)، `property_account_expense_categ_id` ← `account.account` (restrict)، `property_stock_valuation_account_id` ← `account.account` (restrict)، `property_stock_journal` ← `account.journal`، `property_price_difference_account_id` ← `account.account` (restrict)، `removal_strategy_id` ← `product.removal`، `property_account_bills_to_receive_id` ← `account.account` (restrict)، `property_account_billed_not_received_id` ← `account.account` (restrict)، `property_stock_account_production_cost_id` ← `account.account` (restrict)
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `child_id` → `product.category`، `putaway_rule_ids` → `stock.putaway.rule`
- **اختيار متعدد:** `route_ids` ↔ `stock.route`
- **تحققات:** `_check_company_id`

### وحدة قياس الصنف — `uom.uom` (الجدول `uom_uom`)

- **مفاتيح خارجية:** `relative_uom_id` ← `uom.uom` (cascade)، `package_type_id` ← `stock.package.type`
- **جداول تابعة:** `related_uom_ids` → `uom.uom`، `product_uom_ids` → `product.uom`
- **حقول محسوبة مخزنة:** `sequence`، `factor`
- **تحققات:** `_check_factor`
- **قواعد قاعدة البيانات:** `uom_uom_factor_gt_zero`، `uom_uom_unece_code_unique`

### المخزن — `stock.warehouse` (الجدول `stock_warehouse`)

- **مفاتيح خارجية:** `company_id` ← `res.company` (restrict)، `partner_id` ← `res.partner`، `view_location_id` ← `stock.location` (restrict)، `lot_stock_id` ← `stock.location` (restrict)، `wh_input_stock_loc_id` ← `stock.location`، `wh_qc_stock_loc_id` ← `stock.location`، `wh_output_stock_loc_id` ← `stock.location`، `wh_pack_stock_loc_id` ← `stock.location`، `mto_pull_id` ← `stock.rule`، `pick_type_id` ← `stock.picking.type`، `pack_type_id` ← `stock.picking.type`، `out_type_id` ← `stock.picking.type`، `in_type_id` ← `stock.picking.type`، `int_type_id` ← `stock.picking.type`، `qc_type_id` ← `stock.picking.type`، `store_type_id` ← `stock.picking.type`، `xdock_type_id` ← `stock.picking.type`، `reception_route_id` ← `stock.route` (restrict)، `delivery_route_id` ← `stock.route` (restrict)، `manufacture_pull_id` ← `stock.rule`، `manufacture_mto_pull_id` ← `stock.rule`، `pbm_mto_pull_id` ← `stock.rule`، `sam_rule_id` ← `stock.rule`، `manu_type_id` ← `stock.picking.type`، `pbm_type_id` ← `stock.picking.type`، `sam_type_id` ← `stock.picking.type`، `pbm_route_id` ← `stock.route` (restrict)، `pbm_loc_id` ← `stock.location`، `sam_loc_id` ← `stock.location`، `pos_type_id` ← `stock.picking.type`
- **جداول تابعة:** `resupply_route_ids` → `stock.route`
- **اختيار متعدد:** `route_ids` ↔ `stock.route`، `resupply_wh_ids` ↔ `stock.warehouse`
- **قواعد قاعدة البيانات:** `stock_warehouse_warehouse_name_uniq`، `stock_warehouse_warehouse_code_uniq`

### موقع المخزون — `stock.location` (الجدول `stock_location`)

- **مفاتيح خارجية:** `location_id` ← `stock.location`، `company_id` ← `res.company`، `removal_strategy_id` ← `product.removal`، `warehouse_id` ← `stock.warehouse`، `storage_category_id` ← `stock.storage.category`، `valuation_account_id` ← `account.account`
- **جداول تابعة:** `child_ids` → `stock.location`، `putaway_rule_ids` → `stock.putaway.rule`، `quant_ids` → `stock.quant`، `warehouse_view_ids` → `stock.warehouse`، `outgoing_move_line_ids` → `stock.move.line`، `incoming_move_line_ids` → `stock.move.line`
- **حقول محسوبة مخزنة:** `complete_name`، `replenish_location`، `next_inventory_date`، `warehouse_id`
- **تحققات:** `_check_replenish_location`، `_check_scrap_location`
- **قواعد قاعدة البيانات:** `stock_location_barcode_company_uniq`، `stock_location_inventory_freq_nonneg`، `stock_location_parent_path_id_idx`

### الحركة المخزنية — `stock.picking` (الجدول `stock_picking`)

- **مفاتيح خارجية:** `backorder_id` ← `stock.picking`، `return_id` ← `stock.picking`، `location_id` ← `stock.location` (restrict)، `location_dest_id` ← `stock.location` (restrict)، `picking_type_id` ← `stock.picking.type` (restrict)، `partner_id` ← `res.partner`، `company_id` ← `res.company`، `user_id` ← `res.users`، `owner_id` ← `res.partner`، `batch_id` ← `stock.picking.batch`، `pos_session_id` ← `pos.session`، `pos_order_id` ← `pos.order`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `backorder_ids` → `stock.picking`، `return_ids` → `stock.picking`، `move_ids` → `stock.move`، `move_line_ids` → `stock.move.line`، `production_ids` → `mrp.production`
- **اختيار متعدد:** `package_history_ids` ↔ `stock.package.history`
- **حقول محسوبة مخزنة:** `move_type`، `state`، `scheduled_date`، `date_deadline`، `has_deadline_issue`، `location_id`، `location_dest_id`، `company_id`، `shipping_weight`، `picking_properties`
- **قواعد قاعدة البيانات:** `stock_picking_name_uniq`

### حركة المخزون — `stock.move` (الجدول `stock_move`)

- **مفاتيح خارجية:** `product_id` ← `product.product` (cascade)، `company_id` ← `res.company` (restrict)، `uom_id` ← `uom.uom` (restrict)، `location_id` ← `stock.location` (restrict)، `location_dest_id` ← `stock.location` (restrict)، `forecasted_location_id` ← `stock.location`، `partner_id` ← `res.partner`، `picking_id` ← `stock.picking`، `rule_id` ← `stock.rule` (restrict)، `picking_type_id` ← `stock.picking.type`، `origin_returned_move_id` ← `stock.move`، `restrict_partner_id` ← `res.partner`، `warehouse_id` ← `stock.warehouse`، `orderpoint_id` ← `stock.warehouse.orderpoint`، `packaging_uom_id` ← `uom.uom`، `created_production_id` ← `mrp.production`، `production_id` ← `mrp.production` (cascade)، `raw_material_production_id` ← `mrp.production` (cascade)، `production_group_id` ← `mrp.production.group`، `unbuild_id` ← `mrp.unbuild`، `consume_unbuild_id` ← `mrp.unbuild`، `operation_id` ← `mrp.routing.workcenter`، `workorder_id` ← `mrp.workorder`، `bom_line_id` ← `mrp.bom.line`، `byproduct_id` ← `mrp.bom.byproduct`، `account_move_id` ← `account.move`، `purchase_line_id` ← `purchase.order.line`
- **جداول تابعة:** `move_line_ids` → `stock.move.line`، `package_ids` → `stock.package`، `returned_move_ids` → `stock.move`، `allowed_operation_ids` → `mrp.routing.workcenter`، `invoice_line_ids` → `account.move.line`، `product_value_ids` → `product.value`، `requisition_line_ids` → `purchase.requisition.line`
- **اختيار متعدد:** `never_product_template_attribute_value_ids` ↔ `product.template.attribute.value`، `move_dest_ids` ↔ `stock.move`، `move_orig_ids` ↔ `stock.move`، `reference_ids` ↔ `stock.reference`، `route_ids` ↔ `stock.route`، `scrap_reason_tag_ids` ↔ `stock.scrap.reason.tag`، `analytic_account_line_ids` ↔ `account.analytic.line`، `created_purchase_line_ids` ↔ `purchase.order.line`
- **حقول محسوبة مخزنة:** `priority`، `product_qty`، `uom_id`، `location_id`، `location_dest_id`، `partner_id`، `picked`، `delay_alert_date`، `picking_type_id`، `quantity`، `quantity_product_uom`، `reference`، `reservation_date`، `packaging_uom_id`، `packaging_uom_qty`، `unit_factor`، `is_in`، `is_out`، `is_dropship`
- **تحققات:** `_check_negative_quantity`
- **قواعد قاعدة البيانات:** `stock_move_product_location_index`

### سجل الكميات — `stock.quant` (الجدول `stock_quant`)

- **مفاتيح خارجية:** `product_id` ← `product.product` (restrict)، `company_id` ← `res.company`، `location_id` ← `stock.location` (restrict)، `lot_id` ← `stock.lot` (restrict)، `package_id` ← `stock.package` (restrict)، `owner_id` ← `res.partner`، `user_id` ← `res.users`، `gs_counted_by_id` ← `res.users`
- **حقول محسوبة مخزنة:** `company_id`، `inventory_diff_quantity`، `inventory_date`، `inventory_quantity_set`
- **تحققات:** `_check_kits`، `check_location_id`، `check_lot_id`، `check_product_id`

### رقم الدفعة/الرقم التسلسلي — `stock.lot` (الجدول `stock_lot`)

- **مفاتيح خارجية:** `product_id` ← `product.product` (restrict)، `company_id` ← `res.company`، `location_id` ← `stock.location`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `quant_ids` → `stock.quant`
- **اختيار متعدد:** `partner_ids` ↔ `res.partner`
- **حقول محسوبة مخزنة:** `name`، `company_id`، `lot_properties`، `location_id`
- **تحققات:** `_check_unique_lot`

### مقادير الطبق — `mrp.bom` (الجدول `mrp_bom`)

- **مفاتيح خارجية:** `product_tmpl_id` ← `product.template` (restrict)، `product_id` ← `product.product`، `uom_id` ← `uom.uom` (restrict)، `picking_type_id` ← `stock.picking.type`، `company_id` ← `res.company`
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `bom_line_ids` → `mrp.bom.line`، `byproduct_ids` → `mrp.bom.byproduct`، `operation_ids` → `mrp.routing.workcenter`
- **تحققات:** `_check_bom_cycle`، `_check_bom_lines`، `_check_valid_batch_size`، `check_kit_has_not_orderpoint`
- **قواعد قاعدة البيانات:** `mrp_bom_qty_positive`

### بند مقادير الطبق — `mrp.bom.line` (الجدول `mrp_bom_line`)

- **مفاتيح خارجية:** `product_id` ← `product.product` (restrict)، `product_tmpl_id` ← `product.template`، `company_id` ← `res.company`، `uom_id` ← `uom.uom` (restrict)، `bom_id` ← `mrp.bom` (cascade)، `operation_id` ← `mrp.routing.workcenter`
- **جداول تابعة:** `allowed_operation_ids` → `mrp.routing.workcenter`، `child_line_ids` → `mrp.bom.line`
- **اختيار متعدد:** `bom_product_template_attribute_value_ids` ↔ `product.template.attribute.value`
- **حقول محسوبة مخزنة:** `product_tmpl_id`، `company_id`
- **تحققات:** `_check_bom_product_template_attribute_value_ids`
- **قواعد قاعدة البيانات:** `mrp_bom_line_bom_qty_zero`

### أمر شراء — `purchase.order` (الجدول `purchase_order`)

- **مفاتيح خارجية:** `partner_id` ← `res.partner` (restrict)، `dest_address_id` ← `res.partner`، `currency_id` ← `res.currency` (restrict)، `fiscal_position_id` ← `account.fiscal.position`، `payment_term_id` ← `account.payment.term`، `incoterm_id` ← `account.incoterms`، `user_id` ← `res.users`، `company_id` ← `res.company` (restrict)، `requisition_id` ← `purchase.requisition`، `picking_type_id` ← `stock.picking.type` (restrict)
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `order_line` → `purchase.order.line`
- **اختيار متعدد:** `invoice_ids` ↔ `account.move`، `picking_ids` ↔ `stock.picking`، `reference_ids` ↔ `stock.reference`
- **حقول محسوبة مخزنة:** `dest_address_id`، `currency_id`، `invoice_count`، `invoice_ids`، `invoice_status`، `date_planned`، `date_calendar_start`، `amount_untaxed`، `amount_tax`، `amount_total`، `amount_total_cc`، `document_tax_mode`، `incoterm_id`، `incoterm_location`، `currency_rate`، `receipt_status`، `receipt_reminder_email`، `reminder_date_before_receipt`، `picking_ids`، `effective_date`
- **تحققات:** `_check_order_line_company_id`

### تهيئة نقطة البيع — `pos.config` (الجدول `pos_config`)

- **مفاتيح خارجية:** `journal_id` ← `account.journal` (restrict)، `closing_journal_id` ← `account.journal` (restrict)، `default_partner_id` ← `res.partner` (restrict)، `currency_id` ← `res.currency`، `order_seq_id` ← `ir.sequence`، `order_backend_seq_id` ← `ir.sequence`، `order_line_seq_id` ← `ir.sequence`، `device_seq_id` ← `ir.sequence`، `pricelist_id` ← `product.pricelist`، `company_id` ← `res.company` (restrict)، `group_pos_manager_id` ← `res.groups`، `group_pos_user_id` ← `res.groups`، `tip_product_id` ← `product.product`، `default_fiscal_position_id` ← `account.fiscal.position`، `default_preset_id` ← `pos.preset`، `rounding_method` ← `account.cash.rounding`، `fallback_nomenclature_id` ← `barcode.nomenclature`، `picking_type_id` ← `stock.picking.type` (restrict)، `warehouse_id` ← `stock.warehouse` (restrict)، `route_id` ← `stock.route`، `gs_receipt_design_id` ← `gs.receipt.design`، `self_ordering_default_language_id` ← `res.lang`، `self_ordering_default_user_id` ← `res.users`، `self_order_online_payment_method_id` ← `pos.payment.method`
- **جداول تابعة:** `session_ids` → `pos.session`، `pos_snooze_ids` → `pos.snooze`
- **اختيار متعدد:** `preparation_printer_ids` ↔ `pos.printer`، `receipt_printer_ids` ↔ `pos.printer`، `iface_available_categ_ids` ↔ `pos.category`، `available_pricelist_ids` ↔ `product.pricelist`، `fiscal_position_ids` ↔ `account.fiscal.position`، `default_bill_ids` ↔ `pos.bill`، `available_preset_ids` ↔ `pos.preset`، `payment_method_ids` ↔ `pos.payment.method`، `trusted_config_ids` ↔ `pos.config`، `note_ids` ↔ `pos.note`
- **حقول محسوبة مخزنة:** `closing_journal_id`، `currency_id`، `last_data_change`، `email`، `website`، `receipt_address`، `logo`، `phone`، `fast_payment_method_ids`، `warehouse_id`
- **تحققات:** `_check_companies`، `_check_currencies`، `_check_default_user`، `_check_online_payment_methods`، `_check_payment_method_ids_journal`، `_check_payment_methods`، `_check_pricelists`، `_check_rounding_method_strategy`، `_check_self_order_online_payment_method_id`، `_check_trusted_config_ids_currency`

### وردية الصندوق — `pos.session` (الجدول `pos_session`)

- **مفاتيح خارجية:** `config_id` ← `pos.config` (restrict)، `user_id` ← `res.users` (restrict)، `bank_statement_id` ← `account.bank.statement`، `employee_id` ← `hr.employee`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `bank_statement_line_ids` → `account.bank.statement.line`، `sale_move_ids` → `account.move`، `refund_move_ids` → `account.move`، `correction_move_ids` → `account.move`، `order_ids` → `pos.order`، `gs_cash_count_ids` → `gs.pos.session.cash.count`، `picking_ids` → `stock.picking`
- **اختيار متعدد:** `logged_employee_ids` ↔ `hr.employee`
- **حقول محسوبة مخزنة:** `logged_employee_ids`
- **تحققات:** `_check_pos_config`، `_check_start_date`

### طلب نقطة بيع — `pos.order` (الجدول `pos_order`)

- **مفاتيح خارجية:** `user_id` ← `res.users`، `company_id` ← `res.company` (restrict)، `pricelist_id` ← `product.pricelist`، `partner_id` ← `res.partner`، `session_id` ← `pos.session`، `config_id` ← `pos.config`، `account_move` ← `account.move`، `preset_id` ← `pos.preset`، `sale_journal` ← `account.journal` (restrict)، `fiscal_position_id` ← `account.fiscal.position`، `employee_id` ← `hr.employee`، `table_id` ← `restaurant.table`، `self_ordering_table_id` ← `restaurant.table`
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `lines` → `pos.order.line`، `payment_ids` → `pos.payment`، `reversed_move_ids` → `account.move`، `prep_order_ids` → `pos.prep.order`، `course_ids` → `restaurant.order.course`، `picking_ids` → `stock.picking`
- **اختيار متعدد:** `stock_reference_ids` ↔ `stock.reference`
- **حقول محسوبة مخزنة:** `config_id`، `currency_rate`، `sale_journal`، `email`، `mobile`، `cashier`، `use_self_order_online_payment`
- **قواعد قاعدة البيانات:** `pos_order_unique_uuid`، `pos_order_gs_external_ref_unique`

### بند طلب نقطة بيع — `pos.order.line` (الجدول `pos_order_line`)

- **مفاتيح خارجية:** `company_id` ← `res.company`، `product_id` ← `product.product` (restrict)، `order_id` ← `pos.order` (cascade)، `refunded_orderline_id` ← `pos.order.line`، `combo_parent_id` ← `pos.order.line`، `combo_item_id` ← `product.combo.item`، `reward_id` ← `loyalty.reward` (restrict)، `card_id` ← `loyalty.card` (restrict)، `course_id` ← `restaurant.order.course`، `combo_id` ← `product.combo`
- **جداول تابعة:** `custom_attribute_value_ids` → `product.attribute.custom.value`، `refund_orderline_ids` → `pos.order.line`، `combo_line_ids` → `pos.order.line`، `prep_line_ids` → `pos.prep.line`، `pack_lot_ids` → `pos.pack.operation.lot`
- **اختيار متعدد:** `attribute_value_ids` ↔ `product.template.attribute.value`، `tax_ids` ↔ `account.tax`
- **حقول محسوبة مخزنة:** `company_id`
- **تحققات:** `_gs_check_refund_not_more_than_sold`
- **قواعد قاعدة البيانات:** `pos_order_line_unique_uuid`

### دفعة نقطة بيع — `pos.payment` (الجدول `pos_payment`)

- **مفاتيح خارجية:** `pos_order_id` ← `pos.order` (cascade)، `foreign_currency_id` ← `res.currency`، `payment_method_id` ← `pos.payment.method` (restrict)، `session_id` ← `pos.session`، `company_id` ← `res.company`، `account_move_id` ← `account.move`، `employee_id` ← `hr.employee`، `online_account_payment_id` ← `account.payment`
- **حقول محسوبة مخزنة:** `session_id`، `company_id`، `employee_id`
- **تحققات:** `_check_amount`، `_check_payment_method_id`
- **قواعد قاعدة البيانات:** `pos_payment_unique_uuid`

### طريقة دفع نقطة البيع — `pos.payment.method` (الجدول `pos_payment_method`)

- **مفاتيح خارجية:** `outstanding_account_id` ← `account.account` (restrict)، `receivable_account_id` ← `account.account` (restrict)، `journal_id` ← `account.journal` (restrict)، `account_bank_statement_id` ← `account.bank.statement`، `company_id` ← `res.company` (restrict)
- **اختيار متعدد:** `config_ids` ↔ `pos.config`، `currency_ids` ↔ `res.currency`، `online_payment_provider_ids` ↔ `payment.provider`
- **تحققات:** `_check_cash_method_single_shop`، `_check_company_config`، `_check_currency_ids`، `_check_payment_method`، `_check_pos_config_online_payment`، `_constraint_journal_payment_method_type`

### تمكن من تحميل مجموعة من خيارات التهيئة بسهولة — `pos.preset` (الجدول `pos_preset`)

- **مفاتيح خارجية:** `pricelist_id` ← `product.pricelist`، `fiscal_position_id` ← `account.fiscal.position`، `service_fee_product_id` ← `product.product`، `resource_calendar_id` ← `resource.calendar`، `delivery_from_country_id` ← `res.country`، `delivery_from_state_id` ← `res.country.state`، `delivery_product_id` ← `product.product`، `mail_template_id` ← `mail.template`
- **جداول تابعة:** `attendance_ids` → `resource.calendar.attendance`
- **حقول محسوبة مخزنة:** `image_128`، `delivery_from_address`
- **تحققات:** `_check_service_fee`، `_check_slots`

### مجموعة الأصناف — `pos.category` (الجدول `pos_category`)

- **مفاتيح خارجية:** `parent_id` ← `pos.category`، `course_id` ← `pos.course`
- **جداول تابعة:** `child_ids` → `pos.category`
- **اختيار متعدد:** `pos_config_ids` ↔ `pos.config`
- **حقول محسوبة مخزنة:** `complete_name`، `image_128`
- **تحققات:** `_check_category_recursion`، `_check_hour`

### صالة المطعم — `restaurant.floor` (الجدول `restaurant_floor`)

- **جداول تابعة:** `table_ids` → `restaurant.table`
- **اختيار متعدد:** `pos_config_ids` ↔ `pos.config`

### طاولة المطعم — `restaurant.table` (الجدول `restaurant_table`)

- **مفاتيح خارجية:** `floor_id` ← `restaurant.floor`، `parent_id` ← `restaurant.table`

### أمر التحضير في نقطة البيع — `pos.prep.order` (الجدول `pos_prep_order`)

- **مفاتيح خارجية:** `pos_order_id` ← `pos.order` (cascade)
- **جداول تابعة:** `prep_line_ids` → `pos.prep.line`

### الموظف — `hr.employee` (الجدول `hr_employee`)

- **مفاتيح خارجية:** `resource_id` ← `resource.resource` (restrict)، `company_id` ← `res.company`، `message_main_attachment_id` ← `ir.attachment`، `current_version_id` ← `hr.version`، `contract_template_id` ← `hr.version`، `user_id` ← `res.users` (restrict)، `work_contact_id` ← `res.partner`، `country_of_birth` ← `res.country`، `parent_id` ← `hr.employee`، `coach_id` ← `hr.employee`، `monday_location_id` ← `hr.work.location`، `tuesday_location_id` ← `hr.work.location`، `wednesday_location_id` ← `hr.work.location`، `thursday_location_id` ← `hr.work.location`، `friday_location_id` ← `hr.work.location`، `saturday_location_id` ← `hr.work.location`، `sunday_location_id` ← `hr.work.location`، `attendance_manager_id` ← `res.users`، `last_attendance_id` ← `hr.attendance`، `leave_manager_id` ← `res.users`، `gs_pos_preset_id` ← `pos.preset`، `gs_pos_role_id` ← `gs.role`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `version_ids` → `hr.version`، `child_ids` → `hr.employee`، `subordinate_ids` → `hr.employee`، `resume_line_ids` → `hr.resume.line`، `employee_skill_ids` → `hr.employee.skill`، `current_employee_skill_ids` → `hr.employee.skill`، `certification_ids` → `hr.employee.skill`، `attendance_ids` → `hr.attendance`، `leave_ids` → `hr.leave`، `gs_advance_ids` → `gs.salary.advance`، `gs_qualification_ids` → `gs.hr.qualification`، `gs_document_ids` → `gs.hr.document`
- **اختيار متعدد:** `bank_account_ids` ↔ `res.partner.bank`، `category_ids` ↔ `hr.employee.category`، `skill_ids` ↔ `hr.skill`، `gs_pos_floor_ids` ↔ `restaurant.floor`
- **حقول محسوبة مخزنة:** `image_1024`، `image_512`، `image_256`، `image_128`، `company_id`، `phone_sanitized`، `current_version_id`، `name`، `user_id`، `active`، `work_phone`، `work_email`، `legal_name`، `birthday_month`، `salary_distribution`، `first_contract_date`، `coach_id`، `employee_properties`، `skill_ids`، `attendance_manager_id`
- **تحققات:** `_check_salary_distribution`، `_verify_barcode`، `_verify_pin`
- **قواعد قاعدة البيانات:** `hr_employee_barcode_uniq`، `hr_employee_user_uniq`، `hr_employee_gs_code_unique`

### القسم — `hr.department` (الجدول `hr_department`)

- **مفاتيح خارجية:** `company_id` ← `res.company`، `parent_id` ← `hr.department`، `manager_id` ← `hr.employee`، `master_department_id` ← `hr.department`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `child_ids` → `hr.department`، `member_ids` → `hr.employee`، `jobs_ids` → `hr.job`، `plan_ids` → `mail.activity.plan`
- **حقول محسوبة مخزنة:** `company_id`، `master_department_id`

### المسمى الوظيفي — `hr.job` (الجدول `hr_job`)

- **مفاتيح خارجية:** `recruiter_id` ← `hr.employee`، `department_id` ← `hr.department`، `company_id` ← `res.company` (restrict)، `employee_type_id` ← `hr.employee.type`
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `employee_ids` → `hr.employee`، `job_skill_ids` → `hr.job.skill`، `current_job_skill_ids` → `hr.job.skill`
- **اختيار متعدد:** `skill_ids` ↔ `hr.skill`
- **حقول محسوبة مخزنة:** `recruiter_id`، `department_id`، `skill_ids`
- **قواعد قاعدة البيانات:** `hr_job_name_company_uniq`، `hr_job_no_of_recruitment_positive`

### الحضور — `hr.attendance` (الجدول `hr_attendance`)

- **مفاتيح خارجية:** `employee_id` ← `hr.employee` (cascade)، `work_entry_type_id` ← `hr.work.entry.type` (restrict)، `time_rule_id` ← `hr.time.rule`، `source_attendance_id` ← `hr.attendance`
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `overtime_attendance_ids` → `hr.attendance`
- **حقول محسوبة مخزنة:** `date`، `worked_hours`، `day_of_date`
- **تحققات:** `_check_break_duration`، `_check_validity`، `_check_validity_check_in_check_out`

### الإجازات — `hr.leave` (الجدول `hr_leave`)

- **مفاتيح خارجية:** `message_main_attachment_id` ← `ir.attachment`، `user_id` ← `res.users`، `work_entry_type_id` ← `hr.work.entry.type` (restrict)، `employee_id` ← `hr.employee` (restrict)، `employee_company_id` ← `res.company`، `company_id` ← `res.company`، `department_id` ← `hr.department`، `resource_calendar_id` ← `resource.calendar`، `meeting_id` ← `calendar.event`، `first_approver_id` ← `hr.employee`، `second_approver_id` ← `hr.employee`، `time_rule_id` ← `hr.time.rule`، `source_leave_id` ← `hr.leave`
- **جداول تابعة:** `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `attachment_ids` → `ir.attachment`، `output_leave_ids` → `hr.leave`
- **حقول محسوبة مخزنة:** `user_id`، `employee_company_id`، `company_id`، `department_id`، `resource_calendar_id`، `date_from`، `date_to`، `number_of_days`، `number_of_hours`
- **تحققات:** `_check_contracts`، `_check_date`، `_check_date_state`، `_check_executive_employee_type`، `_check_max_absence_per_day`
- **قواعد قاعدة البيانات:** `hr_leave_date_check2`، `hr_leave_date_check3`، `hr_leave_duration_check`، `hr_leave_date_to_date_from_index`

### المستخدم — `res.users` (الجدول `res_users`)

- **مفاتيح خارجية:** `partner_id` ← `res.partner` (restrict)، `action_id` ← `ir.actions.actions`، `company_id` ← `res.company` (restrict)، `primary_calendar_id` ← `calendar.calendar`
- **جداول تابعة:** `api_key_ids` → `res.users.apikeys`، `log_ids` → `res.users.log`، `device_ids` → `res.device`، `session_ids` → `res.session`، `res_users_settings_ids` → `res.users.settings`، `totp_trusted_device_ids` → `auth_totp.device`، `resource_ids` → `resource.resource`، `auth_passkey_key_ids` → `auth.passkey.key`، `activity_ids` → `mail.activity`، `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `presence_ids` → `mail.presence`، `calendar_user_ids` → `calendar.user`، `calendar_ids` → `calendar.calendar`، `owned_calendar_ids` → `calendar.calendar`
- **اختيار متعدد:** `company_ids` ↔ `res.company`، `group_ids` ↔ `res.groups`، `role_ids` ↔ `res.role`، `digest_ids` ↔ `digest.digest`
- **حقول محسوبة مخزنة:** `signature`، `share`، `tour_enabled`، `notification_type`، `primary_calendar_id`
- **تحققات:** `_check_action_id`، `_check_at_least_one_administrator`، `_check_disjoint_groups`، `_check_email`، `_check_user_company`
- **قواعد قاعدة البيانات:** `res_users_login_key`، `res_users_notification_type`

### GOLDEN ERP accounting report — `gs.account.report` (الجدول `gs_account_report`)

- **مفاتيح خارجية:** `company_id` ← `res.company` (cascade)، `partner_id` ← `res.partner`، `statement_currency_id` ← `res.currency`
- **جداول تابعة:** `line_ids` → `gs.account.report.line`

### GOLDEN ERP accounting report line — `gs.account.report.line` (الجدول `gs_account_report_line`)

- **مفاتيح خارجية:** `report_id` ← `gs.account.report` (cascade)، `account_id` ← `account.account`، `move_line_id` ← `account.move.line`، `line_currency_id` ← `res.currency`

### Approval — `gs.approval` (الجدول `gs_approval`)

- **مفاتيح خارجية:** `company_id` ← `res.company`، `requested_by_id` ← `res.users`، `approved_by_id` ← `res.users`

### Shows who approved a document — `gs.approval.mixin` (الجدول `gs_approval_mixin`)


### GOLDEN ERP audit log — `gs.audit.log` (الجدول `gs_audit_log`)

- **مفاتيح خارجية:** `user_id` ← `res.users` (restrict)، `company_id` ← `res.company` (restrict)

### Audit rule — `gs.audit.rule` (الجدول `gs_audit_rule`)

- **مفاتيح خارجية:** `model_id` ← `ir.model` (cascade)
- **حقول محسوبة مخزنة:** `model`
- **قواعد قاعدة البيانات:** `gs_audit_rule_model_unique`

### Delivery app connection — `gs.delivery.settings` (الجدول `gs_delivery_settings`)

- **مفاتيح خارجية:** `config_id` ← `pos.config`

### إضافة حقل جديد إلى شاشة — `gs.dev.field.wizard` (الجدول `gs_dev_field_wizard`)

- **مفاتيح خارجية:** `screen_id` ← `gs.dev.screen` (cascade)، `relation_id` ← `ir.model`، `after_line_id` ← `gs.dev.screen.line`

### لوحة المطور — `gs.dev.panel` (الجدول `gs_dev_panel`)


### تخصيص شاشة — `gs.dev.screen` (الجدول `gs_dev_screen`)

- **مفاتيح خارجية:** `model_id` ← `ir.model` (cascade)، `base_view_id` ← `ir.ui.view`، `custom_view_id` ← `ir.ui.view`
- **جداول تابعة:** `line_ids` → `gs.dev.screen.line`
- **حقول محسوبة مخزنة:** `name`، `model`، `base_view_id`
- **قواعد قاعدة البيانات:** `gs_dev_screen_one_per_view`

### حقل في شاشة مخصصة — `gs.dev.screen.line` (الجدول `gs_dev_screen_line`)

- **مفاتيح خارجية:** `screen_id` ← `gs.dev.screen` (cascade)

### Effective permission — `gs.effective.permission` (الجدول `gs_effective_permission`)

- **مفاتيح خارجية:** `user_id` ← `res.users`، `role_id` ← `gs.role`، `permission_id` ← `gs.permission`

### تقييم أداء موظف — `gs.hr.appraisal` (الجدول `gs_hr_appraisal`)

- **مفاتيح خارجية:** `employee_id` ← `hr.employee` (restrict)، `company_id` ← `res.company`، `department_id` ← `hr.department`، `evaluator_id` ← `res.users` (restrict)
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `line_ids` → `gs.hr.appraisal.line`
- **حقول محسوبة مخزنة:** `company_id`، `department_id`، `total`، `grade`
- **تحققات:** `_check_period`

### بند تقييم الأداء — `gs.hr.appraisal.criterion` (الجدول `gs_hr_appraisal_criterion`)


### بند في تقييم — `gs.hr.appraisal.line` (الجدول `gs_hr_appraisal_line`)

- **مفاتيح خارجية:** `appraisal_id` ← `gs.hr.appraisal` (cascade)، `criterion_id` ← `gs.hr.appraisal.criterion` (restrict)
- **حقول محسوبة مخزنة:** `sequence`
- **تحققات:** `_check_score`

### عهدة موظف — `gs.hr.custody` (الجدول `gs_hr_custody`)

- **مفاتيح خارجية:** `employee_id` ← `hr.employee` (restrict)، `company_id` ← `res.company`، `product_id` ← `product.product`، `violation_id` ← `gs.hr.violation`
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`
- **حقول محسوبة مخزنة:** `company_id`

### وثيقة موظف — `gs.hr.document` (الجدول `gs_hr_document`)

- **مفاتيح خارجية:** `employee_id` ← `hr.employee` (cascade)، `company_id` ← `res.company`
- **حقول محسوبة مخزنة:** `company_id`

### إذن مغادرة أو تأخير — `gs.hr.permission` (الجدول `gs_hr_permission`)

- **مفاتيح خارجية:** `employee_id` ← `hr.employee` (restrict)، `company_id` ← `res.company`، `department_id` ← `hr.department`، `approved_by` ← `res.users`
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`
- **حقول محسوبة مخزنة:** `company_id`، `department_id`، `hours`
- **تحققات:** `_check_hours`

### مؤهل أو خبرة — `gs.hr.qualification` (الجدول `gs_hr_qualification`)

- **مفاتيح خارجية:** `employee_id` ← `hr.employee` (cascade)

### نهاية الخدمة والمخالصة — `gs.hr.settlement` (الجدول `gs_hr_settlement`)

- **مفاتيح خارجية:** `employee_id` ← `hr.employee` (restrict)، `company_id` ← `res.company`، `department_id` ← `hr.department`، `approved_by` ← `res.users`، `move_id` ← `account.move`، `payment_journal_id` ← `account.journal`، `payment_move_id` ← `account.move`
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`
- **حقول محسوبة مخزنة:** `company_id`، `department_id`، `hire_date`، `monthly_wage`، `daily_wage`، `service_days`، `service_years`، `service_text`، `insured`، `gratuity`، `leave_days`، `leave_pay`، `salary_days`، `salary_pay`، `notice_pay`، `advance_due`، `custody_due`، `penalty_due`، `notice_deduction`، `total_due`
- **تحققات:** `_check_compensation`، `_check_dates`

### دورة تدريبية — `gs.hr.training` (الجدول `gs_hr_training`)

- **مفاتيح خارجية:** `company_id` ← `res.company` (restrict)
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`، `line_ids` → `gs.hr.training.line`
- **حقول محسوبة مخزنة:** `trainee_count`، `passed_count`
- **تحققات:** `_check_dates`

### متدرب في دورة — `gs.hr.training.line` (الجدول `gs_hr_training_line`)

- **مفاتيح خارجية:** `training_id` ← `gs.hr.training` (cascade)، `employee_id` ← `hr.employee` (restrict)
- **حقول محسوبة مخزنة:** `date_from`
- **قواعد قاعدة البيانات:** `gs_hr_training_line_employee_once`

### مخالفة وجزاء — `gs.hr.violation` (الجدول `gs_hr_violation`)

- **مفاتيح خارجية:** `employee_id` ← `hr.employee` (restrict)، `company_id` ← `res.company`، `type_id` ← `gs.hr.violation.type`، `payslip_id` ← `gs.payslip`، `approved_by` ← `res.users`
- **جداول تابعة:** `message_follower_ids` → `mail.followers`، `message_ids` → `mail.message`
- **حقول محسوبة مخزنة:** `company_id`، `amount`

### نوع مخالفة — `gs.hr.violation.type` (الجدول `gs_hr_violation_type`)


### Kitchen station — `gs.kitchen.station` (الجدول `gs_kitchen_station`)

- **اختيار متعدد:** `pos_category_ids` ↔ `pos.category`، `config_ids` ↔ `pos.config`

### GOLDEN ERP license — `gs.license` (الجدول `gs_license`)


### GOLDEN ERP license screen — `gs.license.wizard` (الجدول `gs_license_wizard`)


### Payslip — `gs.payslip` (الجدول `gs_payslip`)

- **مفاتيح خارجية:** `run_id` ← `gs.payslip.run` (cascade)، `employee_id` ← `hr.employee` (restrict)، `company_id` ← `res.company` (restrict)، `move_id` ← `account.move`
- **جداول تابعة:** `advance_line_ids` → `gs.payslip.advance`
- **حقول محسوبة مخزنة:** `name`، `absence_deduction`، `overtime_amount`، `gross`، `si_base`، `si_employee`، `si_employer`، `taxable`، `tax`، `advance_deduction`، `total_deductions`، `net`
- **قواعد قاعدة البيانات:** `gs_payslip_employee_period_unique`

### Advance installment on a payslip — `gs.payslip.advance` (الجدول `gs_payslip_advance`)

- **مفاتيح خارجية:** `payslip_id` ← `gs.payslip` (cascade)، `advance_id` ← `gs.salary.advance` (restrict)

### Payroll run — `gs.payslip.run` (الجدول `gs_payslip_run`)

- **مفاتيح خارجية:** `company_id` ← `res.company` (restrict)، `payment_journal_id` ← `account.journal`، `payment_move_id` ← `account.move`
- **جداول تابعة:** `slip_ids` → `gs.payslip`

### GOLDEN ERP permission — `gs.permission` (الجدول `gs_permission`)

- **مفاتيح خارجية:** `model_id` ← `ir.model` (cascade)
- **حقول محسوبة مخزنة:** `model`
- **قواعد قاعدة البيانات:** `gs_permission_code_unique`، `gs_permission_model_operation_unique`، `gs_permission_gs_uuid_unique`

### Supervisor approval on the register — `gs.pos.authorization` (الجدول `gs_pos_authorization`)

- **مفاتيح خارجية:** `session_id` ← `pos.session` (restrict)، `supervisor_id` ← `hr.employee`

### Register event — `gs.pos.event` (الجدول `gs_pos_event`)

- **مفاتيح خارجية:** `session_id` ← `pos.session`، `config_id` ← `pos.config`، `company_id` ← `res.company`، `employee_id` ← `hr.employee`، `supervisor_id` ← `hr.employee`، `user_id` ← `res.users`، `product_id` ← `product.product`
- **حقول محسوبة مخزنة:** `config_id`، `company_id`

### POS Session Cash Count per Currency — `gs.pos.session.cash.count` (الجدول `gs_pos_session_cash_count`)

- **مفاتيح خارجية:** `session_id` ← `pos.session` (cascade)، `company_id` ← `res.company`، `currency_id` ← `res.currency` (restrict)
- **حقول محسوبة مخزنة:** `company_id`، `difference`، `counted_in_company_currency`
- **قواعد قاعدة البيانات:** `gs_pos_session_cash_count_session_currency_unique`

### تصميم الفاتورة الحرارية — `gs.receipt.design` (الجدول `gs_receipt_design`)

- **جداول تابعة:** `config_ids` → `pos.config`

### GOLDEN ERP report — `gs.report` (الجدول `gs_report`)

- **مفاتيح خارجية:** `company_id` ← `res.company` (cascade)، `account_id` ← `account.account`، `warehouse_id` ← `stock.warehouse`، `categ_id` ← `product.category`، `product_id` ← `product.product`، `pos_config_id` ← `pos.config`، `partner_id` ← `res.partner`، `department_id` ← `hr.department`
- **جداول تابعة:** `line_ids` → `gs.report.line`

### GOLDEN ERP report line — `gs.report.line` (الجدول `gs_report_line`)

- **مفاتيح خارجية:** `report_id` ← `gs.report` (cascade)

### GOLDEN ERP role — `gs.role` (الجدول `gs_role`)

- **مفاتيح خارجية:** `copied_from_id` ← `gs.role`، `group_id` ← `res.groups` (restrict)
- **جداول تابعة:** `permission_line_ids` → `gs.role.permission`، `user_role_ids` → `gs.user.role`
- **اختيار متعدد:** `implied_group_ids` ↔ `res.groups`، `access_ids` ↔ `ir.access`، `gs_menu_ids` ↔ `ir.ui.menu`
- **قواعد قاعدة البيانات:** `gs_role_code_unique`، `gs_role_gs_uuid_unique`

### GOLDEN ERP role permission — `gs.role.permission` (الجدول `gs_role_permission`)

- **مفاتيح خارجية:** `role_id` ← `gs.role` (cascade)، `permission_id` ← `gs.permission` (cascade)
- **قواعد قاعدة البيانات:** `gs_role_permission_role_permission_unique`

### Salary advance — `gs.salary.advance` (الجدول `gs_salary_advance`)

- **مفاتيح خارجية:** `employee_id` ← `hr.employee` (restrict)، `company_id` ← `res.company`، `payment_journal_id` ← `account.journal`، `move_id` ← `account.move`
- **جداول تابعة:** `deduction_ids` → `gs.payslip.advance`
- **حقول محسوبة مخزنة:** `company_id`، `installment`، `deducted`، `remaining`

### Segregation of duties policy — `gs.sod.policy` (الجدول `gs_sod_policy`)

- **مفاتيح خارجية:** `company_id` ← `res.company` (cascade)
- **قواعد قاعدة البيانات:** `gs_sod_policy_company_document_unique`، `gs_sod_policy_gs_uuid_unique`

### Table reservation — `gs.table.reservation` (الجدول `gs_table_reservation`)

- **مفاتيح خارجية:** `partner_id` ← `res.partner`، `floor_id` ← `restaurant.floor`، `table_id` ← `restaurant.table`، `company_id` ← `res.company`
- **حقول محسوبة مخزنة:** `date_end`
- **تحققات:** `_check_overlap`

### GOLDEN ERP role assignment — `gs.user.role` (الجدول `gs_user_role`)

- **مفاتيح خارجية:** `user_id` ← `res.users` (cascade)، `role_id` ← `gs.role` (restrict)، `granted_by_id` ← `res.users`
- **اختيار متعدد:** `company_ids` ↔ `res.company`
- **قواعد قاعدة البيانات:** `gs_user_role_user_role_unique`، `gs_user_role_gs_uuid_unique`، `gs_user_role_dates_order`

### GOLDEN ERP UUIDv7 key — `gs.uuid.mixin` (الجدول `gs_uuid_mixin`)


### جهاز نادل — `gs.waiter.device` (الجدول `gs_waiter_device`)

- **مفاتيح خارجية:** `config_id` ← `pos.config` (restrict)، `company_id` ← `res.company`، `user_id` ← `res.users` (restrict)
- **حقول محسوبة مخزنة:** `company_id`

## العمليات المجدولة

| العملية | النموذج | كل |
|---|---|---|
| Attendance: Process daily time rules | `hr.attendance` | 1 days |
| Attendance: Process weekly time rules | `hr.attendance` | 1 days |
| Discuss: sync channel last interest | `discuss.channel` | 1 days |
| GOLDEN ERP: تفعيل وإنهاء الأدوار المؤقتة | `gs.user.role` | 1 days |
| GOLDEN ERP: تنبيه الوثائق قبل انتهائها | `hr.employee` | 1 days |
| GOLDEN ERP: شاشات جديدة في مصفوفة الصلاحيات | `gs.permission` | 1 days |
| Geolocalize Partners | `res.partner` | 9999 months |
| Mail: End polls | `mail.poll` | 1 days |
| Payment: Run Processing | `payment.data` | 1 days |
| Resource: Clean up calendar attendances | `resource.calendar` | 1 months |
| Skills: Add an activity to employees with missing or expiring certifications | `hr.employee` | 1 days |
| Time Off: Generate Public Holidays | `resource.calendar.leaves` | 1 months |
| Time Off: Process daily time rules | `hr.leave` | 1 days |
| Time Off: Process weekly time rules | `hr.leave` | 1 days |
| أيام الإجازة المستحقة: يقوم بتحديث أيام الإجازة | `hr.leave.allocation` | 1 days |
| إجازة: إلغاء الإجازات غير الصالحة | `hr.leave` | 1 days |
| إرسال الفواتير تلقائياً | `account.move` | 1 days |
| إشعار: الإشعار بالرسائل المجدولة | `mail.message.schedule` | 1 hours |
| الأساس: التفريغ التلقائي للبيانات الداخلية | `ir.autovacuum` | 1 days |
| الأساس: حذف مستخدمي البوابة | `res.users.deletion` | 1 days |
| الإشعارات: حذف الإشعارات التي مضى عليها أكثر من 6 أشهر | `mail.notification` | 1 months |
| البريد: إرسال إشعارات الويب المنبثقة | `mail.push` | 1 days |
| البريد: منظم قائمة انتظار البريد الإلكتروني | `mail.mail` | 1 hours |
| البريد: نشر الرسائل التي تمت جدولتها | `mail.scheduled.message` | 1 days |
| التقويم: التذكير بالفعالية | `calendar.alarm_manager` | 1 days |
| التوريد: تشغيل المجدوِل | `stock.rule` | 1 days |
| الحساب: قم بترحيل مسودات القيود عندما تكون خاصية auto_post مُمَكّنة ويكون تاريخ المحاسبة حتى اليوم | `account.move` | 1 days |
| الحضور: الكشف عن حالات الغياب للموظفين | `hr.attendance` | 4 hours |
| الحضور: تسجيل خروج الموظفين تلقائياً | `hr.attendance` | 4 hours |
| الرسائل النصية القصيرة: منظم قائمة انتظار الرسائل | `sms.sms` | 24 hours |
| المستخدمين: الإخطار في حال وجود مستخدمين غير مسجلين | `res.users` | 1 days |
| المناقشة: إلغاء كتم صوت عضو القناة | `discuss.channel.member` | 1 days |
| الموارد البشرية: تطبيق مغادرة الموظفين | `hr.employee.departure` | 1 days |
| الناشر: تحديث التنبيه | `publisher_warranty.contract` | 1 weeks |
| تذكير الشراء | `purchase.order` | 1 days |
| حساب المخزون: إقفال تقييم المخزون | `res.company` | 1 days |
| رسائل البريد الإلكتروني الموجزة | `digest.digest` | 1 days |
| موظف الموارد البشرية: إشعار بانتهاء العقد أو تصريح العمل | `hr.employee` | 1 days |
| موظف الموارد البشرية: تحديث النسخة الحالية | `hr.employee` | 1 days |
| نقاط البيع: إنهاء الإيقاف المؤقت المنتهي للأصناف | `pos.snooze` | 1 days |
| نقاط البيع: الفوترة التلقائية للطلبات | `pos.session` | 10 minutes |
| نقاط البيع: معالجة مهام الطلبات | `pos.order` | 5 minutes |
