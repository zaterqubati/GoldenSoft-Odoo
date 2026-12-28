# odoo shell: the CI database gets the CI's own license key (from the GS_CI_LICENSE secret)
import os
from odoo.addons.gs_license.models.gs_license import set_param
key = os.environ.get("GS_CI_LICENSE", "").strip()
set_param(env, "database.uuid", "golden-erp-ci-0b6e4c1a")
if key:
    env["gs.license"]._set_key(key)
env.cr.commit()
print("SETUPL", env["gs.license"].with_context(gs_license_real=True)._status()["state"])
