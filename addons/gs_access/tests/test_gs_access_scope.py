import ast
import json
from pathlib import Path

from odoo import Command
from odoo.exceptions import AccessError, ValidationError
from odoo.tests import HttpCase, TransactionCase, tagged

PASSWORD = "Scope-Test-2026"


class ScopeSetup:
    @classmethod
    def _setup_scope(cls):
        env = cls.env
        cls.main = env.company
        Company = env["res.company"]
        cls.b1 = Company.create({"name": "فرع عدن", "parent_id": cls.main.id})
        cls.b2 = Company.create({"name": "فرع صنعاء", "parent_id": cls.main.id})
        Users = env["res.users"].with_context(no_reset_password=True)
        cls.manager = Users.create({"name": "مدير صلاحيات النطاق", "login": "gs_scope_manager",
                                    "group_ids": [Command.set([env.ref("gs_access.group_access_admin").id])],
                                    "company_ids": [Command.set((cls.main | cls.b1 | cls.b2).ids)],
                                    "company_id": cls.main.id})
        cls.user = Users.create({"name": "موظف الفرع", "login": "gs_scope_user", "password": PASSWORD,
                                 "group_ids": [Command.set([env.ref("base.group_user").id])],
                                 "company_ids": [Command.set(cls.b1.ids)], "company_id": cls.b1.id})
        Dept = env["hr.department"]
        cls.kitchen = Dept.create({"name": "المطبخ", "company_id": cls.b1.id})
        cls.hall = Dept.create({"name": "الصالة", "company_id": cls.b1.id})
        Emp = env["hr.employee"]
        cls.e_me = Emp.create({"name": "أنا", "company_id": cls.b1.id, "department_id": cls.kitchen.id, "user_id": cls.user.id})
        cls.e_cook = Emp.create({"name": "طباخ", "company_id": cls.b1.id, "department_id": cls.kitchen.id})
        cls.e_waiter = Emp.create({"name": "نادل", "company_id": cls.b1.id, "department_id": cls.hall.id})
        cls.e_other = Emp.create({"name": "موظف صنعاء", "company_id": cls.b2.id})
        cls.n = 0

    def _role(self, scope):
        type(self).n += 1
        return self.env["gs.role"].with_user(self.manager).create({
            "name": f"موارد بشرية {scope}", "code": f"scope_test_{scope}_{self.n}", "default_scope": scope,
            "implied_group_ids": [Command.set([self.env.ref("hr.group_hr_user").id])],
            "permission_line_ids": [Command.create({"permission_id": self.env.ref(f"gs_access.perm_hr_employee_{op}").id})
                                    for op in ("view", "update")],
        })

    def _assign(self, scope, companies=None):
        role = self._role(scope)
        self.env["gs.user.role"].with_user(self.manager).create({
            "user_id": self.user.id, "role_id": role.id,
            "company_ids": [Command.set((companies or self.b1).ids)]})
        return role

    def _visible(self):
        return self.env["hr.employee"].with_user(self.user).search([]) & (self.e_me | self.e_cook | self.e_waiter | self.e_other)


@tagged("post_install", "-at_install")
class TestGsAccessScope(ScopeSetup, TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_scope()

    def test_branch_scope(self):
        self._assign("branch")
        self.assertEqual(self.user.company_ids, self.b1)
        self.assertEqual(self._visible(), self.e_me | self.e_cook | self.e_waiter)
        other = self.env["hr.employee"].with_user(self.user).browse(self.e_other.id)
        with self.assertRaises(AccessError):
            other.read(["name"])
        with self.assertRaises(AccessError):
            other.write({"name": "تعديل"})
        # asking for the other branch in the context does not open it
        try:
            found = self.env["hr.employee"].with_user(self.user).with_context(
                allowed_company_ids=self.b2.ids).search([])
        except AccessError:
            found = self.env["hr.employee"]
        self.assertNotIn(self.e_other, found)

    def test_department_scope(self):
        self._assign("department")
        self.assertEqual(self._visible(), self.e_me | self.e_cook)
        with self.assertRaises(AccessError):
            self.env["hr.employee"].with_user(self.user).browse(self.e_waiter.id).read(["name"])

    def test_own_scope(self):
        self._assign("own")
        self.assertEqual(self._visible(), self.e_me)

    def test_company_scope(self):
        self._assign("company")
        self.assertEqual(self.user.company_ids, self.main | self.b1 | self.b2)
        self.assertIn(self.e_other, self.env["hr.employee"].with_user(self.user).with_context(
            allowed_company_ids=(self.main | self.b1 | self.b2).ids).search([]))

    def test_widest_role_wins(self):
        self._assign("own")
        self._assign("branch")
        self.assertEqual(self._visible(), self.e_me | self.e_cook | self.e_waiter)

    def test_removing_role_closes_scope(self):
        role = self._assign("company")
        self.env["gs.user.role"].search([("role_id", "=", role.id)]).with_user(self.manager).unlink()
        self._assign("branch")
        self.assertEqual(self.user.company_ids, self.b1)

    def test_branches_not_editable_on_user(self):
        self._assign("branch")
        with self.assertRaises(ValidationError):
            self.user.with_user(self.env.ref("base.user_admin")).write({"company_ids": [Command.link(self.b2.id)]})

    def test_new_branch_opens_for_company_scope(self):
        self._assign("company")
        b3 = self.env["res.company"].create({"name": "فرع تعز", "parent_id": self.main.id})
        self.assertIn(b3, self.user.company_ids)

    def test_unmanaged_user_untouched(self):
        """A user without Golden Soft roles keeps Odoo's behaviour (migration safety)."""
        self.assertEqual(self.env["res.users"].browse(self.user.id).gs_scope_domain("hr.employee"), [])
        self.assertEqual(self.user.company_ids, self.b1)


@tagged("post_install", "-at_install")
class TestGsAccessApi(ScopeSetup, HttpCase):
    """The same rules hold for direct server calls, whatever the URL or request body."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_scope()

    def _rpc(self, model, method, args, kwargs=None):
        body = {"jsonrpc": "2.0", "method": "call",
                "params": {"model": model, "method": method, "args": args, "kwargs": kwargs or {}}}
        res = self.url_open(f"/web/dataset/call_kw/{model}/{method}", data=json.dumps(body),
                            headers={"Content-Type": "application/json"})
        return res.json()

    def test_unauthorized_user_refused_even_with_the_url(self):
        self.authenticate("gs_scope_user", PASSWORD)
        res = self._rpc("pos.session", "search_read", [[]], {"fields": ["name"]})
        self.assertIn("error", res)
        self.assertIn("AccessError", res["error"]["data"]["name"])

    def test_other_branch_record_by_id(self):
        self._assign("branch")
        self.authenticate("gs_scope_user", PASSWORD)
        mine = self._rpc("hr.employee", "read", [[self.e_cook.id], ["name"]])
        self.assertEqual(mine["result"][0]["name"], "طباخ")
        res = self._rpc("hr.employee", "read", [[self.e_other.id], ["name"]])
        self.assertIn("error", res)
        res = self._rpc("hr.employee", "write", [[self.e_other.id], {"name": "x"}])
        self.assertIn("error", res)
        res = self._rpc("hr.employee", "search_read", [[["id", "=", self.e_other.id]]],
                        {"fields": ["name"], "context": {"allowed_company_ids": self.b2.ids}})
        self.assertTrue("error" in res or res["result"] == [])
        self.assertEqual(self.env["hr.employee"].browse(self.e_other.id).name, "موظف صنعاء")

    def test_private_methods_not_callable(self):
        self._assign("branch")
        self.authenticate("gs_scope_user", PASSWORD)
        res = self._rpc("res.users", "_gs_sync_roles", [[self.user.id]])
        self.assertIn("error", res)


@tagged("post_install", "-at_install")
class TestGsRoutesGuarded(TransactionCase):
    """Every Golden Soft HTTP route without an Odoo login must go through a reviewed guard.
    A new route that skips it fails this test."""

    GUARDS = {"_guard"}

    def test_routes(self):
        addons = Path(__file__).resolve().parents[2]
        found = []
        for path in addons.glob("gs_*/controllers/*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if not isinstance(node, ast.FunctionDef):
                    continue
                route = next((d for d in node.decorator_list if isinstance(d, ast.Call)
                              and getattr(d.func, "attr", getattr(d.func, "id", "")) == "route"), None)
                if not route:
                    continue
                auth = next((k.value.value for k in route.keywords if k.arg == "auth"), "user")
                names = {getattr(d, "id", getattr(d, "attr", "")) for d in node.decorator_list}
                found.append((path.parent.parent.name, node.name, auth))
                if auth in ("none", "public"):
                    self.assertTrue(names & self.GUARDS, f"{path}: {node.name} (auth={auth}) has no guard")
        self.assertTrue(found)
