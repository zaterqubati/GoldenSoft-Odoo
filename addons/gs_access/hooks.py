def post_init_hook(env):
    env["gs.sod.policy"]._gs_create_defaults(env["res.company"].search([]))
    env["gs.permission"]._gs_generate_catalog()
