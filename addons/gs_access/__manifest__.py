{
    "name": "Golden Soft - Users, roles and permissions",
    "summary": "Ready roles that can be copied and edited, a permission per operation and screen, "
               "role assignment per branch with an end date, UUIDv7 keys (batch 1 of the access system)",
    "version": "20.0.1.0.0",
    "category": "Administration",
    "author": "Golden Soft",
    "license": "OPL-1",
    "depends": ["point_of_sale", "account", "hr", "stock"],
    "data": [
        "security/gs_access_groups.xml",
        "security/ir.access.csv",
        "data/gs_permissions.xml",
        "data/gs_roles.xml",
        "data/gs_access_cron.xml",
        "data/gs_scope_restrictions.xml",
        "data/gs_audit_rules.xml",
        "views/gs_access_views.xml",
        "views/gs_audit_views.xml",
        "views/gs_security_views.xml",
    ],
    "post_init_hook": "post_init_hook",
    "installable": True,
}
