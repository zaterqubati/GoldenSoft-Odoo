{
    "name": "GOLDEN ERP - Purchases",
    "summary": "Purchases for the restaurant: vendors, purchase requests and vendor quotes, purchase orders, "
               "receiving into stock, purchase invoices and returns, vendor payments; stock, accounting and "
               "recipe costs follow by themselves",
    "version": "20.0.1.0.0",
    "category": "Inventory/Purchase",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["purchase_stock", "purchase_requisition", "stock_account", "gs_access", "gs_accounting", "gs_home"],
    "data": [
        "data/gs_purchase_permissions.xml",
        "data/gs_purchase_role.xml",
        "views/menus.xml",
        "views/purchase_order_views.xml",
        "data/gs_purchase_rights.xml",
    ],
    "post_init_hook": "post_init_hook",
    "installable": True,
}
