{
    "name": "Golden Soft - Waiter App",
    "summary": "Waiters' phones: pair once with a code, then work with the employee PIN; orders reach the kitchen as from the register, and the waiter is told when they are ready",
    "version": "20.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Golden Soft",
    "license": "OPL-1",
    "depends": ["pos_restaurant", "pos_hr", "gs_access", "gs_pos_kds"],
    "data": ["security/ir.access.csv", "views/waiter_views.xml"],
    "assets": {
        "point_of_sale._assets_pos": [
            "gs_waiter/static/src/app/waiter.js",
            "gs_waiter/static/src/app/waiter.scss",
        ],
    },
    "installable": True,
}
