# odoo shell (a test copy): read everything the documentation needs, change nothing.
# Writes /out/docs/inventory.json: menus, the screens they open, every field and button of each screen,
# the models behind them, their checks, access rights, reports, scheduled jobs, the installed modules.
import inspect
import json
import os
import re
from lxml import etree

os.makedirs("/out/docs", exist_ok=True)
admin = env.ref("base.user_admin")
E = env(user=admin.id, context={"lang": "ar_001"})
EN = env(user=admin.id, context={"lang": "en_US"})


def safe(fn, default=None):
    try:
        return fn()
    except Exception as e:
        print("SAFE", str(e)[:120])
        return default


def doc_of(model, name):
    try:
        fn = getattr(type(model), name, None)
        if fn is None:
            return None
        d = inspect.getdoc(fn) or ""
        src = inspect.getsourcefile(fn) or ""
        return {"doc": d[:600], "file": re.sub(r".*/(odoo/addons|extra-addons)/", "", src),
                "module": src.split("/addons/")[-1].split("/")[0] if "/addons/" in src else ""}
    except Exception:
        return None


def default_of(model, fname):
    try:
        v = model.default_get([fname]).get(fname)
        if isinstance(v, (list, tuple)) and v and isinstance(v[0], (list, tuple)):
            return None
        if isinstance(v, int) and model._fields[fname].type == "many2one":
            rec = env[model._fields[fname].comodel_name].browse(v).exists()
            return rec.display_name if rec else v
        return v
    except Exception:
        return None


FIELD_CACHE = {}


def model_info(mname):
    if mname in FIELD_CACHE:
        return FIELD_CACHE[mname]
    M = E[mname]
    MEN = EN[mname]
    fields = {}
    for fname, f in M._fields.items():
      try:
        fe = MEN._fields[fname]
        info = {
            "type": f.type, "string": safe(lambda: f._description_string(E), f.string) or f.string, "string_en": fe._description_string(EN) if hasattr(fe, "_description_string") else fe.string,
            "help": (f._description_help(E) if hasattr(f, "_description_help") else f.help) or "",
            "required": bool(f.required), "readonly": bool(f.readonly), "store": bool(f.store),
            "relation": getattr(f, "comodel_name", None) or None,
            "compute": f.compute if isinstance(f.compute, str) else (f.compute.__name__ if f.compute else None),
            "related": ".".join(f.related) if isinstance(f.related, (list, tuple)) else (f.related or None),
            "module": ",".join(sorted(getattr(f, "_modules", ()) or ())) if getattr(f, "_modules", None) else "",
            "index": bool(getattr(f, "index", False)),
        }
        if f.type == "selection":
            try:
                info["selection"] = [[k, v] for k, v in (f._description_selection(E) or [])]
            except Exception:
                info["selection"] = []
        if f.type in ("many2one", "one2many", "many2many") and f.type == "one2many":
            info["inverse"] = f.inverse_name
        if f.type == "many2one":
            info["ondelete"] = f.ondelete
        fields[fname] = info
      except Exception as e:
        print("FIELD", mname, fname, str(e)[:100])
    cons = []
    try:
        methods = list(M._constraint_methods)
    except Exception:
        methods = []
    for meth in methods:
      try:
        cons.append({"name": meth.__name__, "fields": list(getattr(meth, "_constrains", []) or []) if not callable(getattr(meth, "_constrains", None)) else [],
                     "doc": (inspect.getdoc(meth) or "")[:500],
                     "file": re.sub(r".*/(odoo/addons|extra-addons)/", "", inspect.getsourcefile(meth) or "")})
      except Exception as e:
        print("CONS", mname, str(e)[:100])
    sql = []
    try:
        for n, obj in (getattr(type(M), "_table_objects", None) or {}).items():
            sql.append([n, str(getattr(obj, "definition", "") or getattr(obj, "_definition", "")), str(getattr(obj, "message", "") or "")])
    except Exception:
        pass
    try:
        for t in getattr(M, "_sql_constraints", []) or []:
            sql.append([t[0], t[1], t[2] if isinstance(t[2], str) else str(t[2])])
    except Exception:
        pass
    try:
        for name, obj in type(M).__dict__.items():
            pass
    except Exception:
        pass
    acl, rules = [], []
    Acc = E["ir.access"].sudo() if "ir.access" in env else E["ir.model.access"].sudo()
    for x in Acc.search([("model_id.model", "=", mname)]):
      try:
        g = x.group_id
        item = {"group": g.display_name or "الجميع", "group_xmlid": g.get_external_id().get(g.id, "") if g else "",
                "read": bool(getattr(x, "for_read", getattr(x, "perm_read", False))),
                "write": bool(getattr(x, "for_write", getattr(x, "perm_write", False))),
                "create": bool(getattr(x, "for_create", getattr(x, "perm_create", False))),
                "unlink": bool(getattr(x, "for_unlink", getattr(x, "perm_unlink", False))),
                "domain": getattr(x, "domain", None) or "", "kind": getattr(x, "kind", "") or "", "name": x.name if "name" in x._fields else ""}
        if item["domain"] and item["domain"] not in ("[]", "[(1, '=', 1)]"):
            rules.append({"name": item["name"], "groups": [item["group"]], "domain": item["domain"], "kind": item["kind"]})
        acl.append(item)
      except Exception as e:
        print("ACL", mname, str(e)[:100])
    autos = safe(lambda: [{"name": a.name, "trigger": a.trigger} for a in E["base.automation"].sudo().search([("model_id.model", "=", mname)])]
                 if "base.automation" in env else [], [])
    mrec = E["ir.model"].sudo().search([("model", "=", mname)], limit=1)
    res = safe(lambda: {"model": mname, "name": mrec.name, "name_en": EN["ir.model"].sudo().browse(mrec.id).name, "table": getattr(M, "_table", ""),
           "transient": getattr(M, "_transient", False), "abstract": getattr(M, "_abstract", False), "modules": mrec.modules, "order": getattr(M, "_order", ""),
           "rec_name": getattr(M, "_rec_name", None), "inherit": safe(lambda: [c for c in getattr(type(M), "_inherit_module", None) or []] or [b._name for b in type(M).__bases__ if getattr(b, "_name", None) and b._name != mname][:8], []),
           "fields": fields, "constraints": cons, "sql_constraints": sql, "acl": acl, "rules": rules, "automations": autos,
           "states": fields.get("state", {}).get("selection", [])})
    if res is None:
        res = {"model": mname, "name": mrec.name, "name_en": "", "table": "", "transient": False, "abstract": False,
               "modules": mrec.modules, "order": "", "rec_name": "", "inherit": [], "fields": fields, "constraints": cons,
               "sql_constraints": sql, "acl": acl, "rules": rules, "automations": autos, "states": fields.get("state", {}).get("selection", [])}
    FIELD_CACHE[mname] = res
    return res


def parse_arch(arch, M):
    root = etree.fromstring(arch)
    items, buttons, pages, groups = [], [], [], []
    for el in root.iter():
        if el.tag == "field" and el.getparent() is not None:
            # only the screen's own fields, not those of a sub-list inside it
            anc = [a.tag for a in el.iterancestors()]
            inner = anc.count("list") + anc.count("kanban") + anc.count("form") - (1 if root.tag in ("form", "list", "kanban") else 0)
            name = el.get("name")
            f = M._fields.get(name)
            items.append({"name": name, "label": el.get("string") or (safe(lambda: f._description_string(E), f.string) if f else name), "widget": el.get("widget"),
                          "invisible": el.get("invisible") or el.get("column_invisible"), "required": el.get("required"),
                          "readonly": el.get("readonly"), "groups": el.get("groups"), "nested": inner > 0,
                          "page": next((a.get("string") for a in el.iterancestors() if a.tag == "page"), None),
                          "group": next((a.get("string") for a in el.iterancestors() if a.tag == "group" and a.get("string")), None)})
        elif el.tag == "button":
            name = el.get("name")
            info = {"name": name, "string": el.get("string") or (el.text or "").strip() or el.get("title") or el.get("aria-label") or "",
                    "type": el.get("type"), "invisible": el.get("invisible"), "confirm": el.get("confirm"),
                    "groups": el.get("groups"), "class": el.get("class") or "", "icon": el.get("icon"),
                    "in_header": any(a.tag == "header" for a in el.iterancestors())}
            if el.get("type") == "object" and name:
                info["code"] = doc_of(M, name)
            elif el.get("type") == "action" and name:
                try:
                    xmlid = name.strip("%()d")
                    act = env.ref(xmlid, raise_if_not_found=False) if "." in xmlid else E["ir.actions.actions"].browse(int(xmlid)).exists()
                    if act:
                        info["opens"] = act.sudo().name
                except Exception:
                    pass
            buttons.append(info)
        elif el.tag == "page":
            pages.append(el.get("string"))
        elif el.tag == "group" and el.get("string"):
            groups.append(el.get("string"))
    header = None
    sb = root.find(".//header/field[@widget='statusbar']")
    if sb is not None:
        header = {"field": sb.get("name"), "visible": sb.get("statusbar_visible")}
    return {"fields": items, "buttons": buttons, "pages": pages, "groups": groups, "statusbar": header,
            "editable": root.get("editable"), "create": root.get("create"), "delete": root.get("delete")}


Menu = E["ir.ui.menu"]
visible = Menu.search([])
menus = []
screens = {}
models = set()


def path_of(m):
    names, x = [], m
    while x:
        names.append(x.name)
        x = x.parent_id
    return " / ".join(reversed(names))


for m in visible:
    if m.child_id.filtered(lambda c: c in visible) or not m.action:
        continue
    a = m.action
    item = {"id": m.id, "xmlid": m.get_external_id().get(m.id, ""), "path": path_of(m),
            "groups": m.groups_id.mapped("display_name") if "groups_id" in m._fields else m.group_ids.mapped("display_name"),
            "action_type": a._name, "action_id": a.id, "action": a.sudo().name}
    mx = EN["ir.ui.menu"].browse(m.id)
    names, x = [], mx
    while x:
        names.append(x.name)
        x = x.parent_id
    item["path_en"] = " / ".join(reversed(names))
    if a._name == "ir.actions.act_window":
        act = a.sudo()
        item.update({"model": act.res_model, "view_mode": act.view_mode, "domain": act.domain, "context": act.context,
                     "help": re.sub("<[^>]+>", " ", act.help or "").strip()[:400], "target": act.target})
        models.add(act.res_model)
        key = act.id
        if key not in screens:
            M = E[act.res_model]
            views = {}
            types = [v for v in (act.view_mode or "list,form").split(",")] + ["search"]
            for vt in dict.fromkeys(types):
                try:
                    vid = False
                    for v in act.view_ids:
                        if v.view_mode == vt:
                            vid = v.view_id.id
                    if vt == "search" and act.search_view_id:
                        vid = act.search_view_id.id
                    r = M.get_views([(vid, vt)])
                    arch = r["views"][vt]["arch"]
                    views[vt] = parse_arch(arch, M)
                    if vt == "search":
                        root = etree.fromstring(arch)
                        views[vt] = {"filters": [{"name": f.get("name"), "string": f.get("string"), "domain": f.get("domain")} for f in root.iter("filter") if f.get("string")],
                                     "fields": [{"name": f.get("name"), "string": f.get("string") or (M._fields[f.get("name")].string if f.get("name") in M._fields else "")} for f in root.iter("field")],
                                     "groupby": [f.get("string") for f in root.iter("filter") if "group_by" in (f.get("context") or "")]}
                except Exception as e:
                    views[vt] = {"error": str(e)[:200]}
            try:
                count = M.search_count([])
            except Exception:
                count = None
            # defaults of the fields shown on the form
            defaults = {}
            for fi in views.get("form", {}).get("fields", []):
                if fi["name"] in M._fields and not fi["nested"]:
                    dv = default_of(M, fi["name"])
                    if dv not in (None, False, "", []):
                        defaults[fi["name"]] = dv if isinstance(dv, (str, int, float, bool)) else str(dv)
            screens[key] = {"model": act.res_model, "views": views, "records": count, "defaults": defaults}
            # models reached from the screen's fields, one level, for the data chapter
            for fi in views.get("form", {}).get("fields", []):
                f = M._fields.get(fi["name"])
                if f and getattr(f, "comodel_name", None) and f.comodel_name.startswith(("gs.", "pos.", "hr.", "account.move", "product", "stock.picking", "mrp.bom", "restaurant")):
                    models.add(f.comodel_name)
    elif a._name == "ir.actions.client":
        item.update({"tag": a.sudo().tag})
    elif a._name == "ir.actions.server":
        item.update({"code": (a.sudo().code or "")[:300]})
    menus.append(item)

for mname in sorted(models):
    try:
        model_info(mname)
    except Exception as e:
        print("MODEL", mname, e)
# every model of our own modules, also those with no menu
for mrec in E["ir.model"].sudo().search([]):
    if any(x.startswith("gs_") for x in (mrec.modules or "").split(", ")) and mrec.model not in FIELD_CACHE:
        try:
            model_info(mrec.model)
        except Exception as e:
            print("MODEL", mrec.model, e)

reports = [{"name": r.name, "name_en": EN["ir.actions.report"].browse(r.id).name, "model": r.model, "report_name": r.report_name,
            "type": r.report_type, "xmlid": r.get_external_id().get(r.id, ""), "groups": r.groups_id.mapped("display_name") if "groups_id" in r._fields else r.group_ids.mapped("display_name"),
            "paper": r.paperformat_id.name or ""}
           for r in E["ir.actions.report"].sudo().search([])
           if (r.get_external_id().get(r.id, "").split(".")[0].startswith("gs_")) or r.model.startswith(("pos.", "gs.", "hr.", "account.move", "stock.picking", "purchase.order"))]
crons = [{"name": c.name, "model": c.model_id.model, "interval": f"{c.interval_number} {c.interval_type}", "active": c.active,
          "code": (c.code or "")[:200], "xmlid": c.get_external_id().get(c.id, "")}
         for c in E["ir.cron"].sudo().with_context(active_test=False).search([])]
mods = [{"name": m.name, "title": m.shortdesc, "summary": m.summary, "version": m.latest_version, "author": m.author,
         "depends": m.dependencies_id.mapped("name"), "state": m.state}
        for m in E["ir.module.module"].sudo().search([("state", "=", "installed")])]
groups = []
for g in (E["res.groups"].sudo().search([]) if True else []):
  try:
    xid = g.get_external_id().get(g.id, "")
    if xid.startswith(("gs_", "point_of_sale", "account.", "hr", "stock.", "purchase.", "base.group_system", "base.group_user", "base.group_erp_manager")):
        groups.append({"name": g.display_name, "xmlid": xid,
                       "implied": g.implied_ids.mapped("display_name") if "implied_ids" in g._fields else [],
                       "users": (g.sudo().user_ids if "user_ids" in g._fields else g.sudo().users).mapped("login")})
  except Exception as e:
    print("GROUP", g.id, e)
users = [{"login": u.login, "name": u.name, "groups": u.group_ids.mapped("display_name") if "group_ids" in u._fields else u.groups_id.mapped("display_name")}
         for u in E["res.users"].sudo().search([("share", "=", False)])]
company = env.company
data = {"menus": menus, "screens": {str(k): v for k, v in screens.items()}, "models": FIELD_CACHE, "reports": reports,
        "crons": crons, "modules": mods, "groups": groups, "users": users,
        "company": {"name": company.name, "currency": company.currency_id.name, "country": company.country_id.name}}
json.dump(data, open("/out/docs/inventory.json", "w"), ensure_ascii=False, indent=0, default=str)
print(f"DOCS inventory: {len(menus)} menus, {len(screens)} screens, {len(FIELD_CACHE)} models, {len(reports)} reports, "
      f"{len(crons)} jobs, {len(mods)} modules", flush=True)
