// Sitenin butun sayfalarini kontrol eder (kirik baglanti, JS hatasi, tasma).
// Kullanim: cd docs && python3 -m http.server 8811 &  ;  cd tools/test && node site_kontrol.js
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const DOCS = path.resolve(__dirname, '../../docs');
const pages = [];
for (const f of fs.readdirSync(DOCS)) if (f.endsWith('.html')) pages.push(f);
for (const d of ['parca', 'adim']) for (const f of fs.readdirSync(path.join(DOCS, d))) pages.push(d + '/' + f);
(async () => {
  const b = await chromium.launch();
  const sorun = [];
  for (const [w, h] of [[1440, 900], [390, 844]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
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
  console.log(pages.length + ' sayfa'); console.log([...new Set(sorun)].join('\n') || 'SORUN YOK');
  await b.close();
})();
