# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
import hashlib
import hmac
import secrets

from odoo import Command, api, fields, models
from odoo.exceptions import UserError, ValidationError

from odoo.addons.gs_license.models.gs_license import get_param, set_param

KITCHEN_STATES = {"new": "received", "preparing": "preparing", "ready": "ready", "served": "picked_up"}


class PosOrder(models.Model):
    _inherit = "pos.order"

    gs_external_ref = fields.Char("رقم الطلب في تطبيق التوصيل", index=True, copy=False)
    gs_delivery_address = fields.Char("عنوان التوصيل", copy=False)

    _gs_external_ref_unique = models.Constraint("unique(gs_external_ref)", "رقم طلب التوصيل مكرر.")

    # ------------------------------------------------------------------ API
    @api.model
    def _gs_api_check_token(self, token):
        stored = get_param(self.env, "gs_delivery.token_hash")
        if not stored or not token:
            return False
        return hmac.compare_digest(stored, hashlib.sha256(token.encode()).hexdigest())

    @api.model
    def _gs_api_config(self):
        config = self.env["pos.config"].browse(int(get_param(self.env, "gs_delivery.config_id", 0) or 0)).exists()
        if not config:
            config = self.env["pos.config"].search([("module_pos_restaurant", "=", True)], limit=1)
        return config

    @api.model
    def _gs_api_menu_domain(self, config):
        domain = [("available_in_pos", "=", True), ("sale_ok", "=", True),
                  ("company_id", "in", (False, config.company_id.id))]
        if config.limit_categories and config.iface_available_categ_ids:
            domain.append(("pos_categ_ids", "in", config.iface_available_categ_ids.ids))
        return domain

    @api.model
    def _gs_api_orders_domain(self, config, ref):
        """The API only ever sees its own delivery orders, of its own register and company."""
        return [("gs_external_ref", "=", ref), ("company_id", "=", config.company_id.id),
                ("config_id", "=", config.id)]

    @api.model
    def _gs_api_menu(self):
        config = self._gs_api_config()
        self = self.with_context(allowed_company_ids=config.company_id.ids)
        # names without the item number ([104] ...): the number comes as its own field
        products = self.env["product.product"].with_context(display_default_code=False).search(self._gs_api_menu_domain(config))
        categories = products.pos_categ_ids
        return {
            "currency": config.currency_id.name,
            "categories": [{"id": c.id, "name": c.name, "sequence": c.sequence} for c in categories.sorted("sequence")],
            "products": [{"id": p.id, "name": p.display_name, "price": p.lst_price, "code": p.default_code or "",
                          "category_ids": p.pos_categ_ids.ids} for p in products],
        }

    @api.model
    def _gs_api_create(self, data):
        """Creates a delivery order on the open register and sends it to the kitchen."""
        self.env["gs.license"]._check("استقبال طلبات التوصيل")
        ref = str(data.get("external_ref") or "").strip()
        lines = data.get("lines") or []
        if not ref or not lines:
            raise ValidationError("external_ref and lines are required")
        config = self._gs_api_config()
        existing = self.search(self._gs_api_orders_domain(config, ref), limit=1)
        if existing:
            return existing._gs_api_status()
        if self.search_count([("gs_external_ref", "=", ref)]):
            raise ValidationError("external_ref already used")
        # API calls come without a user: work in the restaurant's company
        self = self.with_context(allowed_company_ids=config.company_id.ids)
        session = config.current_session_id
        if not session or session.state != "opened":
            raise UserError("register_closed")
        customer = data.get("customer") or {}
        partner = self._gs_api_partner(customer, config)
        order_lines, total = [], 0.0
        Product = self.env["product.product"]
        menu = self._gs_api_menu_domain(config)
        for item in lines:
            product = Product.search([("id", "=", int(item.get("product_id") or 0))] + menu, limit=1)
            qty = float(item.get("qty") or 0)
            if not product or qty <= 0:
                raise ValidationError(f"invalid line: {item}")
            price = product.lst_price                     # prices always come from Odoo, never from the app
            taxes = product.taxes_id.filtered(lambda t: t.company_id == config.company_id)
            res = taxes.compute_all(price, config.currency_id, qty, product=product, partner=partner)
            total += res["total_included"]
            order_lines.append(Command.create({
                "product_id": product.id, "qty": qty, "price_unit": price, "note": item.get("note") or "",
                "price_subtotal": res["total_excluded"], "price_subtotal_incl": res["total_included"],
                "tax_ids": [Command.set(taxes.ids)],
            }))
        preset = self.env.ref("pos_restaurant.pos_delivery_preset", raise_if_not_found=False)
        vals = {
            "amount_total": total, "amount_tax": 0.0, "amount_paid": 0.0, "amount_return": 0.0,
            "state": "draft", "date_order": fields.Datetime.to_string(fields.Datetime.now()),
            "company_id": config.company_id.id, "session_id": session.id, "partner_id": partner.id,
            "lines": order_lines, "payment_ids": [],
            "internal_note": " | ".join(x for x in ("تطبيق التوصيل #" + ref, data.get("note") or "") if x),
        }
        if preset and "preset_id" in self._fields and preset in config.available_preset_ids:
            vals["preset_id"] = preset.id
        result = self.sync_from_ui([vals])
        order = self.browse(result["pos.order"][0]["id"])
        order.write({"gs_external_ref": ref, "gs_delivery_address": customer.get("address") or ""})
        self.env["pos.prep.order"].update_last_order_change(order)     # straight to the kitchen screen
        return order._gs_api_status()

    @api.model
    def _gs_api_partner(self, customer, config):
        phone = (customer.get("phone") or "").strip()
        Partner = self.env["res.partner"]
        partner = Partner.search([("phone", "=", phone), ("company_id", "in", (False, config.company_id.id)),
                                  ("is_company", "=", False), ("user_ids", "=", False)], limit=1) if phone else Partner
        vals = {k: v for k, v in {"name": customer.get("name") or phone or "عميل التوصيل", "phone": phone or False,
                                   "street": customer.get("address") or False}.items() if v}
        if partner:
            if customer.get("address"):
                partner.street = customer["address"]
            return partner
        return Partner.create(vals)

    @api.model
    def _gs_api_get(self, ref):
        order = self.search(self._gs_api_orders_domain(self._gs_api_config(), ref), limit=1)
        return order._gs_api_status() if order else None

    def _gs_api_status(self):
        self.ensure_one()
        preps = self.prep_order_ids
        kitchen = "received"
        if preps:
            order_rank = ["new", "preparing", "ready", "served"]
            worst = min((p.gs_state or "new" for p in preps), key=order_rank.index)
            kitchen = KITCHEN_STATES[worst]
        state = {"draft": "open", "paid": "paid", "done": "paid", "invoiced": "paid", "cancel": "cancelled"}.get(
            self.state, self.state)
        return {"id": self.id, "external_ref": self.gs_external_ref, "name": self.pos_reference or self.name,
                "number": self.tracking_number, "state": state, "kitchen": kitchen,
                "total": self.amount_total, "currency": self.currency_id.name}

    @api.model
    def _gs_api_cancel(self, ref):
        config = self._gs_api_config()
        self = self.with_context(allowed_company_ids=config.company_id.ids)
        order = self.search(self._gs_api_orders_domain(config, ref), limit=1)
        if not order:
            return None
        if order.state != "draft":
            raise UserError("not_cancellable")
        for line in order.lines:
            line.qty = 0
        self.env["pos.prep.order"].update_last_order_change(order)     # the kitchen sees it cancelled
        order.write({"state": "cancel"})
        return order._gs_api_status()


class GsDeliverySettings(models.TransientModel):
    _name = "gs.delivery.settings"
    _description = "Delivery app connection"

    config_id = fields.Many2one("pos.config", string="الكاشير الذي يستقبل الطلبات",
                                default=lambda s: s.env["pos.order"]._gs_api_config())
    token = fields.Char("مفتاح الربط الجديد", readonly=True)
    has_token = fields.Boolean(compute="_compute_has_token", string="يوجد مفتاح")
    base_url = fields.Char("عنوان الربط", compute="_compute_has_token")

    def _compute_has_token(self):
        url = get_param(self.env, "web.base.url", "")
        for s in self:
            s.has_token = bool(get_param(self.env, "gs_delivery.token_hash"))
            s.base_url = f"{url}/gs/api/v1"

    def action_save(self):
        set_param(self.env, "gs_delivery.config_id", str(self.config_id.id or ""))
        return {"type": "ir.actions.act_window_close"}

    def action_new_token(self):
        """A new key (the old one stops working). Shown once; only its hash is kept."""
        self.ensure_one()
        token = "gsd_" + secrets.token_urlsafe(32)
        set_param(self.env, "gs_delivery.token_hash", hashlib.sha256(token.encode()).hexdigest())
        set_param(self.env, "gs_delivery.config_id", str(self.config_id.id or ""))
        self.token = token
        return {"type": "ir.actions.act_window", "res_model": self._name, "res_id": self.id,
                "view_mode": "form", "target": "new"}
