# Copyright GOLDEN ERP. Proprietary module.
"""GOLDEN ERP's Arabic wording on top of Odoo's own Arabic files.

Two parts, applied when Odoo reads its Arabic files, so nothing of Odoo itself is edited and
Odoo's updates keep the corrections:

1. data/gs_terms_ar.po - exact translations (PO format, kept out of i18n/ so Odoo does not load it as this module's own file). msgctxt names the Odoo module a text
   belongs to; an entry without msgctxt applies to every module. It also fills texts Odoo left
   untranslated.
2. terms.py - the unified dictionary of terms (الصنف، مجموعة الأصناف، الوصفة، الدور ...),
   applied word by word to every other Arabic text, so a term reads the same on every screen.
3. MENUS - names of single menus and choices, where one English word stands for two different screens.
"""
import os
import re

from . import terms

_PO = os.path.join(os.path.dirname(__file__), "data", "gs_terms_ar.po")
_ENTRY = re.compile(r'(?:msgctxt ((?:"(?:[^"\\]|\\.)*"\s*)+))?msgid ((?:"(?:[^"\\]|\\.)*"\s*)+)msgstr ((?:"(?:[^"\\]|\\.)*"\s*)+)')


def _join(block):
    parts = re.findall(r'"((?:[^"\\]|\\.)*)"', block or "")
    text = "".join(parts)
    return text.replace('\\"', '"').replace("\\n", "\n").replace("\\t", "\t").replace("\\\\", "\\")


def _load():
    exact, by_module = {}, {}
    try:
        with open(_PO, encoding="utf-8") as f:
            data = f.read()
    except OSError:
        return exact, by_module
    for ctx, mid, mstr in _ENTRY.findall(data):
        src, value, module = _join(mid), _join(mstr), _join(ctx) or None
        if not src or not value:
            continue
        exact[(module, src)] = value
        if module:
            by_module.setdefault(module, {})[src] = value
    return exact, by_module


EXACT, _BY_MODULE = _load()

MENUS = {
    "account.menu_action_account_payments_receivable": "سندات القبض",
    "account.menu_action_account_payments_payable": "سندات الصرف",
    "account.selection__account_payment__payment_type__inbound": "قبض",
    "account.selection__account_payment__payment_type__outbound": "صرف",
}


def _exact(src, module):
    return EXACT.get((module, src)) or EXACT.get((None, src))


def fix(src, value, module=None, lang="ar"):
    """Return the Arabic GOLDEN ERP shows for one translation."""
    if not lang or not lang.startswith("ar"):
        return value
    hit = _exact(src or "", module)
    if hit:
        return hit
    if not value:
        return value
    return terms.apply(src or "", value, module)


def extra(module):
    """Texts of this module that Odoo leaves untranslated and GOLDEN ERP translates."""
    return dict(_BY_MODULE.get(module, {}))
