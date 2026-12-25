# Copyright Golden Soft. Proprietary module.
"""Plug the glossary into the two places Odoo reads its Arabic files:
words of screens and buttons (code translations) and names of menus, fields
and views (loaded into the database when a module is installed or updated)."""
import logging

from odoo.tools import translate

from . import glossary

_logger = logging.getLogger(__name__)
_CT = translate.CodeTranslations
_TI = translate.TranslationImporter

if not getattr(_CT, "_gs_arabic", False):
    _orig_code = _CT._get_code_translations

    def _get_code_translations(module_name, lang, filter_func):
        tr = _orig_code(module_name, lang, filter_func)
        if lang and lang.startswith("ar"):
            tr = {src: glossary.fix(src, value, module_name, lang) for src, value in tr.items()}
            for src, value in glossary.extra(module_name).items():
                tr.setdefault(src, value)
        return tr

    _CT._get_code_translations = staticmethod(_get_code_translations)
    _CT._gs_arabic = True

    _orig_load = _TI._load

    def _load(self, reader, lang, xmlids=None):
        def rows():
            for row in reader:
                if (row.get("lang") or lang or "").startswith("ar"):
                    fixed = glossary.fix(row.get("src"), row.get("value") or "", row.get("module"), "ar")
                    if fixed != (row.get("value") or ""):
                        row = dict(row, value=fixed)
                yield row
        return _orig_load(self, rows(), lang, xmlids=xmlids)

    _TI._load = _load
    # Words read before this module was loaded are read again.
    translate.code_translations.python_translations.clear()
    translate.code_translations.web_translations.clear()


def post_init_hook(env):
    """Reload Odoo's Arabic names of menus, fields and views with the glossary
    (the same thing as Settings > Languages > Update)."""
    langs = [code for code, _name in env["res.lang"].get_installed() if code.startswith("ar")]
    if not langs:
        return
    mods = env["ir.module.module"].search([("state", "=", "installed"), ("name", "not like", "gs\\_%")])
    _logger.info("gs_arabic: reloading Arabic wording of %s modules", len(mods))
    mods._update_translations(langs, overwrite=True)
