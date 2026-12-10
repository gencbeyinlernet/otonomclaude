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
$('#steps').innerHTML = steps.map(([t, img, li, note, warn], i) => { const n = String(i + 1).padStart(2, '0'); return `<article class="card step"><video class="auto" muted loop playsinline preload="none" poster="site/klip/adim_${n}.jpg" data-src="site/klip/adim_${n}.mp4" aria-label="Adım ${i + 1}: ${esc(t)} videosu"></video><div class="in"><span class="num">Adım ${i + 1} / 12</span><h3>${esc(t)}</h3><ol>${li.map((x) => `<li>${esc(x)}</li>`).join('')}</ol><p class="note${warn ? ' warn' : ''}">${esc(note)}</p><a class="dl" href="site/klip/adim_${n}.mp4" download>Bu adımın videosunu indir</a></div></article>`; }).join('');

// İlk test
const tests = ['Batarya takılı değilken multimetreyle + ile − arasında kısa devre var mı bak.', 'İki şalter kapalıyken bataryayı tak.', 'Ana şalteri aç. UBEC çıkışı 6,0 V mu ölç.', 'Jetson açılıyor mu? Fan dönüyor mu?', 'Tekerler havadayken motor kesme şalterini aç, motorları dene.', 'Servo orta konumda tekerler düz duruyor mu?', "Buton ve LED'i dene. Batarya 10,5 V'a inince şarja al.", 'Hepsi tamamsa yerel pistte ilk sürüş.'];
$('#tests').innerHTML = tests.map((t, i) => `<div class="card"><div class="in"><span class="num step" style="font:700 28px 'Space Grotesk';color:${i === 7 ? 'var(--green)' : 'var(--accInk)'}">${i === 7 ? '✓' : i + 1}</span><p>${esc(t)}</p></div></div>`).join('');

// Parçalar: tek tek (animasyon + görsel + açıklama)
const parts = [
  { id: 'sasi', f: '01_sasi', img: 'sasi', t: 'Hiwonder Ackermann şasi', adim: 'Adım 1 ve 6', adet: '2 adet · alındı',
    nedir: 'Aracın iskeleti: iki katlı alüminyum gövde, 4 teker ve Ackermann direksiyon. LD-1501MG servo takılı gelir.',
    isi: 'Bütün parçaları taşır. Ön tekerler servo ile döner (gerçek araba gibi), arka tekerleri iki motor iter.',
    tak: ['Parçaları kutudan çıkar, listeyle say.', 'Teker dış yüzleri arası genişliği, uzunluğu ve yüksekliği ölç.', 'Üst plakayı ara direklerden sök; alt kat açılır.', 'Vidaları ayrı bir kutuda sakla.'],
    bag: 'Mekanik parça; elektrik bağlantısı yok.',
    dikkat: "Genişlik tahminen 24–25 cm. 20 cm'yi aşıyorsa montaja geçmeden çözüm bul." },
  { id: 'jetson', f: '02_jetson', img: 'p_jetson', t: 'Jetson Orin Nano Super 8 GB', adim: 'Adım 7–8', adet: '2 adet',
    nedir: 'NVIDIA Jetson Orin Nano Super geliştirme kiti: aracın ana bilgisayarı. 67 TOPS yapay zekâ gücü, 8 GB bellek.',
    isi: "Kamera görüntüsünden şeridi, tabelayı ve engeli çıkarır. Direksiyon ve hız kararını verir, komutu Pico'ya yollar.",
    tak: ['Wi-Fi/BT kartını M.2 Key E yuvasından sök (kart modülün altındaysa önce modülü çıkar).', "SSD'yi M.2 Key M (2280) yuvasına tak.", 'Üst kata, ortaya M3 aralayıcılarla vidala; fanın üstü açık kalsın.', 'Jetson kolundaki DC jakı tak.'],
    bag: 'Güç: 5 A sigorta → DC jak 5,5 × 2,5 (iç uç +) → giriş 9–20 V. Kamera ve Pico USB ile bağlanır.',
    dikkat: 'DC jakı takmadan önce multimetreyle ölç: iç uç + olmalı. Ekran için DisplayPort kullan (HDMI yok).' },
  { id: 'ssd', f: '03_ssd', img: 'p_ssd', t: 'WD Blue SN580 500 GB SSD', adim: 'Adım 7', adet: '2 adet',
    nedir: 'NVMe M.2 2280 hızlı depolama.',
    isi: "İşletim sistemi (JetPack), yazılım ve yapay zekâ modelleri burada durur. microSD'den çok daha hızlı ve dayanıklı.",
    tak: ["Jetson'un altındaki M.2 Key M (2280) yuvasını bul.", "SSD'yi açılı tak, düz bastır, vidasını sık.", "JetPack'i SDK Manager ile SSD'ye kur."],
    bag: "Jetson'un M.2 Key M yuvası. Ayrı kablo yok.",
    dikkat: 'Wi-Fi kartının yuvasıyla (Key E) karıştırma.' },
  { id: 'kamera', f: '04_kamera', img: 'p_kamera', t: 'Arducam B0200 kamera', adim: 'Adım 10', adet: '2 adet (+1 yedek önerilir)',
    nedir: 'Sony IMX291 sensörlü USB kamera: 1080p, ≈100° geniş açı.',
    isi: 'Aracın tek sensörü. Yolu görür; Jetson şerit, tabela ve engeli bu görüntüden çıkarır.',
    tak: ['3B baskı kamera direğini üst katın önüne vidala.', 'Kamerayı direğe, öne ve hafif yere bakacak şekilde vidala.', "USB kablosunu Jetson'a tak, kabloyu direğe kablo bağıyla tuttur.", 'QR kodu gövdede görünür yere yapıştır.'],
    bag: 'USB (UVC) → Jetson. Sürücü gerekmez.',
    dikkat: 'Kural: kameradan başka sensör yok. Kamera açısını test sırasında ayarla.' },
  { id: 'motor', f: '05_motor', img: 'p_motor', t: 'JGB37-520 motor, enkodersiz', adim: 'Adım 2', adet: '6 adet · 4 takılı + 2 yedek',
    nedir: '12 V redüktörlü (dişli kutulu) DC motor: ≈320 RPM, 6 mm D mil, enkodersiz.',
    isi: 'Arka tekerleri döndürür; aracı ileri ve geri sürer.',
    tak: ['Arka tekerleri ve enkoderli orijinal motorları sök.', 'Yeni motoru aynı brakete, aynı vidalarla tak.', 'Tekeri D mile oturt, vidasını sık.', 'Kabloları SOL / SAĞ diye etiketle.'],
    bag: 'Sol motor → VNH5019 M1A / M1B. Sağ motor → M2A / M2B.',
    dikkat: 'Enkoder de sensördür; kural gereği enkodersiz motor. Motor ters dönerse iki ucunu yer değiştir ya da yazılımda düzelt.' },
  { id: 'servo', f: '06_servo', img: 'p_servo', t: 'LD-1501MG servo', adim: 'Adım 5 ve 9', adet: "Şasi ile gelir · yedeği Hiwonder'a sorulacak",
    nedir: 'Metal dişli, yüksek torklu servo (≈17 kg·cm). Şasiyle takılı gelir.',
    isi: 'Ön tekerleri sağa ve sola çevirir: aracın direksiyonu.',
    tak: ['Servo şasiyle takılı gelir; yerinden sökme.', "Güç uçlarını (+, −) UBEC'in 6,0 V çıkışına bağla.", "Sinyal ucunu Pico GP15'e bağla.", 'İlk testte servoyu orta konuma al; tekerler düz değilse servo kolunu bir diş kaydır.'],
    bag: 'Güç: UBEC 6,0 V. Sinyal: Pico GP15 (50 Hz). GND ortak.',
    dikkat: 'Servo en fazla 8,4 V kaldırır; bataryaya doğrudan bağlama.' },
  { id: 'pico', f: '07_pico', img: 'p_pico', t: 'Raspberry Pi Pico', adim: 'Adım 9', adet: '3 adet · 2 takılı + 1 yedek',
    nedir: 'RP2040 mikrodenetleyici kartı: 133 MHz, 3,3 V mantık seviyesi.',
    isi: "Jetson'dan USB ile komut alır. Motor sürücüye ve servoya PWM sinyali üretir, butonu okur, LED'i yakar.",
    tak: ['Pin başlıklarını lehimle.', 'Üst kata aralayıcıyla ya da çift taraflı bantla sabitle.', "Micro USB kablosuyla Jetson'a bağla.", 'Sinyal kablolarını pin planına göre tak.'],
    bag: 'GP2 · GP3 · GP4 → sol motor; GP6 · GP7 · GP8 → sağ motor; GP15 → servo; GP16 → buton; GP17 → LED; 3V3(OUT) → VNH5019 VDD; GND ortak.',
    dikkat: "Jetson'dan 200 ms komut gelmezse Pico motorları durdurmalı (yazılımda)." },
  { id: 'vnh', f: '08_vnh5019', img: 'p_vnh5019', t: 'Pololu Dual VNH5019', adim: 'Adım 4', adet: '2 adet',
    nedir: 'Çift kanallı motor sürücü: kanal başına 12 A sürekli, besleme 5,5–24 V.',
    isi: "Pico'nun zayıf sinyalini motorların çektiği yüksek akıma çevirir. Hızı ve yönü ayarlar.",
    tak: ['Alt kata, motorlara yakın sabitle.', "Sol motoru M1A / M1B'ye, sağ motoru M2A / M2B'ye bağla.", "VIN / GND'yi motor kesme şalterinden gelen kola bağla.", "Sinyal pinlerini Pico'ya pin planına göre bağla."],
    bag: 'Güç: motor kesme şalteri → VIN / GND. Sinyal: Pico (INA, INB, PWM). VDD ← Pico 3V3.',
    dikkat: 'Motor kesme şalteri yalnızca motorları durdurur; Jetson açık kalır.' },
  { id: 'batarya', f: '09_batarya', img: 'p_batarya', t: 'ProFuse 3S Li-Po batarya', adim: 'Adım 3', adet: '2 adet (2 daha önerilir)',
    nedir: '3 hücreli Li-Po: 11,1 V (dolu 12,6 V), 2200 mAh, 40C, XT60 fiş.',
    isi: 'Aracın bütün enerjisi: motorlar, Jetson ve servo (UBEC üzerinden).',
    tak: ['Alt kata, ortaya koy.', 'Cırt cırt bantla sabitle.', 'XT60 ucu kolay sökülecek yöne baksın.', 'Montaj bitene kadar fişi takma.'],
    bag: 'XT60 → 15 A sigorta → ana şalter → XT60 Y.',
    dikkat: "Hücre başına 3,5 V'a (toplam 10,5 V) inince şarja al. Balanslı şarj cihazıyla, güvenlik çantasında şarj et." },
  { id: 'ubec', f: '10_ubec', img: 'p_ubec', t: 'Hobbywing UBEC 5A', adim: 'Adım 5', adet: '2 adet',
    nedir: 'Voltaj düşürücü: çıkış 5,0 / 6,0 / 7,4 V seçilir, 5 A sürekli akım.',
    isi: "Batarya 12,6 V'a çıkar, servo en fazla 8,4 V kaldırır. UBEC servoya 6,0 V verir.",
    tak: ['Alt kata, servoya yakın sabitle.', "Çıkışı kılavuzdaki jumper ayarıyla 6,0 V'a ayarla.", "Girişini XT60 Y'nin servo koluna bağla.", 'Çıkışını servoya bağla.'],
    bag: 'Giriş: XT60 Y servo kolu. Çıkış: servo + ve −.',
    dikkat: 'Servoyu takmadan önce çıkışı multimetreyle ölç: 6,0 V olmalı.' },
  { id: 'guvenlik', f: '11_guvenlik', img: 'p_guvenlik', t: 'Şalter ve sigorta', adim: 'Adım 5 ve 11', adet: 'Araç başına 2 şalter + sigortalar',
    nedir: 'İki KCD1 şalter ve bıçak sigorta yuvası: 15 A ana sigorta, 5 A Jetson sigortası.',
    isi: 'Sigorta kısa devrede hattı keser, yangını önler. Ana şalter aracı açıp kapatır; motor kesme şalteri yalnızca motorları durdurur.',
    tak: ['15 A sigortayı bataryadan hemen sonra ana hatta bağla.', 'Ana şalteri sigortadan sonra bağla.', "Motor kesme şalterini motor kolunda, VNH5019'dan önce bağla.", 'Jetson koluna 5 A sigorta koy.', 'İki şalteri kolay ulaşılan kontrol paneline tak.'],
    bag: 'Batarya → 15 A sigorta → ana şalter → XT60 Y → motor kesme → VNH5019; ayrıca 5 A sigorta → Jetson.',
    dikkat: '5 A sigorta ×4 henüz alınmadı (tek eksik).' },
  { id: 'baslat', f: '12_baslat', img: 'p_baslat', t: 'Başlat butonu ve LED', adim: 'Adım 11', adet: '4 buton',
    nedir: 'WD16H-P0 16 mm metal anlık buton, yeşil LED ve 330 Ω direnç.',
    isi: 'Butona basınca araç yarışa başlar (şartnamede 50 puan). Yeşil LED "yazılım hazır" demektir.',
    tak: ["Butonu ve LED'i kontrol paneline tak.", 'Buton: GP16 ↔ GND (Pico iç pull-up açık).', 'LED: GP17 → 330 Ω → LED uzun bacak (+); kısa bacak → GND.'],
    bag: "Buton GP16'ya, LED GP17'ye. İkisi de Pico'ya bağlanır.",
    dikkat: 'Buton kolay ulaşılan yerde olmalı.' },
  { id: 'seviye', f: '13_seviye', img: 'p_seviye', t: 'Seviye dönüştürücü', adim: 'Adım 9', adet: '5 adet · 2 takılı + 3 yedek',
    nedir: '4 kanallı, çift yönlü dönüştürücü: 3,3 V ↔ 5 V.',
    isi: 'Pico 3,3 V ile çalışır. 5 V isteyen bir sinyal olursa güvenle çevirir, Pico pinlerini korur.',
    tak: ['Pin başlıklarını lehimle.', 'LV → 3,3 V, HV → 5 V, GND → ortak GND.', 'Pico pinini LV tarafına, 5 V cihazı HV tarafına bağla.'],
    bag: 'Yalnızca 5 V sinyal isteyen bir cihaz varsa, Pico ile o cihaz arasına.',
    dikkat: 'VNH5019 3,3 V sinyalle doğrudan çalışır; dönüştürücü yalnızca gerekirse.' },
  { id: 'kablolar', f: '14_kablolar', img: 'p_kablolar', t: 'Kablolar', adim: 'Adım 5 ve 12', adet: '6 Y kablo · 16 AWG kırmızı ×4, siyah ×2',
    nedir: 'XT60 1→2 Y kablolar, 16 AWG silikon kablo (kırmızı / siyah), XT60 konnektörler, 5,5 × 2,5 mm DC jak.',
    isi: 'Bataryanın gücünü motor, Jetson ve servo kollarına dağıtır.',
    tak: ['Ana hattı kur: batarya → sigorta → ana şalter.', 'XT60 Y kablolarla üç kola ayır: motor, Jetson, servo.', 'Lehimleri makaronla yalıt.', 'Kabloları kablo bağıyla topla.'],
    bag: "Kırmızı = +, siyah = −. Bütün GND'ler ortak.",
    dikkat: 'Kablolar tekere ve servo koluna değmemeli.' },
];
$('#pchips').innerHTML = parts.map((p, i) => `<a href="#p-${p.id}">${i + 1}. ${esc(p.t)}</a>`).join('');
$('#parts').innerHTML = parts.map((p, i) => {
  const k = `parca_${p.f}`;
  return `<article class="pd" id="p-${p.id}">
  <div class="pm">
    <video class="auto" muted loop playsinline preload="none" poster="site/klip/${k}.jpg" data-src="site/klip/${k}.mp4" aria-label="${esc(p.t)}: animasyonlu montaj"></video>
    <div class="pth">
      <a href="site/img/${p.img}.jpg" target="_blank" rel="noopener"><img src="site/img/${p.img}.jpg" alt="${esc(p.t)} görseli" loading="lazy"><span>Görsel</span></a>
      <a href="gorseller/${k}.png" target="_blank" rel="noopener"><img src="site/img/k_${k}.jpg" alt="${esc(p.t)} parça kartı" loading="lazy"><span>Parça kartı</span></a>
    </div>
  </div>
  <div class="pt">
    <span class="num">Parça ${i + 1} / ${parts.length} · ${esc(p.adim)}</span>
    <h3>${esc(p.t)}</h3>
    <dl>
      <dt>Nedir?</dt><dd>${esc(p.nedir)}</dd>
      <dt>Ne işe yarar?</dt><dd>${esc(p.isi)}</dd>
      <dt>Nasıl takılır?</dt><dd><ol>${p.tak.map((x) => `<li>${esc(x)}</li>`).join('')}</ol></dd>
      <dt>Bağlantı</dt><dd>${esc(p.bag)}</dd>
    </dl>
    <p class="note warn">${esc(p.dikkat)}</p>
    <p class="pf"><span class="tag">${esc(p.adet)}</span><a href="site/klip/${k}.mp4" download>Animasyonu indir (MP4)</a></p>
  </div>
</article>`;
}).join('');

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
const gruplar = [...new Set(V.dosyalar.map((f) => f.grup))];
$('#files').innerHTML = gruplar.map((g) => `<h3>${esc(g)}</h3><ul class="files">${V.dosyalar.filter((f) => f.grup === g).map((f) => `<li><a href="${esc(f.yol)}" download><span>${esc(f.ad)}<br><small>${esc(f.not)}</small></span><small>${esc(f.boy)}</small></a></li>`).join('')}</ul>`).join('');

// Videolar: ekrana gelince sessiz ve döngüde oynar (GIF gibi), çıkınca durur; dokununca durur / oynar.
const azHareket = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const oynat = (v) => { if (!v.src) v.src = v.dataset.src; v.play().catch(() => {}); };
const izle = 'IntersectionObserver' in window && !azHareket ? new IntersectionObserver((es) => es.forEach((e) => {
  const v = e.target; if (e.isIntersecting) { if (!v.dataset.dur) oynat(v); } else v.pause();
}), { threshold: 0.5 }) : null;
for (const v of document.querySelectorAll('video.auto')) {
  if (!izle) { v.src = v.dataset.src; v.controls = true; continue; }
  izle.observe(v);
  v.addEventListener('click', () => { if (v.paused) { delete v.dataset.dur; oynat(v); } else { v.pause(); v.dataset.dur = '1'; } });
}

// Tablolarda telefon etiketleri
for (const t of document.querySelectorAll('table.stack')) {
  const h = [...t.querySelectorAll('thead th')].map((x) => x.textContent);
  for (const tr of t.querySelectorAll('tbody tr')) [...tr.cells].forEach((c, i) => { c.dataset.l = h[i] || ''; });
}
}
