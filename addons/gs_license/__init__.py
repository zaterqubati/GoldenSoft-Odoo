from . import models


def post_init_hook(env):
    from odoo import fields
    from .models.gs_license import get_param, set_param
    if not get_param(env, "gs_license.trial_start"):
        set_param(env, "gs_license.trial_start", fields.Date.to_string(fields.Date.today()))
