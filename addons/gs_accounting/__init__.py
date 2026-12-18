from . import models
from .arabic_names import apply_arabic_names


def post_init_hook(env):
    """Show the full accounting features (journal entries, ledgers, reports) to the
    administrator and to the accounting managers."""
    group = env.ref("account.group_account_user")
    managers = env.ref("account.group_account_manager").sudo()
    users = env.ref("base.user_admin")
    for fname in ("all_user_ids", "user_ids", "users"):
        if fname in managers._fields:
            users |= managers[fname]
            break
    field = "group_ids" if "group_ids" in env["res.users"]._fields else "groups_id"
    for user in users.filtered(lambda u: not u.share):
        user.sudo().write({field: [(4, group.id)]})
    if env.company.chart_template:
        apply_arabic_names(env)
