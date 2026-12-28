{
    "name": "GOLDEN ERP - License",
    "summary": "License keys for the GOLDEN ERP modules (per database, expiry, number of registers)",
    "version": "20.0.2.0.0",
    "category": "Hidden",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["base", "web"],
    "data": [
        "security/ir.access.csv",
        "views/gs_license_views.xml",
    ],
    "assets": {"web.assets_backend": ["gs_license/static/src/**/*"]},
    "post_init_hook": "post_init_hook",
    "installable": True,
}
