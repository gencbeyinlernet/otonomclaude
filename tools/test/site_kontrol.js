// Sitenin butun sayfalarini kontrol eder (kirik baglanti, JS hatasi, tasma).
// Kullanim: cd docs && python3 -m http.server 8811 &  ;  cd tools/test && node site_kontrol.js
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const DOCS = path.resolve(__dirname, '../../docs');
const pages = [];
for (const f of fs.readdirSync(DOCS)) if (f.endsWith('.html')) pages.push(f);
for (const d of ['parca', 'adim', 'kilavuz']) for (const f of fs.readdirSync(path.join(DOCS, d))) pages.push(d + '/' + f);
(async () => {
  const b = await chromium.launch();
  const sorun = [];
  for (const [w, h] of [[1440, 900], [390, 844]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.addInitScript(o => { try { localStorage.setItem('otonom_giris', o); } catch (e) {} }, '70b977c88e6c92b45ba68d785840cba8698ba38f8902eabf179396f3fe4f7d5f');
    p.on('pageerror', e => sorun.push(w + ' JS ' + p.url() + ' ' + e.message));
    p.on('response', r => { if (r.status() >= 400 && r.url().startsWith('http://localhost')) sorun.push(w + ' ' + r.status() + ' ' + r.url()); });
    for (const pg of pages) {
      await p.goto('http://localhost:8811/' + pg, { waitUntil: 'load' });
      const r = await p.evaluate(() => {
        const out = { tasma: document.documentElement.scrollWidth - innerWidth, yerel: [] };
        document.querySelectorAll('img[src],source[src],video[poster],a[href],source[srcset],script[src],link[href]').forEach(el => {
          for (const at of ['src', 'href', 'poster', 'srcset']) { const v = el.getAttribute(at); if (v && !/^(https?:|#|mailto:|javascript:)/.test(v)) out.yerel.push(new URL(v, location.href).pathname); }
        });
        return out;
      });
      if (r.tasma > 0) sorun.push(w + ' TASMA ' + pg + ' ' + r.tasma);
      for (const u of r.yerel) { const f = path.join(DOCS, decodeURIComponent(u)); if (!fs.existsSync(f)) sorun.push('YOK ' + pg + ' -> ' + u); }
    }
    await p.close();
  }
  // Sifre kapisi: anahtarsiz acilista form gorunmeli, yanlis sifre reddedilmeli, dogru sifre acmali
  const g = await b.newPage();
  await g.goto('http://localhost:8811/kilavuz.html', { waitUntil: 'load' });
  if (!(await g.isVisible('#giris'))) sorun.push('SIFRE formu gorunmuyor');
  if (await g.isVisible('main')) sorun.push('SIFRE: icerik sifresiz gorunuyor');
  await g.fill('#giris input', '123456'); await g.click('#giris button');
  if (!(await g.isVisible('#giris'))) sorun.push('SIFRE: yanlis sifre kabul edildi');
  await g.fill('#giris input', '530053'); await g.click('#giris button');
  if (await g.$('#giris')) sorun.push('SIFRE: dogru sifre acmadi');
  if (!(await g.isVisible('main'))) sorun.push('SIFRE: icerik acilmadi');
  await g.goto('http://localhost:8811/urunler.html', { waitUntil: 'load' });
  if (await g.isVisible('#giris')) sorun.push('SIFRE: ikinci sayfada yeniden soruyor');
  await g.close();
  console.log(pages.length + ' sayfa'); console.log([...new Set(sorun)].join('\n') || 'SORUN YOK');
  await b.close();
})();
