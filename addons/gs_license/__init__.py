from . import models


def post_init_hook(env):
    """Nothing to prepare: GOLDEN ERP has no free trial, it works once a key is entered."""
