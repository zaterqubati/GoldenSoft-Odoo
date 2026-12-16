# Golden Soft on Odoo 20 Community

A private repository for Golden Soft modules built on Odoo 20 Community, based on the gap analysis.

## Starting the test environment from your phone (GitHub Codespaces)

1. Open this link in Chrome on your phone: https://codespaces.new/zaterqubati/GoldenSoft-Odoo then tap **Create codespace**.
2. Wait for the setup to finish. The terminal at the bottom shows "Odoo is running" and the database master password, which is needed only once.
3. Open the **Ports** tab, then open port **8069**.
4. Create a new database:
   - **Language:** Arabic
   - **Country:** Yemen
   - **Demo data:** leave unchecked unless you want to experiment.

The environment is for testing and development only, not for live operation, and the link is private to your account.

> **On any other Docker host:** run `bash scripts/init-secrets.sh` and then `docker compose -f .devcontainer/docker-compose.yml up -d db odoo`.

> **Saving free usage:** stop the Codespace when you finish. Do not delete it unless you no longer need its data.

## Licensing rules

* Odoo core: LGPL-3.
* Golden Soft modules (`gs_*`): proprietary to Golden Soft. They depend only on the Odoo core and on modules licensed LGPL or OPL.
* No AGPL or GPL module is placed in `addons/`.
