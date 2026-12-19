"""UUIDv7 (RFC 9562): 48-bit Unix time in ms, version 7, variant, 74 random bits.

Odoo keeps its integer ids as primary keys; the Golden Soft tables carry this
column as their stable, time-ordered external key (API, exports, branches).
"""
import os
import time
import uuid

from odoo import fields, models


def uuid7() -> str:
    raw = bytearray(int(time.time() * 1000).to_bytes(6, "big") + os.urandom(10))
    raw[6] = 0x70 | (raw[6] & 0x0F)
    raw[8] = 0x80 | (raw[8] & 0x3F)
    return str(uuid.UUID(bytes=bytes(raw)))


class GsUuidMixin(models.AbstractModel):
    _name = "gs.uuid.mixin"
    _description = "Golden Soft UUIDv7 key"

    gs_uuid = fields.Char("المعرّف الثابت", readonly=True, copy=False, index=True, default=lambda self: uuid7())
