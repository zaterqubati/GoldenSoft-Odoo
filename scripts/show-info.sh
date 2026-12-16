#!/usr/bin/env bash
# Shown every time the editor opens: Odoo status and the database master password.
cd "$(dirname "$0")/.."
. .devcontainer/.env 2>/dev/null || true
printf '\n== Golden Soft / Odoo 20 ==\n'
for i in $(seq 1 60); do
  if curl -s -o /dev/null -w '%{http_code}' http://localhost:8069/web/database/selector | grep -qE '200|303'; then
    echo "Odoo is running: open the PORTS tab, then port 8069."; break
  fi
  [ "$i" = 1 ] && echo "Waiting for Odoo to start (first start takes a few minutes)..."
  sleep 5
done
echo "Database master password: ${MASTER_PASSWORD:-not generated}"
