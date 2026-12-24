const ed = require('../app/src/main/assets/ed25519.js');
const crypto = require('crypto');
const sha512 = async b => new Uint8Array(crypto.createHash('sha512').update(b).digest());
(async () => {
  const [seedHex, msgHex] = process.argv.slice(2);
  const seed = Uint8Array.from(Buffer.from(seedHex, 'hex')), msg = Uint8Array.from(Buffer.from(msgHex, 'hex'));
  const pub = await ed.publicKey(seed, sha512);
  const sig = await ed.sign(msg, seed, sha512);
  const ok = await ed.verify(sig, msg, pub, sha512);
  const bad = sig.slice(); bad[5] ^= 1;
  console.log(Buffer.from(pub).toString('hex'), Buffer.from(sig).toString('hex'), ok, await ed.verify(bad, msg, pub, sha512));
})();
