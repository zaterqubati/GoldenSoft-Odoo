{
    "name": "GOLDEN ERP - Main screen",
    "summary": "A main screen like classic Arabic ERPs: the systems as a tree on the side, each branch "
               "opening its real screen, favourites and recently opened screens",
    "version": "20.0.1.7.0",
    "category": "Hidden",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["web", "base_setup"],
    "data": ["views/home_views.xml", "views/gs_print_layout.xml"],
    "assets": {
        "web._assets_primary_variables": [("prepend", "gs_home/static/src/brand/primary_variables.scss")],
        "web.assets_backend": ["gs_home/static/src/home/**/*", "gs_home/static/src/onyx/**/*", "gs_home/static/src/ribbon/**/*", "gs_home/static/src/layout/**/*"],
    },
    "installable": True,
}
