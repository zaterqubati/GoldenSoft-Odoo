'use strict';
/* Ed25519 (RFC 8032) signing and verification with BigInt. SHA-512 comes from the caller
   (WebCrypto in the app, node:crypto in tests). Written for Golden Soft's key generator. */
(function (root) {
  const P = 2n ** 255n - 19n;
  const L = 2n ** 252n + 27742317777372353535851937790883648493n;
  const mod = (a, m = P) => { const r = a % m; return r >= 0n ? r : r + m; };
  function pow(b, e, m = P) { let r = 1n; b = mod(b, m); while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; }
  const inv = a => pow(a, P - 2n);
  const D = mod(-121665n * inv(121666n));
  const I = pow(2n, (P - 1n) / 4n);                       // sqrt(-1)
  function recoverX(y, sign) {
    const xx = mod((y * y - 1n) * inv(D * y * y + 1n));
    if (xx === 0n) { if (sign) throw new Error('bad point'); return 0n; }
    let x = pow(xx, (P + 3n) / 8n);
    if (mod(x * x - xx) !== 0n) x = mod(x * I);
    if (mod(x * x - xx) !== 0n) throw new Error('bad point');
    if ((x & 1n) !== BigInt(sign)) x = P - x;
    return x;
  }
  const By = mod(4n * inv(5n));
  const B = [recoverX(By, 0), By, 1n, mod(recoverX(By, 0) * By)];   // extended coordinates X, Y, Z, T
  function add(p, q) {
    const A = mod((p[1] - p[0]) * (q[1] - q[0])), Bv = mod((p[1] + p[0]) * (q[1] + q[0]));
    const C = mod(2n * p[3] * q[3] * D), Dv = mod(2n * p[2] * q[2]);
    const E = Bv - A, F = Dv - C, G = Dv + C, H = Bv + A;
    return [mod(E * F), mod(G * H), mod(F * G), mod(E * H)];
  }
  function mul(s, p) { let q = [0n, 1n, 1n, 0n]; while (s > 0n) { if (s & 1n) q = add(q, p); p = add(p, p); s >>= 1n; } return q; }
  function equal(p, q) { return mod(p[0] * q[2] - q[0] * p[2]) === 0n && mod(p[1] * q[2] - q[1] * p[2]) === 0n; }
  const leToInt = b => { let n = 0n; for (let i = b.length - 1; i >= 0; i--) n = (n << 8n) + BigInt(b[i]); return n; };
  const intToLe = (n, len = 32) => { const o = new Uint8Array(len); for (let i = 0; i < len; i++) { o[i] = Number(n & 255n); n >>= 8n; } return o; };
  function encode(p) { const zi = inv(p[2]); const x = mod(p[0] * zi), y = mod(p[1] * zi); const o = intToLe(y); o[31] |= Number(x & 1n) << 7; return o; }
  function decode(b) { const y = leToInt(b) & ((1n << 255n) - 1n); const s = b[31] >> 7; if (y >= P) throw new Error('bad point'); const x = recoverX(y, s); return [x, y, 1n, mod(x * y)]; }
  const concat = (...a) => { const o = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let i = 0; for (const x of a) { o.set(x, i); i += x.length; } return o; };
  async function expand(seed, sha512) {
    const h = await sha512(seed);
    const a = h.slice(0, 32); a[0] &= 248; a[31] &= 127; a[31] |= 64;
    return { a: leToInt(a), prefix: h.slice(32, 64) };
  }
  async function publicKey(seed, sha512) { const { a } = await expand(seed, sha512); return encode(mul(a, B)); }
  async function sign(msg, seed, sha512) {
    const { a, prefix } = await expand(seed, sha512);
    const A = encode(mul(a, B));
    const r = mod(leToInt(await sha512(concat(prefix, msg))), L);
    const R = encode(mul(r, B));
    const k = mod(leToInt(await sha512(concat(R, A, msg))), L);
    return concat(R, intToLe(mod(r + k * a, L)));
  }
  async function verify(sig, msg, pub, sha512) {
    try {
      if (sig.length !== 64 || pub.length !== 32) return false;
      const R = decode(sig.slice(0, 32)), A = decode(pub), S = leToInt(sig.slice(32));
      if (S >= L) return false;
      const k = mod(leToInt(await sha512(concat(sig.slice(0, 32), pub, msg))), L);
      return equal(mul(S, B), add(R, mul(k, A)));
    } catch { return false; }
  }
  const api = { sign, verify, publicKey };
  if (typeof module !== 'undefined') module.exports = api; else root.Ed25519 = api;
})(this);
