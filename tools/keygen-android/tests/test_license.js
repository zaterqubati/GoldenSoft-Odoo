const lic = require('../app/src/main/assets/license.js');
const fs = require('fs'), crypto = require('crypto');
const sha512 = async b => new Uint8Array(crypto.createHash('sha512').update(b).digest());
(async () => {
  const seed = lic.seedFromPem(fs.readFileSync(process.argv[2], 'utf8'));
  console.log('matches Golden Soft public key:', await lic.matchesGoldenSoft(seed, sha512));
  const { key } = await lic.issue({ customer: 'مطعم الاختبار', db_uuid: 'db-uuid-123', expires: '2027-12-31', terminals: 3 }, seed, sha512);
  console.log('self check:', (await lic.check(key, sha512)).ok);
  const parts = key.split('.'); const forged = parts[0] + '.' + parts[1].slice(0, -2) + 'AA.' + parts[2];
  console.log('forged rejected:', !(await lic.check(forged, sha512)).ok);
  fs.writeFileSync('/tmp/js_key.txt', key);
  // a request code as it reaches the phone: wrapped, with spaces, with invisible direction marks
  const req = 'GSREQ1.' + lic.b64u(new TextEncoder().encode(JSON.stringify({ u: '5f3c1e2a-9b1d-11f0-8a1b-0242ac120002', c: 'مطعم الاختبار' })));
  const variants = [req, req.slice(0, 30) + '\n' + req.slice(30), req.slice(0, 50) + ' ' + req.slice(50),
                    '\u200F' + req + '\u200E', 'رمز الطلب: ' + req + '.', req.replace(/-/g, '+').replace(/_/g, '/')];
  const read = variants.every(v => (lic.parseRequest(v) || {}).company === 'مطعم الاختبار');
  console.log('request codes read:', read);
  if (!read || lic.parseRequest(req.slice(0, -15))) process.exit(1);
})();
