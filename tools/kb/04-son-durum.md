# Son Durum: Alınanlar, Kablolama, Montaj (10.12.2026)

Takım: Rize Borsa İstanbul MTAL, Bilişim Teknolojileri. Hedef: MEB Robot Yarışması Otonom Araç kategorisinde birincilik, birebir aynı 2 araç, toplam bütçe 220.000 TL.

## 1. Bir araçta neler var

| Parça | Görev | 2 araç için adet |
|---|---|---|
| Hiwonder Ackermann şasi | Gövde ve direksiyon; LD-1501MG servo ile gelir | 2 (alındı) |
| NVIDIA Jetson Orin Nano Super Developer Kit 8 GB | Kamera görüntüsünü işler, karar verir (67 TOPS) | 2 |
| WD Blue SN580 500 GB NVMe (M.2 2280) | İşletim sistemi ve modeller; Jetson'un altına takılır | 2 |
| Arducam B0200 (Sony IMX291, 1080p, ≈100°, USB UVC) | Aracın tek sensörü | 2 (+1 yedek önerilir) |
| JGB37-520 12 V ≈320 RPM enkodersiz motor (6 mm D mil) | Arka tekerler | 6 (4 takılı + 2 yedek) |
| LD-1501MG servo (17 kg·cm, metal dişli, 6–8,4 V) | Ön tekerleri çevirir | şasiyle gelir |
| Pololu Dual VNH5019 (5,5–24 V, kanal başına 12 A sürekli, 3,3 V sinyal uyumlu) | İki arka motoru sürer | 2 |
| Raspberry Pi Pico (pin başlıksız, kablosuz modül yok) | Motor ve servo PWM sinyali, buton, LED | 3 (2 + 1 yedek); pin header lehimlenecek |
| ProFuse 11,1 V 3S 2200 mAh 40C Li-Po, XT60 | Aracın tüm enerjisi | 2 (2 tane daha önerilir) |
| Hobbywing UBEC 5A V2-Air (5,0 / 6,0 / 7,4 V seçilir) | Servoyu 6,0 V ile besler | 2 |
| KCD1 şalter | Ana şalter + motor kesme şalteri | 6 (araç başına 2 + 2 yedek) |
| Bıçak sigorta yuvası, 15 A sigorta | Ana hat koruması | 6 + 6 |
| 5 A bıçak sigorta | Jetson hattı koruması | **4 adet alınacak (tek eksik)** |
| XT60 1→2 Y kablo | Gücü motor, Jetson ve servo kollarına böler | 6 |
| 16 AWG silikon kablo (kırmızı ×4, siyah ×2), 52'li XT60 konnektör seti ×2 | Güç kabloları | |
| 5,5 × 2,5 mm DC jak | Jetson güç girişi | 4 |
| 4 kanal seviye dönüştürücü (3,3 ↔ 5 V) | Gerekirse sinyal için | 5 |
| WD16H-P0 16 mm anlık buton + yeşil LED + 330 Ω | Başlat butonu (50 puan) ve "hazır" ışığı | 4 buton |
| M3 aralayıcı seti, M3 vida seti | Montaj | 1 + 1 |

Takımda zaten var: Li-Po balanslı şarj cihazı, 128 GB microSD, DisplayPort kablosu/adaptör (Jetson'da HDMI yok, DisplayPort var), micro USB kablo ×3, 1×40 pin header ×3, jumper kablolar, LED'ler.

İade edilecekler: MG995 servo ×4 (şasinin LD-1501MG servosu kullanılacak), 12 V 107 RPM motor ×4 (yavaş), TB6612FNG ×4 (akımı yetersiz, VNH5019 alındı).

Maliyet: siparişler ≈106.400 TL, iadeler düşülünce ≈102.500 TL, şasi dahil ≈138.500 TL. Bütçe 220.000 TL.

Tahmini tutar dökümü (Jetson ve batarya fiyatları satıcı sayfalarından, diğerleri tahmini ±%10, kargo hariç):

| Kalem | TL |
|---|---|
| Jetson Orin Nano Super ×2 (31.137,60 TL/adet) | 62.275 |
| Pololu Dual VNH5019 ×2 (≈6.628 TL/adet) | ≈13.256 |
| Arducam ×2 | ≈8.180 |
| WD SN580 SSD ×2 | ≈5.000 |
| ProFuse batarya ×2 (2.448 TL/adet) | 4.896 |
| JGB37-520 motor ×6 | ≈2.495 |
| Pico ×3 ve küçük parçalar (kablo, konnektör, şalter, sigorta, vida) | ≈4.750 |
| Hobbywing UBEC ×2 | ≈1.600 |
| İade edilecekler (MG995, 107 RPM motor, TB6612) | ≈3.950 |
| Siparişlerin toplamı | ≈106.400 |
| İadeler düşülünce | ≈102.500 |
| Şasi (36.000 TL) dahil genel toplam | ≈138.500 |

Zorunlu eksik: 5 A bıçak sigorta ×4. Önerilen (isteğe bağlı): ProFuse 2200 mAh ×2 (toplam 4 olur), Arducam ×1 yedek, Li-Po güvenlik (şarj) çantası, şasi ölçülünce aynı tip yedek teker seti, LD-1501MG yedek servo (Hiwonder'a sorulacak). Okulda kontrol edilecek: havya + lehim, multimetre, 330 Ω direnç, cırt cırt bant, kablo bağı, 3B yazıcı.

## 2. Jetson'un gücü

Jetson için ayrı güç kaynağı gerekmez. Bataryadan doğrudan beslenir:

batarya → 15 A sigorta → ana şalter (KCD1) → XT60 Y → **5 A sigorta** → 5,5 × 2,5 mm DC jak (iç uç +) → Jetson

- Jetson taşıyıcı kartının DC girişi 9–20 V kabul eder (en fazla 4,2 A). 3S batarya 10,5–12,6 V verir; doğrudan uygundur.
- Kutudan çıkan 19 V adaptör masa başında kullanılır.
- Testte voltaj düşüşünden Jetson kendi kendine yeniden başlarsa 12 V → 19 V step-up eklenir. Şimdiden alınmaz.
- DC jakı takmadan önce multimetreyle kutup ölçülür: iç uç +.

## 3. Güç hattı (tüm kollar)

- Ana hat: batarya (3S, 11,1 V) → 15 A sigorta → ana şalter KCD1 → XT60 Y (3 kola ayrılır).
- Motor kolu: motor kesme şalteri KCD1 → VNH5019 VIN/GND → sol motor M1A/M1B, sağ motor M2A/M2B.
- Jetson kolu: 5 A sigorta → DC jak (5,5 × 2,5, iç uç +) → Jetson (9–20 V).
- Servo kolu: UBEC (6,0 V) → LD-1501MG servo.
- Bütün GND'ler ortak. Motor kesme şalteri yalnızca motorları durdurur, Jetson açık kalır.
- Kırmızı kablo = +, siyah kablo = −.

## 4. Sinyal yolu ve Pico pin planı (öneri)

Kamera →USB→ Jetson →USB→ Pico →PWM→ VNH5019 + servo

| Pico pini | Bağlantı | Görev |
|---|---|---|
| GP2, GP3 | VNH5019 M1INA, M1INB | Sol motor yönü |
| GP4 | M1PWM | Sol motor hızı |
| GP6, GP7 | M2INA, M2INB | Sağ motor yönü |
| GP8 | M2PWM | Sağ motor hızı |
| GP15 | Servo sinyal | Direksiyon, 50 Hz |
| GP16 | Başlat butonu → GND | İç pull-up açık |
| GP17 | 330 Ω → LED → GND | Hazır ışığı |
| 3V3(OUT) | VNH5019 VDD | Mantık beslemesi |
| GND | Ortak GND | Bütün toprak hatları |

Kod (kod/pico/main.py) bu pin numaralarına göre yazıldı. Pico'ya pin başlıkları lehimlenir. Pico, Jetson'dan USB ile komut alır ve PWM'e çevirir. Jetson'dan 200 ms komut gelmezse Pico motorları durdurmalı.

## 5. Montaj adımları (12 adım)

1. Şasiyi aç, say, ölç: parçaları listeyle karşılaştır; teker dış yüzleri arası genişliği ölç; uzunluk ve yüksekliği not al. Genişlik 20 cm'yi aşıyorsa montaja geçmeden çözüm bul.
2. Arka motorları değiştir: enkoderli orijinal motorları sök, JGB37-520 enkodersiz motorları aynı yuvaya tak, tekerleri D mile oturt, kabloları SOL/SAĞ diye etiketle. Kural: kameradan başka sensör yok.
3. Bataryayı yerleştir: alt kata, ortaya; cırt cırt bantla; XT60 ucu kolay sökülecek yöne. Montaj boyunca batarya takılı olmasın.
4. Motor sürücüyü bağla: VNH5019'u motorlara yakın sabitle; sol motor M1A/M1B, sağ motor M2A/M2B; VIN/GND motor kesme şalterinden. Motor ters dönerse iki ucunu değiştir ya da yazılımda düzelt.
5. Güç dağıtımını kur: batarya → 15 A sigorta → ana şalter; XT60 Y ile üç kola ayır; Jetson koluna 5 A sigorta; UBEC'i 6,0 V'a ayarla. GND'ler ortak.
6. Üst katı kapat: kabloları deliklerden geçir, üst plakayı ara direklere vidala, kabloları topla. Kablolar tekere ve servo koluna değmemeli.
7. Jetson'u hazırla: Wi-Fi/BT kartını M.2 Key E yuvasından sök; SSD'yi M.2 Key M (2280) yuvasına tak; JetPack'i SSD'ye kur.
8. Jetson'u yerleştir: üst kata, ortaya; fanın üstü açık; Jetson kolundaki DC jakı tak; masa başında 19 V adaptör. Takmadan önce DC jakın iç ucunun + olduğunu ölç.
9. Pico ve seviye dönüştürücü: pin başlıklarını lehimle; Pico'yu USB ile Jetson'a bağla; sinyal kablolarını pin planına göre tak; seviye dönüştürücü yalnızca gerekirse.
10. Kamera ve QR kod: kamerayı 3B baskı direğe öne bakacak şekilde tak; USB ile Jetson'a bağla; QR kodu sabit gövdede görünür yere yapıştır.
11. Şalterler, buton, LED: iki şalteri kontrol paneline tak; başlat butonu GP16 ↔ GND; LED GP17 → 330 Ω → LED → GND. Buton kolay ulaşılır yerde olmalı.
12. Kablolama ve son kontrol: kabloları topla, her bağlantıyı tek tek kontrol et, aracı 20 × 30 × 25 cm kutuya göre ölç. İkinci aracı aynı adımlarla kur.

## 6. İlk test sırası

1. Batarya takılı değilken multimetreyle + ile − arasında kısa devre var mı bak.
2. İki şalter kapalıyken bataryayı tak.
3. Ana şalteri aç; UBEC çıkışı 6,0 V mu ölç.
4. Jetson açılıyor mu, fan dönüyor mu bak.
5. Tekerler havadayken motor kesme şalterini aç, motorları dene.
6. Servo orta konumda tekerler düz duruyor mu bak.
7. Buton ve LED'i dene. Batarya 10,5 V'a (hücre başına 3,5 V) inince şarja al.
Hepsi tamamsa yerel pistte ilk sürüş.

## 7. Ölçü durumu (şasi fotoğrafından tahmin)

| Ölçü | Araç (tahmini) | Sınır | Durum |
|---|---|---|---|
| Genişlik | ≈24–25 cm | 20 cm | Aşıyor olabilir, ölçülmeli |
| Uzunluk | ≈30 cm | 30 cm | Sınırda |
| Yükseklik | ≈23 cm | 25 cm | Uygun |
| Teker çapı | ≈9,6 cm | 10 cm | Uygun |

Kural: araç 20 × 30 cm kutuya rahatça sığmalı, yükseklik ≤ 25 cm, teker çapı ≤ 10 cm. Genişlik aşarsa: 1) enkodersiz kısa motor, 2) dar teker veya kısa kaplin, 3) 3B baskı yeni motor braketi.

## 8. Sıradaki işler

1. Şasi gelince genişliği ölç.
2. 5 A bıçak sigorta ×4 al.
3. Kamera direği ve kontrol panelini 3B yazıcıda bas.
4. MG995, 107 RPM motor ve TB6612'yi iade et.
5. Hiwonder'a LD-1501MG yedeğini sor; ölçünce yedek teker al.
6. JetPack'i kur, kamerayı test et.
7. Yerel test pisti kur, sürüş denemesi yap.

## 9. Yazılım kurulum notları

- Jetson Orin Nano geliştirme kitinde HDMI yok; ekran için DisplayPort kullanılır.
- İlk kurulum için 128 GB microSD var. Sistemi SSD'ye kurmak için NVIDIA SDK Manager (Ubuntu yüklü bir bilgisayar) kullanılır. "Super" performans modu için JetPack 6.2 veya daha yenisi gerekir.
- Yarışmada program açılışta otomatik başlamalı (systemd servisi); butona basınca araç hazır olur, LED yanar.
- Wi-Fi/BT kartı sökülü olmalı; hakeme gösterilebilmeli.
- Kodlar hazır: kurulum adımları, kod dosyaları ve görevlerin ayrıntısı "Yazılım, kodlar ve görevler" belgesinde ve sitedeki Yazılım kurulumu / Kodlar / Görevler sayfalarında.

## 10. Parça parça: nedir, ne işe yarar, nasıl takılır

Sitede her parçanın animasyonu ve görseli var (Parçalar bölümü).

### 1. Hiwonder Ackermann şasi (Adım 1 ve 6, 2 adet · alındı)

- Nedir: Aracın iskeleti: iki katlı alüminyum gövde, 4 teker ve Ackermann direksiyon. LD-1501MG servo takılı gelir.
- Ne işe yarar: Bütün parçaları taşır. Ön tekerler servo ile döner (gerçek araba gibi), arka tekerleri iki motor iter.
- Nasıl takılır: 1) Parçaları kutudan çıkar, listeyle say. 2) Teker dış yüzleri arası genişliği, uzunluğu ve yüksekliği ölç. 3) Üst plakayı ara direklerden sök; alt kat açılır. 4) Vidaları ayrı bir kutuda sakla.
- Bağlantı: Mekanik parça; elektrik bağlantısı yok.
- Dikkat: Genişlik tahminen 24–25 cm. 20 cm'yi aşıyorsa montaja geçmeden çözüm bul.

### 2. Jetson Orin Nano Super 8 GB (Adım 7–8, 2 adet)

- Nedir: NVIDIA Jetson Orin Nano Super geliştirme kiti: aracın ana bilgisayarı. 67 TOPS yapay zekâ gücü, 8 GB bellek.
- Ne işe yarar: Kamera görüntüsünden şeridi, tabelayı ve engeli çıkarır. Direksiyon ve hız kararını verir, komutu Pico'ya yollar.
- Nasıl takılır: 1) Wi-Fi/BT kartını M.2 Key E yuvasından sök (kart modülün altındaysa önce modülü çıkar). 2) SSD'yi M.2 Key M (2280) yuvasına tak. 3) Üst kata, ortaya M3 aralayıcılarla vidala; fanın üstü açık kalsın. 4) Jetson kolundaki DC jakı tak.
- Bağlantı: Güç: 5 A sigorta → DC jak 5,5 × 2,5 (iç uç +) → giriş 9–20 V. Kamera ve Pico USB ile bağlanır.
- Dikkat: DC jakı takmadan önce multimetreyle ölç: iç uç + olmalı. Ekran için DisplayPort kullan (HDMI yok).

### 3. WD Blue SN580 500 GB SSD (Adım 7, 2 adet)

- Nedir: NVMe M.2 2280 hızlı depolama.
- Ne işe yarar: İşletim sistemi (JetPack), yazılım ve yapay zekâ modelleri burada durur. microSD'den çok daha hızlı ve dayanıklı.
- Nasıl takılır: 1) Jetson'un altındaki M.2 Key M (2280) yuvasını bul. 2) SSD'yi açılı tak, düz bastır, vidasını sık. 3) JetPack'i SDK Manager ile SSD'ye kur.
- Bağlantı: Jetson'un M.2 Key M yuvası. Ayrı kablo yok.
- Dikkat: Wi-Fi kartının yuvasıyla (Key E) karıştırma.

### 4. Arducam B0200 kamera (Adım 10, 2 adet (+1 yedek önerilir))

- Nedir: Sony IMX291 sensörlü USB kamera: 1080p, ≈100° geniş açı.
- Ne işe yarar: Aracın tek sensörü. Yolu görür; Jetson şerit, tabela ve engeli bu görüntüden çıkarır.
- Nasıl takılır: 1) 3B baskı kamera direğini üst katın önüne vidala. 2) Kamerayı direğe, öne ve hafif yere bakacak şekilde vidala. 3) USB kablosunu Jetson'a tak, kabloyu direğe kablo bağıyla tuttur. 4) QR kodu gövdede görünür yere yapıştır.
- Bağlantı: USB (UVC) → Jetson. Sürücü gerekmez.
- Dikkat: Kural: kameradan başka sensör yok. Kamera açısını test sırasında ayarla.

### 5. JGB37-520 motor, enkodersiz (Adım 2, 6 adet · 4 takılı + 2 yedek)

- Nedir: 12 V redüktörlü (dişli kutulu) DC motor: ≈320 RPM, 6 mm D mil, enkodersiz.
- Ne işe yarar: Arka tekerleri döndürür; aracı ileri ve geri sürer.
- Nasıl takılır: 1) Arka tekerleri ve enkoderli orijinal motorları sök. 2) Yeni motoru aynı brakete, aynı vidalarla tak. 3) Tekeri D mile oturt, vidasını sık. 4) Kabloları SOL / SAĞ diye etiketle.
- Bağlantı: Sol motor → VNH5019 M1A / M1B. Sağ motor → M2A / M2B.
- Dikkat: Enkoder de sensördür; kural gereği enkodersiz motor. Motor ters dönerse iki ucunu yer değiştir ya da yazılımda düzelt.

### 6. LD-1501MG servo (Adım 5 ve 9, Şasi ile gelir · yedeği Hiwonder'a sorulacak)

- Nedir: Metal dişli, yüksek torklu servo (≈17 kg·cm). Şasiyle takılı gelir.
- Ne işe yarar: Ön tekerleri sağa ve sola çevirir: aracın direksiyonu.
- Nasıl takılır: 1) Servo şasiyle takılı gelir; yerinden sökme. 2) Güç uçlarını (+, −) UBEC'in 6,0 V çıkışına bağla. 3) Sinyal ucunu Pico GP15'e bağla. 4) İlk testte servoyu orta konuma al; tekerler düz değilse servo kolunu bir diş kaydır.
- Bağlantı: Güç: UBEC 6,0 V. Sinyal: Pico GP15 (50 Hz). GND ortak.
- Dikkat: Servo en fazla 8,4 V kaldırır; bataryaya doğrudan bağlama.

### 7. Raspberry Pi Pico (Adım 9, 3 adet · 2 takılı + 1 yedek)

- Nedir: RP2040 mikrodenetleyici kartı: 133 MHz, 3,3 V mantık seviyesi.
- Ne işe yarar: Jetson'dan USB ile komut alır. Motor sürücüye ve servoya PWM sinyali üretir, butonu okur, LED'i yakar.
- Nasıl takılır: 1) Pin başlıklarını lehimle. 2) Üst kata aralayıcıyla ya da çift taraflı bantla sabitle. 3) Micro USB kablosuyla Jetson'a bağla. 4) Sinyal kablolarını pin planına göre tak.
- Bağlantı: GP2 · GP3 · GP4 → sol motor; GP6 · GP7 · GP8 → sağ motor; GP15 → servo; GP16 → buton; GP17 → LED; 3V3(OUT) → VNH5019 VDD; GND ortak.
- Dikkat: Jetson'dan 200 ms komut gelmezse Pico motorları durdurmalı (yazılımda).

### 8. Pololu Dual VNH5019 (Adım 4, 2 adet)

- Nedir: Çift kanallı motor sürücü: kanal başına 12 A sürekli, besleme 5,5–24 V.
- Ne işe yarar: Pico'nun zayıf sinyalini motorların çektiği yüksek akıma çevirir. Hızı ve yönü ayarlar.
- Nasıl takılır: 1) Alt kata, motorlara yakın sabitle. 2) Sol motoru M1A / M1B'ye, sağ motoru M2A / M2B'ye bağla. 3) VIN / GND'yi motor kesme şalterinden gelen kola bağla. 4) Sinyal pinlerini Pico'ya pin planına göre bağla.
- Bağlantı: Güç: motor kesme şalteri → VIN / GND. Sinyal: Pico (INA, INB, PWM). VDD ← Pico 3V3.
- Dikkat: Motor kesme şalteri yalnızca motorları durdurur; Jetson açık kalır.

### 9. ProFuse 3S Li-Po batarya (Adım 3, 2 adet (2 daha önerilir))

- Nedir: 3 hücreli Li-Po: 11,1 V (dolu 12,6 V), 2200 mAh, 40C, XT60 fiş.
- Ne işe yarar: Aracın bütün enerjisi: motorlar, Jetson ve servo (UBEC üzerinden).
- Nasıl takılır: 1) Alt kata, ortaya koy. 2) Cırt cırt bantla sabitle. 3) XT60 ucu kolay sökülecek yöne baksın. 4) Montaj bitene kadar fişi takma.
- Bağlantı: XT60 → 15 A sigorta → ana şalter → XT60 Y.
- Dikkat: Hücre başına 3,5 V'a (toplam 10,5 V) inince şarja al. Balanslı şarj cihazıyla, güvenlik çantasında şarj et.

### 10. Hobbywing UBEC 5A (Adım 5, 2 adet)

- Nedir: Voltaj düşürücü: çıkış 5,0 / 6,0 / 7,4 V seçilir, 5 A sürekli akım.
- Ne işe yarar: Batarya 12,6 V'a çıkar, servo en fazla 8,4 V kaldırır. UBEC servoya 6,0 V verir.
- Nasıl takılır: 1) Alt kata, servoya yakın sabitle. 2) Çıkışı kılavuzdaki jumper ayarıyla 6,0 V'a ayarla. 3) Girişini XT60 Y'nin servo koluna bağla. 4) Çıkışını servoya bağla.
- Bağlantı: Giriş: XT60 Y servo kolu. Çıkış: servo + ve −.
- Dikkat: Servoyu takmadan önce çıkışı multimetreyle ölç: 6,0 V olmalı.

### 11. Şalter ve sigorta (Adım 5 ve 11, Araç başına 2 şalter + sigortalar)

- Nedir: İki KCD1 şalter ve bıçak sigorta yuvası: 15 A ana sigorta, 5 A Jetson sigortası.
- Ne işe yarar: Sigorta kısa devrede hattı keser, yangını önler. Ana şalter aracı açıp kapatır; motor kesme şalteri yalnızca motorları durdurur.
- Nasıl takılır: 1) 15 A sigortayı bataryadan hemen sonra ana hatta bağla. 2) Ana şalteri sigortadan sonra bağla. 3) Motor kesme şalterini motor kolunda, VNH5019'dan önce bağla. 4) Jetson koluna 5 A sigorta koy. 5) İki şalteri kolay ulaşılan kontrol paneline tak.
- Bağlantı: Batarya → 15 A sigorta → ana şalter → XT60 Y → motor kesme → VNH5019; ayrıca 5 A sigorta → Jetson.
- Dikkat: 5 A sigorta ×4 henüz alınmadı (tek eksik).

### 12. Başlat butonu ve LED (Adım 11, 4 buton)

- Nedir: WD16H-P0 16 mm metal anlık buton, yeşil LED ve 330 Ω direnç.
- Ne işe yarar: Butona basınca araç yarışa başlar (şartnamede 50 puan). Yeşil LED "yazılım hazır" demektir.
- Nasıl takılır: 1) Butonu ve LED'i kontrol paneline tak. 2) Buton: GP16 ↔ GND (Pico iç pull-up açık). 3) LED: GP17 → 330 Ω → LED uzun bacak (+); kısa bacak → GND.
- Bağlantı: Buton GP16'ya, LED GP17'ye. İkisi de Pico'ya bağlanır.
- Dikkat: Buton kolay ulaşılan yerde olmalı.

### 13. Seviye dönüştürücü (Adım 9, 5 adet · 2 takılı + 3 yedek)

- Nedir: 4 kanallı, çift yönlü dönüştürücü: 3,3 V ↔ 5 V.
- Ne işe yarar: Pico 3,3 V ile çalışır. 5 V isteyen bir sinyal olursa güvenle çevirir, Pico pinlerini korur.
- Nasıl takılır: 1) Pin başlıklarını lehimle. 2) LV → 3,3 V, HV → 5 V, GND → ortak GND. 3) Pico pinini LV tarafına, 5 V cihazı HV tarafına bağla.
- Bağlantı: Yalnızca 5 V sinyal isteyen bir cihaz varsa, Pico ile o cihaz arasına.
- Dikkat: VNH5019 3,3 V sinyalle doğrudan çalışır; dönüştürücü yalnızca gerekirse.

### 14. Kablolar (Adım 5 ve 12, 6 Y kablo · 16 AWG kırmızı ×4, siyah ×2)

- Nedir: XT60 1→2 Y kablolar, 16 AWG silikon kablo (kırmızı / siyah), XT60 konnektörler, 5,5 × 2,5 mm DC jak.
- Ne işe yarar: Bataryanın gücünü motor, Jetson ve servo kollarına dağıtır.
- Nasıl takılır: 1) Ana hattı kur: batarya → sigorta → ana şalter. 2) XT60 Y kablolarla üç kola ayır: motor, Jetson, servo. 3) Lehimleri makaronla yalıt. 4) Kabloları kablo bağıyla topla.
- Bağlantı: Kırmızı = +, siyah = −. Bütün GND'ler ortak.
- Dikkat: Kablolar tekere ve servo koluna değmemeli.
