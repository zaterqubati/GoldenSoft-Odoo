import logging

from . import models

_logger = logging.getLogger(__name__)


def post_init_hook(env):
    """Settings a restaurant needs, chosen once when purchases are installed.

    - each purchase raises the material's cost to the average of what was paid (average cost),
      so recipe and dish costs follow the latest purchases;
    - a purchase invoice is for the quantities received, not the quantities ordered.
    """
    for company in env["res.company"].search([]):
        if "cost_method" in company._fields and company.cost_method == "standard":
            company.cost_method = "average"
            _logger.info("GOLDEN ERP purchases: %s now uses average cost", company.name)
    categories = env["product.category"].with_context(active_test=False).search([("property_cost_method", "=", "standard")])
    if categories:
        categories.property_cost_method = "average"
        _logger.info("GOLDEN ERP purchases: %s categories now use average cost", len(categories))
    env["ir.default"].set("product.template", "purchase_method", "receive")
