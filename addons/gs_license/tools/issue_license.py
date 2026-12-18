#!/usr/bin/env python3
"""Issue a Golden Soft license key.

  GS_LICENSE_PRIVATE_KEY=<PEM text> python3 issue_license.py --customer "..." --db-uuid "..." \
      --expires 2027-12-31 --terminals 3
"""
import argparse, base64, datetime, json, os, sys

from cryptography.hazmat.primitives import serialization


def b64e(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--customer", required=True)
    ap.add_argument("--db-uuid", required=True)
    ap.add_argument("--expires", required=True, help="YYYY-MM-DD")
    ap.add_argument("--terminals", type=int, default=1)
    a = ap.parse_args()
    datetime.date.fromisoformat(a.expires)
    pem = os.environ.get("GS_LICENSE_PRIVATE_KEY", "").encode()
    if not pem:
        sys.exit("GS_LICENSE_PRIVATE_KEY is empty")
    key = serialization.load_pem_private_key(pem, password=None)
    payload = {"customer": a.customer, "db_uuid": a.db_uuid.strip(), "expires": a.expires,
               "terminals": a.terminals, "issued": datetime.date.today().isoformat()}
    body = "GS1." + b64e(json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode())
    print(body + "." + b64e(key.sign(body.encode())))


if __name__ == "__main__":
    main()
