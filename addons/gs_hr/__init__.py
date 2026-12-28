from . import models


def post_init_hook(env):
    """Employees already there get their number, in the order they were added."""
    for emp in env["hr.employee"].with_context(active_test=False).search([("gs_code", "=", False)], order="id"):
        emp.gs_code = env["ir.sequence"].next_by_code("gs.hr.employee") or str(emp.id)
