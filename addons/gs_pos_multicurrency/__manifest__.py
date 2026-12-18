# Copyright Golden Soft. Proprietary module, see LICENSE.
{
    "name": "Golden Soft - POS Mixed Currency Cash",
    "summary": "Pay one POS order in several currencies, give change in the base currency, "
               "and count the cash drawer per currency at closing.",
    "version": "20.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Golden Soft",
    "license": "OPL-1",
    "depends": ["point_of_sale", "gs_license"],
    "data": [
        "security/ir.access.csv",
        "views/res_config_settings_views.xml",
        "views/pos_session_views.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "gs_pos_multicurrency/static/src/app/**/*",
        ],
    },
    "installable": True,
    "application": False,
}
