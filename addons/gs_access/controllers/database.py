# Copyright Golden Soft. Proprietary module.
"""Odoo's database manager (create, copy, back up, delete every database) answers "not found" when it
is switched off (list_db = False, as the installer sets it). Odoo itself already refuses its operations
then, but still shows the page with the database names and its forms."""
import functools

from werkzeug.exceptions import NotFound

from odoo import http
from odoo.tools import config
from odoo.addons.web.controllers.database import Database


def _guard(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if not config["list_db"]:
            raise NotFound()
        return func(*args, **kwargs)
    return wrapper


class GsDatabase(Database):

    @http.route("/web/database/manager", type="http", auth="none")
    @_guard
    def manager(self, **kw):
        return super().manager(**kw)

    @http.route("/web/database/selector", type="http", auth="none")
    @_guard
    def selector(self, **kw):
        return super().selector(**kw)
