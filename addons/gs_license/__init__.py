from . import models


def post_init_hook(env):
    params = env["ir.config_parameter"].sudo()
    if not params.get_param("gs_license.trial_start"):
        from odoo import fields
        params.set_param("gs_license.trial_start", fields.Date.to_string(fields.Date.today()))
