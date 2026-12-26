{
    "name": "GOLDEN ERP - License",
    "summary": "License keys for the GOLDEN ERP modules (per database, expiry, number of registers)",
    "version": "20.0.1.0.0",
    "category": "Hidden",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["base"],
    "data": [
        "security/ir.access.csv",
        "views/gs_license_views.xml",
    ],
    "post_init_hook": "post_init_hook",
    "installable": True,
}
