{
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const safeUrl = (u) => (/^https:\/\//.test(u) ? u : '');

// Video bölümleri
const chapters = [[3, 'Şasi'], [7, 'Motor değişimi'], [13, 'Batarya'], [17, 'Motor sürücü'], [21, 'Güç dağıtımı'], [26, 'Üst kat'], [29, "Jetson: Wi-Fi sökümü, SSD"], [36, 'Pico'], [40, 'Kamera'], [44, 'Şalterler ve buton'], [49, 'Kablolama'], [53, 'Bitmiş araç'], [62, 'Kural kontrolü']];
$('#chap').innerHTML = chapters.map(([t, n]) => `<li><button data-t="${t}"><time>${Math.floor(t / 60)}:${String(t % 60).padStart(2, '0')}</time>${esc(n)}</button></li>`).join('');
$('#chap').addEventListener('click', (e) => {
  const b = e.target.closest('button'); if (!b) return;
  const v = $('#vid'); v.currentTime = +b.dataset.t; v.play().catch(() => {});
});

// Sunum
const N = 29, strip = $('#strip');
strip.innerHTML = Array.from({ length: N }, (_, i) => `<figure><img src="site/slayt/${String(i + 1).padStart(2, '0')}.jpg" alt="Slayt ${i + 1}" loading="${i < 2 ? 'eager' : 'lazy'}" width="1600" height="900"></figure>`).join('');
const cur = () => Math.round(strip.scrollLeft / (strip.clientWidth + 16));
const go = (i) => { i = Math.max(0, Math.min(N - 1, i)); strip.children[i].scrollIntoView({ behavior: 'smooth', block: 'nearest', inline: 'center' }); };
strip.addEventListener('scroll', () => { $('#cnt').textContent = `${cur() + 1} / ${N}`; }, { passive: true });
$('#prev').onclick = () => go(cur() - 1);
$('#next').onclick = () => go(cur() + 1);
strip.addEventListener('keydown', (e) => { if (e.key === 'ArrowRight') { e.preventDefault(); go(cur() + 1); } if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur() - 1); } });
$('#full').onclick = () => { const el = $('.deck'); (el.requestFullscreen ? el.requestFullscreen() : Promise.reject()).catch(() => {}); };

// Montaj adımları
const steps = [
  ['Şasiyi aç, say, ölç', 'sasi.jpg', ['Parçaları listeyle karşılaştır.', 'Teker dış yüzleri arası genişliği ölç.', 'Uzunluğu ve yüksekliği not al.', 'Vidaları ayrı kutuya koy.'], "Genişlik 20 cm'yi aşıyorsa montaja geçmeden çözüm bul.", 1],
  ['Arka motorları değiştir', 'adim02.jpg', ['Enkoderli orijinal motorları sök.', 'JGB37-520 enkodersiz motorları aynı yuvaya tak.', 'Tekerleri D mile oturt, vidayı sık.', 'Kabloları SOL / SAĞ diye etiketle.'], 'Kural: kameradan başka sensör yok. Enkoderli motor kullanılamaz.', 0],
  ['Bataryayı yerleştir', 'adim03.jpg', ['Bataryayı alt kata, ortaya koy.', 'Cırt cırt bantla sabitle.', 'XT60 ucu kolay sökülecek yöne baksın.'], 'Montaj boyunca batarya takılı olmasın.', 1],
  ['Motor sürücüyü bağla', 'adim04.jpg', ["VNH5019'u motorlara yakın sabitle.", 'Sol motor → M1A / M1B.', 'Sağ motor → M2A / M2B.', 'VIN / GND: motor kesme şalterinden.'], 'Motor ters dönerse iki ucunu yer değiştir ya da yazılımda düzelt.', 0],
  ['Güç dağıtımını kur', 'adim05.jpg', ['Batarya → 15 A sigorta → ana şalter.', 'XT60 Y ile üç kola ayır.', 'Jetson koluna 5 A sigorta koy.', "UBEC'i 6,0 V'a ayarla."], "Bütün GND'ler ortak olmalı.", 0],
  ['Üst katı kapat', 'adim06.jpg', ['Kabloları üst kattaki deliklerden geçir.', 'Üst plakayı ara direklere vidala.', 'Kabloları kablo bağıyla topla.'], 'Kablolar tekere ve servo koluna değmemeli.', 0],
  ["Jetson'u hazırla", 'adim07.jpg', ['Wi-Fi / BT kartını M.2 E yuvasından sök.', "SSD'yi M.2 M (2280) yuvasına tak.", "JetPack'i SSD'ye kur."], 'Kural: Wi-Fi ve Bluetooth kapalı olmalı. Kartı sökmek en güvenli yol.', 1],
  ["Jetson'u yerleştir", 'adim08.jpg', ["Jetson'u üst kata, ortaya koy.", 'Fanın üstü açık kalsın.', 'Jetson kolundaki DC jakı tak.', 'Masa başında 19 V adaptörü kullan.'], 'Takmadan önce multimetreyle ölç: DC jakın iç ucu +.', 1],
  ['Pico ve seviye dönüştürücü', 'adim09.jpg', ["Pico'ya pin başlıklarını lehimle.", "Pico'yu USB ile Jetson'a bağla.", 'Sinyal kablolarını pin planına göre tak.', 'Seviye dönüştürücü yalnızca gerekirse.'], "Pico, Jetson'dan gelen komutu PWM sinyaline çevirir.", 0],
  ['Kamera ve QR kod', 'adim10.jpg', ['Kamerayı 3B baskı direğe, öne bakacak şekilde tak.', "USB kablosunu Jetson'a bağla.", 'QR kodu gövdede görünür yere yapıştır.'], 'Kamera açısını test sırasında ayarla.', 0],
  ['Şalterler, buton, LED', 'adim11.jpg', ['İki şalteri kontrol paneline tak.', 'Başlat butonu: GP16 ↔ GND.', 'LED: GP17 → 330 Ω → LED → GND.'], 'Başlat butonu 50 puan. Kolay ulaşılan yerde olmalı.', 0],
  ['Kablolama ve son kontrol', 'adim12.jpg', ['Kabloları kablo bağıyla topla.', 'Her bağlantıyı tek tek kontrol et.', 'Aracı 20 × 30 × 25 cm kutuya göre ölç.'], 'İkinci aracı aynı adımlarla kur. İki araç birebir aynı olmalı.', 0],
];
$('#steps').innerHTML = steps.map(([t, img, li, note, warn], i) => `<article class="card step"><img src="site/img/${img}" alt="Adım ${i + 1}: ${esc(t)}" loading="lazy"><div class="in"><span class="num">Adım ${i + 1} / 12</span><h3>${esc(t)}</h3><ol>${li.map((x) => `<li>${esc(x)}</li>`).join('')}</ol><p class="note${warn ? ' warn' : ''}">${esc(note)}</p></div></article>`).join('');

// İlk test
const tests = ['Batarya takılı değilken multimetreyle + ile − arasında kısa devre var mı bak.', 'İki şalter kapalıyken bataryayı tak.', 'Ana şalteri aç. UBEC çıkışı 6,0 V mu ölç.', 'Jetson açılıyor mu? Fan dönüyor mu?', 'Tekerler havadayken motor kesme şalterini aç, motorları dene.', 'Servo orta konumda tekerler düz duruyor mu?', "Buton ve LED'i dene. Batarya 10,5 V'a inince şarja al.", 'Hepsi tamamsa yerel pistte ilk sürüş.'];
$('#tests').innerHTML = tests.map((t, i) => `<div class="card"><div class="in"><span class="num step" style="font:700 28px 'Space Grotesk';color:${i === 7 ? 'var(--green)' : 'var(--accInk)'}">${i === 7 ? '✓' : i + 1}</span><p>${esc(t)}</p></div></div>`).join('');

// Parçalar
const parts = [
  ['sasi', 'Hiwonder Ackermann şasi', ['Gövde ve ön direksiyon', 'LD-1501MG servo ile gelir', 'Enkoderli motorları sökülecek'], '2 adet · alındı'],
  ['p_jetson', 'Jetson Orin Nano Super 8 GB', ['Görüntüyü işler, kararı verir', '67 TOPS · 8 GB bellek', 'Güç girişi 9–20 V'], '2 adet'],
  ['p_ssd', 'WD Blue SN580 500 GB', ['NVMe M.2 2280', "Jetson'un altına takılır", 'Sistem ve modeller burada'], '2 adet'],
  ['p_kamera', 'Arducam B0200 kamera', ['Aracın tek sensörü', 'Sony IMX291 · 1080p · ≈100°', 'USB · sürücü gerekmez'], '2 adet (+1 yedek önerilir)'],
  ['p_motor', 'JGB37-520 motor, enkodersiz', ['12 V · ≈320 RPM', 'Arka tekerleri iter', 'Enkoder yok → kurala uygun'], '6 adet · 4 + 2 yedek'],
  ['p_servo', 'LD-1501MG servo', ['Ön tekerleri çevirir', 'Metal dişli · 6–8,4 V', 'UBEC ile 6,0 V beslenir'], 'Şasi ile gelir'],
  ['p_vnh5019', 'Pololu Dual VNH5019', ['2 kanal · 12 A sürekli', 'Besleme 5,5–24 V', '3,3 V sinyalle çalışır'], '2 adet'],
  ['p_pico', 'Raspberry Pi Pico', ['RP2040 · 133 MHz', "USB ile Jetson'a bağlanır", 'Motor ve servoya PWM üretir'], '3 adet · 2 + 1 yedek'],
  ['p_seviye', 'Seviye dönüştürücü', ['4 kanal · 3,3 V ↔ 5 V', 'Yalnızca gerekirse', 'Pico pinlerini korur'], '5 adet'],
  ['p_baslat', 'Başlat butonu + LED', ['WD16H-P0 buton', 'Yarışı başlatır: 50 puan', 'Yeşil LED: araç hazır'], '4 buton'],
  ['p_batarya', '3S LiPo batarya', ['11,1 V · 2200 mAh · 40C', 'XT60 uç', 'Hücre başına 3,5 V altına inme'], '2 adet'],
  ['p_ubec', 'Hobbywing UBEC 5A', ['Servoyu 6,0 V ile besler', '5 A sürekli akım', '5 / 6 / 7,4 V seçilir'], '2 adet'],
  ['p_guvenlik', 'Şalter + sigorta', ['KCD1 ana şalter', 'KCD1 motor kesme', '15 A ana + 5 A Jetson sigortası'], 'Araç başına 2 şalter'],
  ['p_kablolar', 'Kablolar', ['XT60 1→2 Y kablo', '16 AWG kırmızı / siyah', "Bütün GND'ler ortak"], '6 Y kablo'],
];
$('#parts').innerHTML = parts.map(([img, t, li, q]) => `<article class="card part"><img src="site/img/${img}.jpg" alt="${esc(t)} 3B çizimi" loading="lazy"><div class="in"><h3>${esc(t)}</h3><ul>${li.map((x) => `<li>${esc(x)}</li>`).join('')}</ul><span class="tag">${esc(q)}</span></div></article>`).join('');

// Güç hattı
const B = (t, s, c = '') => `<span class="box ${c}">${esc(t)}<small>${esc(s)}</small></span>`, A = '<span class="arr">→</span>';
const flow = [
  ['Ana hat', [B('Batarya', '3S · 11,1 V'), B('15 A sigorta', 'kısa devreye karşı', 'red'), B('Ana şalter', 'KCD1', 'red'), B('XT60 Y', '3 kola ayrılır')]],
  ['Motor kolu', [B('Motor kesme', 'KCD1', 'red'), B('VNH5019', 'VIN / GND'), B('2 arka motor', 'M1 sol · M2 sağ')]],
  ['Jetson kolu', [B('5 A sigorta', 'alınacak (×4)', 'acc'), B('DC jak', '5,5 × 2,5 · iç uç +'), B('Jetson', 'giriş 9–20 V')]],
  ['Servo kolu', [B('UBEC', '6,0 V çıkış'), B('Servo', 'LD-1501MG')]],
];
$('#flow').innerHTML = flow.map(([l, bs]) => `<div class="row"><b>${l}</b><div class="chain">${bs.join(A)}</div></div>`).join('');

// Pinler
const pins = [['GP2 · GP3', 'M1INA · M1INB', 'Sol motor yönü'], ['GP4', 'M1PWM', 'Sol motor hızı'], ['GP6 · GP7', 'M2INA · M2INB', 'Sağ motor yönü'], ['GP8', 'M2PWM', 'Sağ motor hızı'], ['GP15', 'Servo sinyal', 'Direksiyon · 50 Hz'], ['GP16', 'Başlat butonu → GND', 'İç pull-up açık'], ['GP17', '330 Ω → LED → GND', 'Hazır ışığı'], ['3V3(OUT)', 'VNH5019 VDD', 'Mantık beslemesi'], ['GND', 'Ortak GND', 'Bütün toprak hatları']];
$('#pins').innerHTML = pins.map((r) => `<tr>${r.map((c) => `<td>${esc(c)}</td>`).join('')}</tr>`).join('');

// Ürünler ve dosyalar (veri.js)
const V = window.VERI || { urunler: { alinan: [], takimda: [], iade: [] }, dosyalar: [] };
const sat = (p) => (safeUrl(p.link) ? `<a href="${esc(p.link)}" target="_blank" rel="noopener">${esc(p.satici)}</a>` : esc(p.satici));
$('#prod').innerHTML = V.urunler.alinan.map((p) => `<tr><td><b>${esc(p.ad)}</b>${p.detay ? `<br><span class="small">${esc(p.detay)}</span>` : ''}</td><td class="n">${esc(p.adet)}</td><td>${sat(p)}</td><td>${esc(p.gorev)}</td></tr>`).join('');
$('#own').innerHTML = V.urunler.takimda.map((p) => `<tr><td>${esc(p.ad)}</td><td class="n">${esc(p.adet)}</td><td>${esc(p.not)}</td></tr>`).join('');
$('#ret').innerHTML = V.urunler.iade.map((p) => `<tr><td>${esc(p.ad)}<br><span class="small">${sat(p)}</span></td><td class="n">${esc(p.adet)}</td><td>${esc(p.not)}</td></tr>`).join('');
$('#tutar').innerHTML = (V.urunler.tutar || []).map(([k, v]) => `<tr><td>${esc(k)}</td><td class="n">${esc(v)}</td></tr>`).join('') + (V.urunler.toplam || []).map(([k, v]) => `<tr class="sum"><td>${esc(k)}</td><td class="n">${esc(v)}</td></tr>`).join('');
$('#istege').innerHTML = (V.urunler.istege || []).map(([k, v]) => `<tr><td><b>${esc(k)}</b></td><td>${esc(v)}</td></tr>`).join('');
const kartlar = ['01_sasi Şasi', '02_jetson Jetson Orin Nano', '03_ssd SSD', '04_kamera Kamera', '05_motor Motor', '06_servo Servo', '07_pico Pico', '08_vnh5019 VNH5019', '09_batarya Batarya', '10_ubec UBEC', '11_guvenlik Şalter ve sigorta', '12_baslat Başlat butonu', '13_seviye Seviye dönüştürücü', '14_kablolar Kablolar'];
$('#kartlar').innerHTML = kartlar.map((k) => { const i = k.indexOf(' '), f = 'parca_' + k.slice(0, i); return `<a href="gorseller/${f}.png" target="_blank" rel="noopener"><img src="site/img/k_${f}.jpg" alt="${esc(k.slice(i + 1))} parça kartı" loading="lazy"><span>${esc(k.slice(i + 1))}</span></a>`; }).join('');
$('#files').innerHTML = V.dosyalar.map((f) => `<li><a href="${esc(f.yol)}" download><span>${esc(f.ad)}<br><small>${esc(f.not)}</small></span><small>${esc(f.boy)}</small></a></li>`).join('');

// Tablolarda telefon etiketleri
for (const t of document.querySelectorAll('table.stack')) {
  const h = [...t.querySelectorAll('thead th')].map((x) => x.textContent);
  for (const tr of t.querySelectorAll('tbody tr')) [...tr.cells].forEach((c, i) => { c.dataset.l = h[i] || ''; });
}
}
