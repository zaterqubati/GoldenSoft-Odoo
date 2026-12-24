{
    "name": "Golden Soft - Item numbers at the register",
    "summary": "The cashier types an item's number (or 3*12 for three of item 12) and presses Enter "
               "instead of tapping it; items get numbers by category",
    "version": "20.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Golden Soft",
    "license": "OPL-1",
    "depends": ["point_of_sale"],
    "data": ["data/actions.xml"],
    "assets": {"point_of_sale._assets_pos": ["gs_pos_quick_code/static/src/app/**/*"]},
    "post_init_hook": "post_init_hook",
    "installable": True,
}
