from . import models

READY = [("محلي", 4, "none", "dine_in"), ("سفري", 3, "none", "takeaway"), ("توصيل", 2, "address", "delivery")]


def post_init_hook(env):
    """Sale types: Odoo's ready ones get their kind; a company with none gets محلي، سفري، توصيل."""
    presets = env["pos.preset"].search([])
    if presets:
        presets._gs_guess_kind()
        return
    env["pos.preset"].create([{"name": n, "color": c, "identification": ident, "gs_kind": k} for n, c, ident, k in READY])
