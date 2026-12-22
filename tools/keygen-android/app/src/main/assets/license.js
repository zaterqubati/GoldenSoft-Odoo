'use strict';
/* Golden Soft license keys:  GS1.<base64url JSON payload>.<base64url Ed25519 signature of "GS1.<payload>"> */
(function (root) {
  const ed = typeof module !== 'undefined' ? require('./ed25519.js') : root.Ed25519;
  const GS_PUBLIC_KEY_B64 = '9fb8raz0IPW/2usNKAZMRjylPlYsUYzOxQyRvuQpzmw=';
  const enc = new TextEncoder(), dec = new TextDecoder();
  const b64u = bytes => { let s = ''; for (const b of bytes) s += String.fromCharCode(b); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
  const unb64u = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4)), c => c.charCodeAt(0));
  const unb64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
  const toB64 = bytes => { let s = ''; for (const b of bytes) s += String.fromCharCode(b); return btoa(s); };

  /** The 32-byte seed from the PEM text of the private key (PKCS#8 Ed25519). */
  function seedFromPem(text) {
    const body = String(text).replace(/-----[^-]+-----/g, '').replace(/\s+/g, '');
    const der = unb64(body);
    const prefix = [0x30, 0x2e, 0x02, 0x01, 0x00, 0x30, 0x05, 0x06, 0x03, 0x2b, 0x65, 0x70, 0x04, 0x22, 0x04, 0x20];
    if (der.length !== 48 || prefix.some((b, i) => der[i] !== b)) throw new Error('not an Ed25519 private key');
    return der.slice(16);
  }

  /** "GSREQ1.<base64url {u: database uuid, c: company name}>" from the license screen in Odoo. */
  function parseRequest(text) {
    // the code often reaches the phone through WhatsApp or a screenshot: line breaks, spaces and
    // invisible direction marks end up inside it, or standard base64 instead of base64url
    const clean = String(text || '').replace(/[\s\u00AD\u061C\u200B-\u200F\u202A-\u202E\u2060-\u2069\uFEFF]/g, '');
    const m = clean.match(/GSREQ1[.\u06D4\u3002,]?([A-Za-z0-9_\-+\/]+)/i);
    if (!m) return null;
    const body = m[1].replace(/\+/g, '-').replace(/\//g, '_');
    // text glued right after the code (a word, a full stop) is cut off until the rest decodes
    for (let end = body.length; end >= Math.max(8, body.length - 12); end--) {
      try {
        const d = JSON.parse(dec.decode(unb64u(body.slice(0, end)), { fatal: true }));
        if (d && d.u) return { db_uuid: String(d.u), company: d.c || '' };
      } catch { /* try a shorter cut */ }
    }
    return null;
  }

  /** The text mentions a request code but it cannot be read: a part of it is missing. */
  function looksLikeRequest(text) { return /GSREQ/i.test(String(text || '')); }

  async function issue({ customer, db_uuid, company, expires, terminals }, seed, sha512) {
    const payload = { customer: String(customer).trim(), db_uuid: String(db_uuid).trim(), expires,
                      terminals: Number(terminals) || 1, issued: new Date().toISOString().slice(0, 10) };
    if (company) payload.company = String(company).trim();
    const body = 'GS1.' + b64u(enc.encode(JSON.stringify(payload)));
    const sig = await ed.sign(enc.encode(body), seed, sha512);
    return { key: body + '.' + b64u(sig), payload };
  }

  async function check(key, sha512, pub = unb64(GS_PUBLIC_KEY_B64)) {
    const parts = String(key).replace(/\s+/g, '').split('.');
    if (parts.length !== 3 || parts[0] !== 'GS1') return { ok: false, error: 'format' };
    let payload;
    try { payload = JSON.parse(dec.decode(unb64u(parts[1]))); } catch { return { ok: false, error: 'format' }; }
    const ok = await ed.verify(unb64u(parts[2]), enc.encode(parts[0] + '.' + parts[1]), pub, sha512);
    return { ok, payload, error: ok ? '' : 'signature' };
  }

  async function matchesGoldenSoft(seed, sha512) {
    return toB64(await ed.publicKey(seed, sha512)) === GS_PUBLIC_KEY_B64;
  }

  const api = { issue, check, parseRequest, looksLikeRequest, seedFromPem, matchesGoldenSoft, GS_PUBLIC_KEY_B64, b64u, unb64u };
  if (typeof module !== 'undefined') module.exports = api; else root.GsLicense = api;
})(this);
