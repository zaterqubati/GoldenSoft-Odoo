ev = env["gs.pos.event"].search([("action", "=", "approved")], order="id desc", limit=1)
print("APPROVAL", ev.supervisor_id.name, ev.value_after, ev.detail)
role = env["gs.role"].search([("name", "=", "أمين صندوق فرع المعلا")])
print("COPY", role._gs_has_permission("pos.order.cancel"),
      set(role.permission_line_ids.filtered(lambda l: l.permission_id.model == "pos.order").mapped("scope")))
print("CHAIN", env["gs.audit.log"].gs_verify_chain(), "rows", env["gs.audit.log"].search_count([]))
