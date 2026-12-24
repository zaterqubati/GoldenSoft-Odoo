# Copyright Golden Soft. Proprietary module.
from . import models


def post_init_hook(env):
    # Number the register's items that have no number yet; numbers already given are kept.
    env["product.template"].gs_number_pos_products()
