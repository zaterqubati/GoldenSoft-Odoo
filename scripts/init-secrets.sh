#!/usr/bin/env bash
# Runs once before the containers start. Generates random passwords into .devcontainer/.env and
# config/odoo.conf (both git-ignored). Uses only coreutils, no openssl needed.
set -euo pipefail
cd "$(dirname "$0")/.."
rnd() { head -c "$1" /dev/urandom | od -An -tx1 | tr -d ' \n'; }
if [ ! -f .devcontainer/.env ]; then
  printf 'DB_PASSWORD=%s\nMASTER_PASSWORD=%s\n' "$(rnd 16)" "$(rnd 12)" > .devcontainer/.env
  chmod 600 .devcontainer/.env
fi
. .devcontainer/.env
mkdir -p config
cat > config/odoo.conf <<CONF
[options]
addons_path = /mnt/extra-addons
db_host = db
db_port = 5432
db_user = odoo
db_password = ${DB_PASSWORD}
admin_passwd = ${MASTER_PASSWORD}
proxy_mode = True
list_db = True
CONF
chmod 644 config/odoo.conf
