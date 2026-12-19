from . import models


def post_init_hook(env):
    for company in env["res.company"].search([]):
        if company.chart_template:
            company.gs_payroll_setup_accounts()
