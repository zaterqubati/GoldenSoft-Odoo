{
    "name": "Golden Soft - Promotions",
    "summary": "Odoo's offers, coupons and loyalty at the register, plus offers limited to days and hours "
               "(happy hour, e.g. every Thursday and Friday 15:00-18:00)",
    "version": "20.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Golden Soft",
    "license": "OPL-1",
    "depends": ["pos_loyalty", "gs_access_pos"],
    "data": ["views/promotion_views.xml"],
    "assets": {"point_of_sale._assets_pos": ["gs_promotions/static/src/app/**/*"]},
    "installable": True,
}
