# Copyright GOLDEN ERP. Proprietary module.
import hashlib
import logging
import os

from odoo import api, models

from .. import glossary, terms

_logger = logging.getLogger(__name__)
_PARAM = "gs_arabic.words"


def _fingerprint():
    digest = hashlib.sha256()
    for path in (glossary._PO, os.path.abspath(terms.__file__), os.path.abspath(glossary.__file__)):
        with open(path, "rb") as f:
            digest.update(f.read())
    return digest.hexdigest()[:16]


class IrModuleModule(models.Model):
    _inherit = "ir.module.module"

    @api.model
    def _gs_reload_arabic(self, force=False):
        """Reload Odoo's Arabic names of menus, fields and views with the glossary.

        Runs when the module is installed, and on every update whose words changed: an update of
        GOLDEN ERP updates only its own modules, so without this a restaurant that already has the
        system would keep the old words. Nothing is touched when the words are the same."""
        me = self.env.ref("base.module_gs_arabic", raise_if_not_found=False)
        if not force and (not me or me.state != "to upgrade"):
            return False
        params = self.env["ir.config_parameter"].sudo()
        words = _fingerprint()
        if not force and params.get_str(_PARAM) == words:
            return False
        langs = [code for code, _name in self.env["res.lang"].get_installed() if code.startswith("ar")]
        if langs:
            mods = self.search([("state", "in", ("installed", "to upgrade")), ("name", "not like", "gs\\_%")])
            _logger.info("gs_arabic: reloading Arabic wording of %s modules", len(mods))
            mods._update_translations(langs, overwrite=True)
        self._gs_name_records(langs)
        params.set_str(_PARAM, words)
        return True

    @api.model
    def _gs_name_records(self, langs):
        """Records Odoo creates in English when it is installed, with no Arabic file of their own."""
        if "stock.picking.type" in self.env:
            for kind in self.env["stock.picking.type"].sudo().with_context(active_test=False, lang="en_US").search(
                    [("name", "=", "PoS Orders")]):
                for lang in langs:
                    kind.with_context(lang=lang).name = "مبيعات الكاشير"
