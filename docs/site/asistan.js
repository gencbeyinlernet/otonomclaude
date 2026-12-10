// Otonom araç asistanı: "Hızlı" mod site bilgisinden cevaplar, "Claude" mod Claude'a sorar.
const ARTIFACT_URL = 'https://claude.ai/artifact/ErybXXbgF9QjyFGRonuFEp';
const SDK_PATH = './vendor/anthropic-sdk-1.14.0.mjs';
const KEY_STORE = 'otonom-arac-api-key', MODEL_STORE = 'otonom-arac-model';
const BILGI = window.BILGI || { sss: [], parca: [], metin: '' };

const $ = (s) => document.querySelector(s);
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const store = { get: (k) => { try { return localStorage.getItem(k) || ''; } catch { return ''; } }, set: (k, v) => { try { v ? localStorage.setItem(k, v) : localStorage.removeItem(k); } catch {} } };

// ---------- Hızlı mod: Türkçe metin eşleme ----------
const STOP = new Set('ne nasil neden nedir mi mu bir ve ile icin bu su da de ki var yok gibi hangi hangisi kac olur olmali lazim mı mu acaba ben biz siz sen onu bunu daha en cok az gerek'.split(' '));
const norm = (s) => s.toLocaleLowerCase('tr').replace(/[çğıöşüâî]/g, (c) => ({ ç: 'c', ğ: 'g', ı: 'i', ö: 'o', ş: 's', ü: 'u', â: 'a', î: 'i' }[c])).replace(/[^a-z0-9.\- ]+/g, ' ');
const toks = (s) => norm(s).split(/\s+/).filter((t) => t.length > 1 && !STOP.has(t));
const near = (a, b) => a === b || (a.length >= 4 && b.length >= 4 && (a.startsWith(b) || b.startsWith(a))) || (a.length >= 5 && b.length >= 5 && a.slice(0, 5) === b.slice(0, 5));

const sssIdx = BILGI.sss.map((x) => ({ x, kw: x.k.map(norm), qt: toks(x.s) }));
const kwDf = new Map();
for (const it of sssIdx) for (const k of new Set(it.kw)) kwDf.set(k, (kwDf.get(k) || 0) + 1);
const parcaIdx = BILGI.parca.map((p) => ({ p, t: toks(p.t + ' ' + p.x) }));
const df = new Map();
for (const { t } of parcaIdx) for (const w of new Set(t.map((w) => w.slice(0, 5)))) df.set(w, (df.get(w) || 0) + 1);

function yerelCevap(soru) {
  const q = toks(soru), qn = ' ' + norm(soru) + ' ';
  let best = null, bs = 0, second = [];
  for (const it of sssIdx) {
    let s = 0;
    for (const k of it.kw) {
      if (k.includes(' ')) { if (qn.includes(' ' + k)) s += 3; continue; }
      if (q.some((t) => near(t, k))) s += kwDf.get(k) > 2 ? 1.2 : 2.5;
    }
    for (const t of q) if (it.qt.some((w) => near(t, w))) s += 1;
    if (s > bs) { if (best) second.unshift(best); best = it; bs = s; } else if (s >= 3) second.push(it);
  }
  let doc = null, ds = 0, dm = 0;
  const uq = [...new Set(q)];
  for (const it of parcaIdx) {
    let s = 0, m = 0;
    for (const t of uq) {
      const st = t.slice(0, 5), n = it.t.filter((w) => near(t, w)).length;
      if (n) { m++; s += Math.log(1 + parcaIdx.length / (df.get(st) || 1)) * (1 + Math.log(n)); }
    }
    if (s > ds) { ds = s; dm = m; doc = it.p; }
  }
  const docOk = ds > 2 && (dm >= 2 || uq.length === 1);
  return { sss: bs >= 3 ? best.x : null, ilgili: second.filter((i) => i !== best).slice(0, 2).map((i) => i.x), doc: docOk ? doc : null };
}

// ---------- Ekrana yazma ----------
const log = $('#log');
function add(cls, html) { const d = document.createElement('div'); d.className = 'msg ' + cls; d.innerHTML = html; log.append(d); log.scrollTop = log.scrollHeight; return d; }
function md(t) { // Claude cevabı için güvenli, küçük markdown
  const lines = esc(t).split('\n'); let out = '', list = '';
  const inline = (s) => s.replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>').replace(/\[([^\]]+)\]\((https:\/\/[^)\s]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
  for (const l of lines) {
    const ul = l.match(/^\s*[-*•]\s+(.*)/), ol = l.match(/^\s*\d+[.)]\s+(.*)/);
    const want = ul ? 'ul' : ol ? 'ol' : '';
    if (list && want !== list) { out += `</${list}>`; list = ''; }
    if (want) { if (!list) { out += `<${want}>`; list = want; } out += `<li>${inline((ul || ol)[1])}</li>`; }
    else if (l.trim()) out += `<p>${inline(l.replace(/^#+\s*/, ''))}</p>`;
  }
  return out + (list ? `</${list}>` : '');
}
function claudeLink(soru) { return `<a href="${ARTIFACT_URL}" target="_blank" rel="noopener" data-copy="${esc(soru)}">Claude hesabımla sor</a>`; }

// ---------- Claude modu (API anahtarı) ----------
const SYSTEM = `Sen Rize Borsa İstanbul MTAL Bilişim Teknolojileri takımının otonom araç asistanısın. Takım MEB Robot Yarışması Otonom Araç kategorisi için birebir aynı iki araç kuruyor; toplam bütçe 220.000 TL ve ek para yok.
Aşağıda takımın proje belgeleri var. En güncel bilgi "Son durum" belgesindedir; belgeler çelişirse onu esas al.
Cevapları Türkçe, kısa ve net yaz; en önemli bilgiyi ilk cümlede ver. Belgelerde olmayan bir teknik bilgiyi kesinmiş gibi söyleme: emin değilsen bunu açıkça söyle ve nasıl doğrulanacağını yaz. Li-Po batarya, kısa devre ve lehim konularında güvenliği hatırlat.`;
let client = null, sdk = null, gecmis = [], mode = 'fast', busy = false;

async function claudeSor(soru) {
  const key = store.get(KEY_STORE);
  if (!key) { add('bot', `<div class="who">Claude</div><p>Bu sitede Claude kullanmak için aşağıdaki <b>Claude ayarları</b> bölümüne API anahtarı gir. Ya da ücretsiz yol: ${claudeLink(soru)}.</p>`); $('#set').open = true; return; }
  const model = store.get(MODEL_STORE) || 'claude-opus-5-5';
  const box = add('bot', '<div class="who">Claude</div><p class="small">Düşünüyor…</p>');
  try {
    if (!sdk) sdk = (await import(SDK_PATH)).default;
    if (!client) client = new sdk({ apiKey: key, dangerouslyAllowBrowser: true });
    gecmis.push({ role: 'user', content: soru });
    const req = {
      model, max_tokens: 16000,
      system: [{ type: 'text', text: SYSTEM + '\n\n' + BILGI.metin, cache_control: { type: 'ephemeral' } }],
      messages: gecmis, output_config: { effort: 'medium' },
    };
    const stream = model === 'claude-opus-5-5'
      ? client.beta.messages.stream({ ...req, betas: ['server-side-fallback-2026-07-01'], fallbacks: 'default' })
      : client.messages.stream(req);
    let text = '';
    stream.on('text', (d) => { text += d; box.innerHTML = '<div class="who">Claude</div>' + md(text); log.scrollTop = log.scrollHeight; });
    const msg = await stream.finalMessage();
    gecmis.push({ role: 'assistant', content: msg.content });
    if (msg.stop_reason === 'refusal') box.innerHTML += '<p class="src">Claude bu soruya cevap vermedi. Soruyu farklı yazmayı dene.</p>';
    if (!text) box.innerHTML = '<div class="who">Claude</div><p>Cevap boş geldi. Tekrar dene.</p>';
  } catch (e) {
    if (gecmis.length && gecmis[gecmis.length - 1].role === 'user') gecmis.pop();
    const E = sdk || {};
    const why = E.AuthenticationError && e instanceof E.AuthenticationError ? 'API anahtarı geçersiz. Ayarlardan kontrol et.'
      : E.RateLimitError && e instanceof E.RateLimitError ? 'Çok sık soruldu ya da kredi limiti doldu. Biraz bekleyip tekrar dene.'
      : E.APIConnectionError && e instanceof E.APIConnectionError ? 'Claude sunucusuna bağlanılamadı. İnternet bağlantını kontrol et.'
      : e && e.status === 400 && /credit|balance/i.test(e.message || '') ? 'API hesabında kredi yok.'
      : 'Bir hata oldu: ' + esc((e && e.message) || e);
    box.innerHTML = `<div class="who">Claude</div><p>${why}</p><div class="act">${claudeLink(soru)}</div>`;
  }
}

// ---------- Soru akışı ----------
function hizliCevap(soru) {
  const r = yerelCevap(soru);
  let h = '<div class="who">Asistan · site bilgisi</div>';
  if (r.sss) {
    h += r.sss.c + `<p class="src">Ayrıntı: <a href="#${esc(r.sss.b)}">ilgili bölüm</a>${r.doc ? ` · <a href="${esc(r.doc.u)}">${esc(r.doc.t)}</a>` : ''}</p>`;
  } else if (r.doc) {
    const x = r.doc.x; h += `<p>Belgelerde şu bölüm ilgili görünüyor:</p><p><b>${esc(r.doc.t)}</b></p><p class="small">${esc(x.slice(0, 420))}${x.length > 420 ? '…' : ''}</p><p class="src"><a href="${esc(r.doc.u)}">Belgenin tamamı</a></p>`;
  } else {
    h += '<p>Bunu site bilgisinde bulamadım. Claude\'a sorabilirsin.</p>';
  }
  const rel = r.ilgili.map((i) => `<button type="button" data-q="${esc(i.s)}">${esc(i.s)}</button>`).join('');
  h += `<div class="act"><button type="button" data-claude="${esc(soru)}">Claude'a sor</button>${rel}</div>`;
  add('bot', h);
}

async function sor(soru) {
  soru = soru.trim(); if (!soru || busy) return;
  add('me', esc(soru));
  if (mode === 'fast') { hizliCevap(soru); return; }
  busy = true; try { await claudeSor(soru); } finally { busy = false; }
}

// ---------- Olaylar ----------
const setMode = (m) => { mode = m; $('#mFast').setAttribute('aria-pressed', m === 'fast'); $('#mClaude').setAttribute('aria-pressed', m === 'claude'); };
$('#mFast').onclick = () => setMode('fast');
$('#mClaude').onclick = () => setMode('claude');
$('#reset').onclick = () => { gecmis = []; [...log.children].slice(1).forEach((c) => c.remove()); };
$('#ask').addEventListener('submit', (e) => { e.preventDefault(); const v = $('#q').value; $('#q').value = ''; sor(v); });
$('#q').addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); $('#ask').requestSubmit(); } });
log.addEventListener('click', (e) => {
  const b = e.target.closest('[data-q],[data-claude],[data-copy]'); if (!b) return;
  if (b.dataset.q) sor(b.dataset.q);
  else if (b.dataset.claude !== undefined) { setMode('claude'); sor(b.dataset.claude); }
  else if (b.dataset.copy) navigator.clipboard?.writeText(b.dataset.copy).catch(() => {});
});
const ornek = ["Jetson'u ne besliyor?", 'Eksik parça var mı?', 'Pico pin planı nedir?', 'Ölçü sınırları nedir?', 'İlk test nasıl yapılır?', 'Wi-Fi kuralı nedir?'];
$('#sugg').innerHTML = ornek.map((s) => `<button type="button" data-q="${esc(s)}">${esc(s)}</button>`).join('');

$('#artLink').href = ARTIFACT_URL;
const showKey = () => { const k = store.get(KEY_STORE); $('#keyState').textContent = k ? `Kayıtlı anahtar: …${k.slice(-4)} · Model: ${store.get(MODEL_STORE) || 'claude-opus-5-5'}` : 'Kayıtlı anahtar yok.'; if (k) setMode('claude'); };
$('#model').value = store.get(MODEL_STORE) || 'claude-opus-5-5';
$('#save').onclick = () => { const k = $('#key').value.trim(); if (k) store.set(KEY_STORE, k); store.set(MODEL_STORE, $('#model').value); $('#key').value = ''; client = null; gecmis = []; showKey(); };
$('#del').onclick = () => { store.set(KEY_STORE, ''); client = null; gecmis = []; setMode('fast'); showKey(); };
showKey();
