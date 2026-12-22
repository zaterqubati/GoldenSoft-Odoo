'use strict';
/* مولد مفاتيح Golden Soft - يوقّع تراخيص Golden Soft بالمفتاح السري (Ed25519) على الجوال نفسه */
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const ls = { get: (k, d) => { try { const v = localStorage.getItem(k); return v === null ? d : v; } catch { return d; } },
             set: (k, v) => { try { localStorage.setItem(k, v); } catch { } }, del: k => { try { localStorage.removeItem(k); } catch { } } };
const enc = new TextEncoder(), dec = new TextDecoder();
const sha512 = async b => new Uint8Array(await crypto.subtle.digest('SHA-512', b));
const { b64u, unb64u } = GsLicense;
let toastT;
function toast(t) { const el = $('#toast'); el.textContent = t; el.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => el.classList.remove('on'), 2400); }
function share(text) { if (window.Android) Android.share(text); else if (navigator.share) navigator.share({ text }); else copy(text); }
function copy(text) { if (window.Android) Android.copy(text); else navigator.clipboard?.writeText(text); toast('تم النسخ'); }
async function pasteInto(el) {
  try { const t = window.Android ? Android.paste() : await navigator.clipboard.readText(); if (t) el.value = t.trim(); } catch { toast('اضغط مطولاً في الخانة ثم لصق'); }
}
const isoDate = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const today = () => isoDate(new Date());
function addMonths(n) { const d = new Date(); d.setMonth(d.getMonth() + n); return isoDate(d); }
const daysLeft = e => Math.round((new Date(e + 'T00:00:00') - new Date(today() + 'T00:00:00')) / 86400000);

/* --------------------------------------------- the private key, encrypted with the PIN */
let seed = null;
async function pinKey(pin, salt) {
  const base = await crypto.subtle.importKey('raw', enc.encode(pin), 'PBKDF2', false, ['deriveKey']);
  return crypto.subtle.deriveKey({ name: 'PBKDF2', salt, iterations: 250000, hash: 'SHA-256' }, base,
                                 { name: 'AES-GCM', length: 256 }, false, ['encrypt', 'decrypt']);
}
async function sealSeed(s, pin) {
  const salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12));
  const ct = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, await pinKey(pin, salt), s);
  ls.set('gs_seed', ['GSKS1', b64u(salt), b64u(iv), b64u(new Uint8Array(ct))].join('.'));
}
async function openSeed(pin) {
  const [, s, i, c] = ls.get('gs_seed', '').split('.');
  return new Uint8Array(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: unb64u(i) }, await pinKey(pin, unb64u(s)), unb64u(c)));
}
const validPin = p => /^\d{4,8}$/.test(p);

function show(id) { for (const s of ['setup', 'lock', 'app']) $('#' + s).classList.toggle('hidden', s !== id); }
function lock() { seed = null; $('#lkPin').value = ''; $('#lkErr').textContent = ''; show('lock'); setTimeout(() => $('#lkPin').focus(), 50); }

/* setup */
$('#suFile').onclick = () => $('#suFileInput').click();
$('#suFileInput').onchange = async e => { const f = e.target.files[0]; if (f) $('#suPem').value = (await f.text()).trim(); };
$('#suPaste').onclick = () => pasteInto($('#suPem'));
$('#suGo').onclick = async () => {
  const err = $('#suErr'); err.textContent = '';
  let s;
  try { s = GsLicense.seedFromPem($('#suPem').value); } catch { return err.textContent = 'هذا ليس ملف المفتاح السري الصحيح'; }
  if (!(await GsLicense.matchesGoldenSoft(s, sha512))) return err.textContent = 'هذا المفتاح لا يطابق مفتاح Golden Soft في النظام';
  const p = $('#suPin').value;
  if (!validPin(p)) return err.textContent = 'الرقم السري من 4 إلى 8 أرقام';
  if (p !== $('#suPin2').value) return err.textContent = 'الرقمان غير متطابقين';
  await sealSeed(s, p);
  $('#suPem').value = ''; $('#suPin').value = ''; $('#suPin2').value = '';
  seed = s; openApp();
};

/* unlock (a growing delay after wrong PINs) */
$('#lkGo').onclick = async () => {
  const wait = Number(ls.get('gs_wait', '0'));
  if (Date.now() < wait) return $('#lkErr').textContent = `انتظر ${Math.ceil((wait - Date.now()) / 1000)} ثانية`;
  try {
    seed = await openSeed($('#lkPin').value);
    ls.set('gs_fails', '0'); openApp();
  } catch {
    const fails = Number(ls.get('gs_fails', '0')) + 1; ls.set('gs_fails', String(fails));
    if (fails >= 3) ls.set('gs_wait', String(Date.now() + Math.min(300, 15 * 2 ** (fails - 3)) * 1000));
    $('#lkErr').textContent = 'الرقم السري غير صحيح'; $('#lkPin').value = '';
  }
};
$('#lkPin').onkeydown = e => { if (e.key === 'Enter') $('#lkGo').click(); };
$('#lockNow').onclick = lock;
document.addEventListener('visibilitychange', () => { if (document.hidden && seed) lock(); });

function openApp() {
  show('app');
  $('#stKey').innerHTML = '<span class="ok">✓ مطابق لمفتاح Golden Soft</span>';
  setDuration(12); renderHistory();
}

/* tabs */
document.querySelectorAll('.tabs button').forEach(b => b.onclick = () => {
  document.querySelectorAll('.tabs button').forEach(x => x.classList.toggle('on', x === b));
  for (const t of ['issue', 'history', 'check', 'settings']) $('#t-' + t).classList.toggle('hidden', t !== b.dataset.t);
  if (b.dataset.t === 'history') renderHistory();
});

/* --------------------------------------------------------------------- issue */
function setDuration(m) {
  document.querySelectorAll('#isDur .chip').forEach(c => c.classList.toggle('on', Number(c.dataset.m) === m));
  if (m) $('#isExpires').value = addMonths(m);
}
document.querySelectorAll('#isDur .chip').forEach(c => c.onclick = () => setDuration(Number(c.dataset.m)));
$('#isExpires').onchange = () => document.querySelectorAll('#isDur .chip').forEach(c => c.classList.toggle('on', c.dataset.m === '0'));
$('#isMinus').onclick = () => $('#isTerm').value = Math.max(1, Number($('#isTerm').value) - 1);
$('#isPlus').onclick = () => $('#isTerm').value = Number($('#isTerm').value) + 1;
let reqCompany = '';
function readRequest() {
  const v = $('#isDb').value.trim(), r = GsLicense.parseRequest(v);
  if (r) {
    reqCompany = r.company; $('#isDb').value = r.db_uuid;
    if (!$('#isCustomer').value.trim()) $('#isCustomer').value = r.company;
    $('#isReq').innerHTML = `<span class="ok">✓ رمز طلب صحيح</span> · الشركة: <b>${esc(r.company)}</b>`;
  } else if (GsLicense.looksLikeRequest(v)) {
    reqCompany = ''; $('#isReq').innerHTML = '<span class="bad">رمز الطلب ناقص. انسخه كاملاً بزر النسخ بجانبه في شاشة الترخيص</span>';
  } else if (!/^[0-9a-fA-F-]{8,}$/.test(v)) { reqCompany = ''; $('#isReq').textContent = ''; }
}
$('#isDb').addEventListener('input', readRequest);
$('#isDb').addEventListener('change', readRequest);
$('#isPaste').onclick = async () => { await pasteInto($('#isDb')); readRequest(); };
let last = null;
$('#isGo').onclick = async () => {
  const err = $('#isErr'); err.textContent = '';
  readRequest();   // pasted from the keyboard's clipboard bar, the field may not have reported it
  const customer = $('#isCustomer').value.trim(), db_uuid = $('#isDb').value.trim(), expires = $('#isExpires').value;
  const terminals = Math.max(1, parseInt($('#isTerm').value) || 1);
  if (!customer) return err.textContent = 'اكتب اسم العميل';
  if (!/^[0-9a-fA-F-]{8,}$/.test(db_uuid)) return err.textContent = GsLicense.looksLikeRequest(db_uuid)
    ? 'رمز الطلب ناقص أو تغيّر أثناء النسخ. انسخه كاملاً بزر النسخ بجانبه في شاشة الترخيص عند العميل'
    : 'الصق رمز الطلب من شاشة الترخيص عند العميل';
  if (!reqCompany && !confirm('هذا رقم قاعدة بيانات فقط بدون اسم الشركة، فلن يُربط المفتاح باسم الشركة. الأفضل لصق رمز الطلب. متابعة؟')) return;
  if (!expires || daysLeft(expires) < 1) return err.textContent = 'اختر تاريخ انتهاء بعد اليوم';
  if (!seed) return lock();
  const { key, payload } = await GsLicense.issue({ customer, db_uuid, company: reqCompany, expires, terminals }, seed, sha512);
  if (!(await GsLicense.check(key, sha512)).ok) return err.textContent = 'تعذّر التحقق من المفتاح، أعد المحاولة';
  last = { ...payload, key, at: new Date().toISOString() };
  const hist = history(); hist.unshift(last); ls.set('gs_history', JSON.stringify(hist));
  $('#isSum').innerHTML = `العميل: <b>${esc(customer)}</b>${reqCompany ? `<br>الشركة: <b>${esc(reqCompany)}</b>` : ''}<br>صالح حتى: <b>${expires}</b> (${daysLeft(expires)} يوماً)<br>عدد الكاشيرات: <b>${terminals}</b>`;
  $('#isKey').textContent = key;
  $('#isResult').classList.remove('hidden');
  $('#isResult').scrollIntoView({ behavior: 'smooth' });
};
const shareText = r => `مفتاح ترخيص Golden Soft\nالعميل: ${r.customer}\nصالح حتى: ${r.expires}\nعدد الكاشيرات: ${r.terminals}\n\nطريقة التفعيل: الإعدادات ← ترخيص Golden Soft ← الصق المفتاح ← تفعيل المفتاح\n\n${r.key}`;
$('#isShare').onclick = () => last && share(shareText(last));
$('#isCopy').onclick = () => last && copy(last.key);

/* ------------------------------------------------------------------- history */
function history() { try { return JSON.parse(ls.get('gs_history', '[]')); } catch { return []; } }
function badge(e) {
  const d = daysLeft(e);
  if (d < 0) return '<span class="badge b-exp">منتهي</span>';
  if (d <= 30) return `<span class="badge b-soon">باقي ${d} يوماً</span>`;
  return '<span class="badge b-ok">ساري</span>';
}
function renderHistory() {
  const q = $('#hsSearch').value.trim().toLowerCase();
  const hist = history().filter(h => !q || (h.customer + ' ' + h.db_uuid).toLowerCase().includes(q));
  $('#hsList').innerHTML = hist.length ? hist.map((h, i) => `
    <div class="item">
      <div class="t">${esc(h.customer)} ${badge(h.expires)}</div>
      <div class="m">حتى ${esc(h.expires)} · ${esc(h.terminals)} كاشير · صدر ${esc(h.issued)}</div>
      <div class="m ltr">${esc(h.db_uuid)}</div>
      <div class="acts"><button data-a="share" data-i="${i}">مشاركة</button><button data-a="renew" data-i="${i}">تجديد</button><button data-a="del" data-i="${i}">حذف</button></div>
    </div>`).join('') : '<div class="muted center">لا توجد تراخيص بعد</div>';
  $('#hsList').querySelectorAll('button').forEach(b => b.onclick = () => {
    const h = hist[Number(b.dataset.i)];
    if (b.dataset.a === 'share') share(shareText(h));
    if (b.dataset.a === 'renew') {
      $('#isCustomer').value = h.customer; $('#isDb').value = h.db_uuid; $('#isTerm').value = h.terminals; setDuration(12);
      reqCompany = h.company || ''; $('#isReq').innerHTML = reqCompany ? `الشركة: <b>${esc(reqCompany)}</b>` : '';
      document.querySelector('.tabs button[data-t="issue"]').click(); toast('عدّل المدة ثم اضغط إصدار');
    }
    if (b.dataset.a === 'del' && confirm('حذف هذا السطر من السجل؟ (المفتاح نفسه يبقى صالحاً عند العميل)')) {
      ls.set('gs_history', JSON.stringify(history().filter(x => x.key !== h.key))); renderHistory();
    }
  });
}
$('#hsSearch').oninput = renderHistory;

/* --------------------------------------------------------------------- check */
$('#ckGo').onclick = async () => {
  const out = $('#ckOut');
  const r = await GsLicense.check($('#ckKey').value, sha512);
  if (r.error === 'format') return out.innerHTML = '<span class="err">ليس مفتاح Golden Soft</span>';
  if (!r.ok) return out.innerHTML = '<span class="err">❌ التوقيع غير صحيح: المفتاح معدّل أو مزوّر</span>';
  const p = r.payload;
  out.innerHTML = `<span class="ok">✓ مفتاح أصلي</span> ${badge(p.expires)}<br>العميل: <b>${esc(p.customer)}</b><br>${p.company ? `الشركة: <b>${esc(p.company)}</b><br>` : ''}صالح حتى: <b>${esc(p.expires)}</b><br>عدد الكاشيرات: <b>${esc(p.terminals)}</b><br>صدر: ${esc(p.issued)}<br><span class="muted ltr">${esc(p.db_uuid)}</span>`;
};

/* ------------------------------------------------------------------ settings */
$('#stChange').onclick = async () => {
  const err = $('#stErr'); err.textContent = '';
  try { await openSeed($('#stOld').value); } catch { return err.textContent = 'الرقم الحالي غير صحيح'; }
  if (!validPin($('#stNew').value)) return err.textContent = 'الرقم الجديد من 4 إلى 8 أرقام';
  await sealSeed(seed, $('#stNew').value); $('#stOld').value = ''; $('#stNew').value = ''; toast('تم تغيير الرقم السري');
};
$('#stExport').onclick = () => share('سجل تراخيص Golden Soft:\n\nGSHIST1:' + b64u(enc.encode(JSON.stringify(history()))));
$('#stImportShow').onclick = () => $('#stImportBox').classList.toggle('hidden');
$('#stImport').onclick = () => {
  const m = $('#stImportText').value.match(/GSHIST1:([\w-]+)/);
  if (!m) return toast('النص غير صحيح');
  try {
    const incoming = JSON.parse(dec.decode(unb64u(m[1])));
    const have = new Set(history().map(h => h.key));
    const merged = history().concat(incoming.filter(h => h.key && !have.has(h.key)));
    ls.set('gs_history', JSON.stringify(merged)); $('#stImportText').value = ''; toast(`تم الاستيراد (${merged.length})`); renderHistory();
  } catch { toast('النص غير صحيح'); }
};
$('#stWipe').onclick = () => {
  if (!confirm('حذف المفتاح السري والسجل من هذا الجوال؟')) return;
  for (const k of ['gs_seed', 'gs_history', 'gs_fails', 'gs_wait']) ls.del(k);
  seed = null; show('setup');
};

/* start */
if (ls.get('gs_seed', '')) lock(); else show('setup');
