#!/usr/bin/env bash
# Starts Odoo 20 Community + PostgreSQL. On first run it generates random passwords into .env
# and config/odoo.conf (both git-ignored) and prints the database master password once.
set -euo pipefail
cd "$(dirname "$0")/.."
if [ ! -f .env ]; then
  DB_PASSWORD=$(openssl rand -hex 16)
  MASTER=$(openssl rand -hex 12)
  printf 'DB_PASSWORD=%s\nMASTER_PASSWORD=%s\n' "$DB_PASSWORD" "$MASTER" > .env
  chmod 600 .env
fi
set -a; . ./.env; set +a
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
docker compose up -d
echo
echo "Odoo is starting on port 8069 (open the Ports tab)."
echo "Database master password (needed once to create the database): ${MASTER_PASSWORD}"
