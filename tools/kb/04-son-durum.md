# Son Durum: Alınanlar, Kablolama, Montaj (25.12.2026)

Takım: Rize Borsa İstanbul MTAL, Bilişim Teknolojileri. Hedef: MEB Robot Yarışması Otonom Araç kategorisinde birincilik, birebir aynı 2 araç, toplam bütçe 220.000 TL.

## 1. Bir araçta neler var

| Parça | Görev | 2 araç için adet |
|---|---|---|
| Hiwonder Ackermann şasi | Gövde ve direksiyon; LD-1501MG servo ile gelir | 2 (alındı) |
| NVIDIA Jetson Orin Nano Super Developer Kit 8 GB | Kamera görüntüsünü işler, karar verir (67 TOPS) | 2 |
| 500 GB NVMe SSD, M.2 2280 (gelen: Kingston NV3) | İşletim sistemi ve modeller; Jetson'un altına takılır | 2 |
| Arducam B0200 (Sony IMX291, 1080p, ≈100°, USB UVC) | Aracın tek sensörü | 2 (+1 yedek önerilir) |
| JGB37-520 12 V ≈320 RPM enkodersiz motor (6 mm D mil) | Arka tekerler | 6 (4 takılı + 2 yedek) |
| LD-1501MG servo (17 kg·cm, metal dişli, 6–8,4 V) | Ön tekerleri çevirir | şasiyle gelir |
| Pololu Dual VNH5019 (5,5–24 V, kanal başına 12 A sürekli, 3,3 V sinyal uyumlu) | 1. aracın iki arka motorunu sürer | 1 |
| BTS7960B 43 A tek kanal motor sürücü (5 V sinyal) | 2. araçta her motora 1 kart | 3 (2 + 1 yedek) |
| Raspberry Pi Pico (pin başlıksız, kablosuz modül yok) | Motor ve servo PWM sinyali, buton, LED | 3 (2 + 1 yedek); pin header lehimlenecek |
| ProFuse 11,1 V 3S 2200 mAh 40C Li-Po, XT60 | Yarış bataryası | 3 |
| Tinylab 11,1 V 3S 4200 mAh 40C Li-Po | Deneme: 2200 ile karşılaştırma | 2 |
| Hobbywing UBEC 5A V2-Air (5,0 / 6,0 / 7,4 V seçilir) | Servoyu 6,0 V ile besler | 2 |
| KCD1 şalter | Ana şalter + motor kesme şalteri | 6 (araç başına 2 + 2 yedek) |
| Bıçak sigorta yuvası, 15 A sigorta | Ana hat koruması | 6 + 6 |
| 4 A bıçak sigorta | Jetson hattı koruması | 5 |
| Lehim seti, Tassol 63/37 1 mm lehim teli, RMA-223 flux, LiPo çantası | Atölye ve güvenlik | 1'er |
| FlySky FS-i6X + iA6B | Yalnız geliştirme; yarışta araçta olmaz | 1 |
| XT60 1→2 Y kablo | Gücü motor, Jetson ve servo kollarına böler | 6 |
| 16 AWG silikon kablo (kırmızı ×4, siyah ×2), 52'li XT60 konnektör seti ×2 | Güç kabloları | |
| 5,5 × 2,5 mm DC jak | Jetson güç girişi | 4 |
| 4 kanal seviye dönüştürücü (3,3 ↔ 5 V) | 2. araçta Pico → BTS7960 sinyalleri | 5 (2 takılı + 3 yedek) |
| WD16H-P0 16 mm anlık buton + yeşil LED + 330 Ω | Başlat butonu (50 puan) ve "hazır" ışığı | 4 buton |
| M3 aralayıcı seti, M3 vida seti | Montaj | 1 + 1 |

Takımda zaten var: Li-Po balanslı şarj cihazı, 128 GB microSD, DisplayPort kablosu/adaptör (Jetson'da HDMI yok, DisplayPort var), micro USB kablo ×3, 1×40 pin header ×3, jumper kablolar, LED'ler.

İptal / iade: MG995 servo ×4, 12 V 107 RPM motor ×6, TB6612FNG ×4, 65 × 27 tekerlek ×2, polarize film.

Tahmini tutar ("faturadan" yazanlar toplama dahil değil, kargo hariç):

| Kalem | TL |
|---|---|
| Jetson Orin Nano Super ×2 (31.137,60 TL/adet) | 62.275 |
| Arducam ×2 | ≈8.180 |
| Pololu Dual VNH5019 ×1 | ≈6.628 |
| BTS7960B ×3 | faturadan |
| WD SN580 SSD ×2 | ≈5.000 |
| ProFuse 2200 mAh ×3 (2.448 TL/adet) | 7.344 |
| Tinylab 4200 mAh ×2 (2.910 TL/adet) | 5.820 |
| JGB37-520 motor ×6 | ≈2.495 |
| Pico ×3 ve küçük parçalar (kablo, konnektör, şalter, sigorta, vida…) | ≈4.750 |
| Hobbywing UBEC ×2 | ≈1.600 |
| Lehim seti, tel, flux, LiPo çantası, 4 A sigorta, FlySky | faturadan |
| Bilinen kalemlerin toplamı | ≈104.100 |
| Şasi (36.000 TL) dahil | ≈140.100 |

Zorunlu eksik yok. Önerilen: Arducam ×1 yedek. Kontrol: JGB37'lerin 12 V 320 RPM olduğu; M3 aralayıcıların Jetson deliklerine uyduğu (uymazsa M2.5).

## 2. Jetson'un gücü

Jetson için ayrı güç kaynağı gerekmez. Bataryadan doğrudan beslenir:

batarya → 15 A sigorta → ana şalter (KCD1) → XT60 Y → **4 A sigorta** → 5,5 × 2,5 mm DC jak (iç uç +) → Jetson

- Jetson taşıyıcı kartının DC girişi 9–20 V kabul eder (en fazla 4,2 A). 3S batarya 10,5–12,6 V verir; doğrudan uygundur.
- Kutudan çıkan 19 V adaptör masa başında kullanılır.
- Testte voltaj düşüşünden Jetson kendi kendine yeniden başlarsa 12 V → 19 V step-up eklenir. Şimdiden alınmaz.
- DC jakı takmadan önce multimetreyle kutup ölçülür: iç uç +.

## 3. Güç hattı (tüm kollar)

- Ana hat: batarya (3S, 11,1 V) → 15 A sigorta → ana şalter KCD1 → XT60 Y (3 kola ayrılır).
- Motor kolu: motor kesme şalteri KCD1 → motor sürücü (Pololu VIN/GND · BTS7960 B+/B−) → sol motor M1A/M1B, sağ motor M2A/M2B.
- Jetson kolu: 4 A sigorta → DC jak (5,5 × 2,5, iç uç +) → Jetson (9–20 V).
- Servo kolu: UBEC (6,0 V) → LD-1501MG servo.
- Bütün GND'ler ortak. Motor kesme şalteri yalnızca motorları durdurur, Jetson açık kalır.
- Kırmızı kablo = +, siyah kablo = −.

## 4. Sinyal yolu ve Pico pin planı

Kamera →USB→ Jetson →USB→ Pico →PWM→ motor sürücü + servo. Pinler iki araçta aynı.

| Pico pini | 1. araç · Pololu VNH5019 | 2. araç · BTS7960 ×2 | Görev |
|---|---|---|---|
| GP2 | M1INA | Sol kart RPWM | Sol motor |
| GP3 | M1INB | Sol kart LPWM | Sol motor |
| GP4 | M1PWM | Sol kart R_EN + L_EN (birleşik) | Sol motor |
| GP6 | M2INA | Sağ kart RPWM | Sağ motor |
| GP7 | M2INB | Sağ kart LPWM | Sağ motor |
| GP8 | M2PWM | Sağ kart R_EN + L_EN (birleşik) | Sağ motor |
| GP15 | Servo sinyal (turuncu/sarı) | Servo sinyal (turuncu/sarı) | Direksiyon · 50 Hz |
| GP16 | Başlat butonu → GND | Başlat butonu → GND | İç pull-up açık |
| GP17 | 330 Ω → LED → GND | 330 Ω → LED → GND | Hazır ışığı |
| 3V3(OUT) · pin 36 | Pololu VDD | Seviye dönüştürücü LV | 3,3 V mantık |
| VBUS · pin 40 | — | Seviye dönüştürücü HV + iki kartın VCC'si | 5 V (USB'den) |
| GND | Pololu GND | Dönüştürücü GND + kartların GND'si | Ortak GND |
| main.py | SURUCU = "VNH5019" | SURUCU = "BTS7960" | Thonny'de ayarla |

2. araçta 6 motor sinyali 2 seviye dönüştürücüden geçer (LV ← 3V3, HV ← VBUS). Kartların R_EN ve L_EN'i birleştirilir; R_IS / L_IS boş. Jetson'dan 200 ms komut gelmezse Pico motorları durdurur.

## 5. Montaj adımları (12 adım)

1. Şasiyi aç, say, ölç: Parçaları listeyle karşılaştır. Teker dış yüzleri arası genişliği ölç. Uzunluğu ve yüksekliği not al. Vidaları ayrı kutuya koy. Genişlik 20 cm'yi aşıyorsa montaja geçmeden çözüm bul.
2. Arka motorları değiştir: Enkoderli orijinal motorları sök. JGB37-520 enkodersiz motorları aynı yuvaya tak. Tekerleri D mile oturt, vidayı sık. Kabloları SOL / SAĞ diye etiketle. Kural: kameradan başka sensör yok. Enkoderli motor kullanılamaz.
3. Bataryayı yerleştir: Bataryayı alt kata, ortaya koy. Cırt cırt bantla sabitle. XT60 ucu kolay sökülecek yöne baksın. Montaj boyunca batarya takılı olmasın.
4. Motor sürücüyü bağla: 1. araç (Pololu Dual VNH5019): kartı alt kata, motorlara yakın sabitle. Sol motor → M1A / M1B, sağ motor → M2A / M2B. VIN / GND ← motor kesme şalteri. 2. araç (BTS7960 ×2): her motora bir kart. Sol motor → sol kartın M+ / M−, sağ motor → sağ kartın M+ / M−. BTS7960 gücü: motor kesme şalterinden gelen hattı XT60 Y ile ikiye böl → iki kartın B+ / B− vidalı girişi. BTS7960 kartları büyük (≈5 × 5 cm, soğutuculu): ikisini yan yana, soğutucuları açıkta kalacak şekilde vidala. Kırmızı = +, siyah = −. B+ / B−'yi ters bağlamak kartı yakar; bataryayı takmadan önce multimetreyle kontrol et.
5. Güç dağıtımını kur: Batarya → 15 A sigorta → ana şalter (KCD1). XT60 Y ile üç kola ayır: motor, Jetson, servo. Motor kolu: motor kesme şalteri (KCD1) → motor sürücü. Jetson kolu: 4 A sigorta → 5,5 × 2,5 DC jak (iç uç +). Servo kolu: UBEC, çıkışı 6,0 V'a ayarlı. Bütün GND'ler ortak. Jetson koluna 4 A sigorta (5 A değil).
6. Üst katı kapat: Kabloları üst kattaki deliklerden geçir. Üst plakayı ara direklere vidala. Kabloları kablo bağıyla topla. Kablolar tekere ve servo koluna değmemeli.
7. Jetson'u hazırla: Wi-Fi / BT kartını M.2 E yuvasından sök. SSD'yi M.2 M (2280) yuvasına tak. JetPack'i SSD'ye kur. Kural: Wi-Fi ve Bluetooth kapalı olmalı. Kartı sökmek en güvenli yol.
8. Jetson'u yerleştir: Jetson'u üst kata, ortaya koy. Fanın üstü açık kalsın. Jetson kolundaki DC jakı tak. Masa başında kutudaki 19 V adaptörü kullan (batarya kolunu çıkar). Takmadan önce multimetreyle ölç: DC jakın iç ucu +.
9. Pico ve seviye dönüştürücü: Pico'ya iki sıra pin başlığını lehimle (uzun uç aşağı, breadboard'a takılı lehimlersen düz olur). Pico'yu micro USB ile Jetson'a bağla. Pico'nun gücü bu kablodan gelir. 1. araç (Pololu): sinyalleri doğrudan bağla. Seviye dönüştürücü yok. Pico 3V3(OUT) → Pololu VDD. 2. araç (BTS7960): 6 sinyal 2 seviye dönüştürücüden geçer. LV ← Pico 3V3(OUT), HV ← Pico VBUS (5 V), GND ortak. Pin planı Kablolama sayfasında. Thonny'de main.py içindeki SURUCU satırını araca göre ayarla. VBUS (pin 40) 5 V'tur; Pico'nun GP pinlerine asla 5 V verme.
10. Kamera ve QR kod: Kamerayı 3B baskı direğe, öne bakacak şekilde tak. USB kablosunu Jetson'a bağla. QR kodu gövdede görünür yere yapıştır. Kamera açısını test sırasında ayarla.
11. Şalterler, buton, LED: İki şalteri kontrol paneline tak. Başlat butonu: GP16 ↔ GND. LED: GP17 → 330 Ω → LED → GND. Başlat butonu 50 puan. Kolay ulaşılan yerde olmalı.
12. Kablolama ve son kontrol: Kabloları kablo bağıyla topla. Her bağlantıyı tek tek kontrol et. Aracı 20 × 30 × 25 cm kutuya göre ölç. İkinci aracı aynı adımlarla kur. İki araç birebir aynı olmalı.

## 6. İlk test sırası

1. Batarya takılı değilken multimetreyle (bip modu) + ile − arasında kısa devre var mı bak. Bip ötüyorsa dur.
2. İki şalter kapalıyken bataryayı tak. Batarya voltajını ölç: 11,1–12,6 V.
3. Ana şalteri aç. UBEC çıkışı 6,0 V mu ölç. DC jakın iç ucu + mı ölç.
4. Jetson açılıyor mu? Fan dönüyor mu?
5. Pico'yu Jetson'a tak. Thonny ya da test_donanim.py ile '?' gönder: DURUM satırında doğru sürücü adı (VNH5019 / BTS7960) görünmeli.
6. Tekerler havadayken motor kesme şalterini aç, test_donanim.py ile motorları dene. Ters dönen varsa SOL_MOTOR_TERS / SAG_MOTOR_TERS = True.
7. Servo orta konumda tekerler düz duruyor mu? Değilse SERVO_ORTA_US ayarla.
8. Buton ve LED'i dene. Batarya 10,5 V'a inince şarja al.
9. Hepsi tamamsa yerel pistte ilk sürüş.

## 7. Ölçü durumu

Hiwonder'ın verdiği plaka ölçüsü: 270 mm boy, 120,5 mm en, 2 mm alüminyum, 126 g. Tekerli toplam en ve yükseklik araç üzerinde ölçülecek.

Tahmini ölçüler (fotoğraftan):

| Ölçü | Araç (tahmini) | Sınır | Durum |
|---|---|---|---|
| Genişlik | ≈24–25 cm | 20 cm | Aşıyor olabilir, ölçülmeli |
| Uzunluk | ≈30 cm | 30 cm | Sınırda |
| Yükseklik | ≈23 cm | 25 cm | Uygun |
| Teker çapı | ≈9,6 cm | 10 cm | Uygun |

Kural: araç 20 × 30 cm kutuya rahatça sığmalı, yükseklik ≤ 25 cm, teker çapı ≤ 10 cm. Genişlik aşarsa: 1) enkodersiz kısa motor, 2) dar teker veya kısa kaplin, 3) 3B baskı yeni motor braketi.

## 8. Sıradaki işler

1. Şasi gelince genişliği ölç.
2. MG995, 107 RPM motor, TB6612 ve 65 × 27 tekerleği iptal / iade et.
3. Kamera direği ve kontrol panelini 3B yazıcıda bas.
4. JetPack'i kur, Pico'lara main.py yükle (1. araç VNH5019, 2. araç BTS7960).
5. Bataryaları karşılaştır: sığma, ağırlık, tur süresi, bir şarjla sürüş süresi.
6. Yerel test pisti kur, sürüş denemesi yap.

## 9. Yazılım kurulum notları

- Jetson Orin Nano geliştirme kitinde HDMI yok; ekran için DisplayPort kullanılır.
- Kurulum NVIDIA'nın güncel resmi yoluyla yapılır: JetPack 7.2.1 Jetson ISO dosyası Balena Etcher ile 16 GB+ USB belleğe yazılır, Jetson bellekten açılır (Esc → Boot Manager), donanım yazılımı güncellemesi sorulursa 30 sn içinde Y'ye basılır, hedef disk NVMe SSD seçilir. Ubuntu bilgisayar ve SDK Manager gerekmez. JetPack 7.2'den itibaren SD kart imajı yoktur.
- Önce donanım yazılımı sürümü kontrol edilir (açılışta Esc). 36'dan küçükse önce JetPack 5.1.3 microSD imajıyla (JP513-orin-nano-sd-card-image_b29.zip) güncellenir; 128 GB microSD bunun için durur.
- Kurtarma modu gerekirse: Düğme başlığında (Button Header) pin 9 ile 10 birleştirilip güç verilir.
- Pico'yu Jetson'dan güncellemek için: pipx install mpremote.
- Kumanda (FlySky FS-i6X + FS-iA6B) yalnız antrenman içindir: alıcının i-BUS çıkışı seviye dönüştürücüden Pico GP1'e (pin 2) gider, SwA anahtarı (CH5) kumanda modunu açar. Yarışta alıcı sökülür.
- Site ve kılavuz şifresi yalnız bir giriş kapısıdır; dosyalar ve depo herkese açıktır, gerçek güvenlik değildir. Şifre kılavuzu bilen ekip üyelerinde.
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
- Bağlantı: Güç: 4 A sigorta → DC jak 5,5 × 2,5 (iç uç +) → giriş 9–20 V. Kamera ve Pico USB ile bağlanır.
- Dikkat: DC jakı takmadan önce multimetreyle ölç: iç uç + olmalı. Ekran için DisplayPort kullan (HDMI yok).

### 3. 500 GB NVMe SSD (gelen: Kingston NV3) (Adım 7, 2 adet)

- Nedir: NVMe M.2 2280 hızlı depolama.
- Ne işe yarar: İşletim sistemi (JetPack), yazılım ve yapay zekâ modelleri burada durur. microSD'den çok daha hızlı ve dayanıklı.
- Nasıl takılır: 1) Jetson'un altındaki M.2 Key M (2280) yuvasını bul. 2) SSD'yi açılı tak, düz bastır, vidasını sık. 3) JetPack'i Jetson ISO USB belleğiyle SSD'ye kur.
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
- Nasıl takılır: 1) Pin başlıklarını lehimle. 2) Üst kata aralayıcıyla ya da çift taraflı bantla sabitle. 3) Micro USB kablosuyla Jetson'a bağla. 4) Sinyal kablolarını pin planına göre tak; main.py içindeki SURUCU satırını araca göre ayarla.
- Bağlantı: GP2 · GP3 · GP4 → sol motor; GP6 · GP7 · GP8 → sağ motor; GP15 → servo; GP16 → buton; GP17 → LED; 3V3(OUT) → Pololu VDD ya da seviye dönüştürücü LV; VBUS → seviye dönüştürücü HV (yalnız BTS7960'lı araç); GND ortak.
- Dikkat: Jetson'dan 200 ms komut gelmezse Pico motorları durdurmalı (yazılımda).

### 8. Motor sürücü: Pololu VNH5019 / BTS7960 (Adım 4 ve 9, Pololu ×1 (1. araç) · BTS7960 ×3 (2. araç 2 + 1 yedek))

- Nedir: Pico'nun zayıf sinyalini motorların çektiği yüksek akıma çeviren kart. 1. araçta Pololu Dual VNH5019 (tek kartta 2 motor, kanal başına 12 A). 2. araçta iki BTS7960 (her kart 1 motor, 43 A).
- Ne işe yarar: Arka iki motorun hızını ve yönünü ayarlar. Kod iki kartı da sürer: main.py'de SURUCU = "VNH5019" ya da "BTS7960".
- Nasıl takılır: 1) Pololu (1. araç): alt kata, motorlara yakın sabitle. Sol motor → M1A / M1B, sağ motor → M2A / M2B. VIN / GND ← motor kesme şalteri. 2) Pololu sinyal: GP2 → M1INA, GP3 → M1INB, GP4 → M1PWM, GP6 → M2INA, GP7 → M2INB, GP8 → M2PWM, Pico 3V3 → VDD, GND → GND. Seviye dönüştürücü yok. 3) BTS7960 (2. araç): iki kartı yan yana vidala. Motor kesme şalterinden gelen hattı XT60 Y ile böl → iki kartın B+ / B−. Motor → M+ / M−. 4) BTS7960 sinyal (seviye dönüştürücüden): GP2 → sol RPWM, GP3 → sol LPWM, GP4 → sol R_EN + L_EN; GP6 / GP7 / GP8 → sağ kart aynısı. VCC ← Pico VBUS (5 V), GND ortak. R_IS, L_IS boş.
- Bağlantı: Güç: motor kesme şalteri → sürücü (Pololu VIN / GND · BTS7960 B+ / B−). Sinyal: Pico GP2–GP8. Pololu doğrudan 3,3 V; BTS7960 seviye dönüştürücüden 5 V.
- Dikkat: Motor kesme şalteri yalnızca motorları durdurur; Jetson açık kalır. Pico'ya yüklenen main.py'deki SURUCU, araçtaki karta uymazsa motorlar dönmez.

### 9. 3S Li-Po batarya (2200 / 4200 mAh) (Adım 3, 2200 mAh ×3 · Tinylab 4200 mAh ×2 (deneme))

- Nedir: 3 hücreli Li-Po: 11,1 V (dolu 12,6 V). ProFuse 2200 mAh 40C (≈190 g, XT60) yarış için. Tinylab 4200 mAh 40C (daha ağır) deneme için.
- Ne işe yarar: Aracın bütün enerjisi: motorlar, Jetson ve servo (UBEC üzerinden). İki tipi pistte karşılaştır: sığma, ağırlık, hız, süre.
- Nasıl takılır: 1) Alt kata, ortaya koy; cırt cırt bantla sabitle. 2) XT60 ucu kolay sökülecek yöne baksın. 3) Tinylab'ın fişi XT60 değilse XT60 erkek lehimle (52'li setten), kırmızı = +. 4) Montaj bitene kadar fişi takma.
- Bağlantı: XT60 → 15 A sigorta → ana şalter → XT60 Y.
- Dikkat: Hücre başına 3,5 V'a (toplam 10,5 V) inince şarja al. Balanslı şarj cihazıyla, LiPo çantasında şarj et ve sakla.

### 10. Hobbywing UBEC 5A (Adım 5, 2 adet)

- Nedir: Voltaj düşürücü: çıkış 5,0 / 6,0 / 7,4 V seçilir, 5 A sürekli akım.
- Ne işe yarar: Batarya 12,6 V'a çıkar, servo en fazla 8,4 V kaldırır. UBEC servoya 6,0 V verir.
- Nasıl takılır: 1) Alt kata, servoya yakın sabitle. 2) Çıkışı kılavuzdaki jumper ayarıyla 6,0 V'a ayarla. 3) Girişini XT60 Y'nin servo koluna bağla. 4) Çıkışını servoya bağla.
- Bağlantı: Giriş: XT60 Y servo kolu. Çıkış: servo + ve −.
- Dikkat: Servoyu takmadan önce çıkışı multimetreyle ölç: 6,0 V olmalı.

### 11. Şalter ve sigorta (Adım 5 ve 11, Araç başına 2 şalter + sigortalar)

- Nedir: İki KCD1 şalter ve bıçak sigorta yuvası: 15 A ana sigorta, 4 A Jetson sigortası.
- Ne işe yarar: Sigorta kısa devrede hattı keser, yangını önler. Ana şalter aracı açıp kapatır; motor kesme şalteri yalnızca motorları durdurur.
- Nasıl takılır: 1) 15 A sigortayı bataryadan hemen sonra ana hatta bağla. 2) Ana şalteri sigortadan sonra bağla. 3) Motor kesme şalterini motor kolunda, motor sürücüden önce bağla. 4) Jetson koluna 4 A sigorta koy. 5) İki şalteri kolay ulaşılan kontrol paneline tak.
- Bağlantı: Batarya → 15 A sigorta → ana şalter → XT60 Y → motor kesme → motor sürücü; ayrıca 4 A sigorta → Jetson.
- Dikkat: KCD1 şalter yüksek akımda ısınabilir; motor kolunda ısınırsa daha güçlü bir şalterle değiştir. Sigorta yanarsa önce kısa devreyi bul.

### 12. Başlat butonu ve LED (Adım 11, 4 buton)

- Nedir: WD16H-P0 16 mm metal anlık buton, yeşil LED ve 330 Ω direnç.
- Ne işe yarar: Butona basınca araç yarışa başlar (şartnamede 50 puan). Yeşil LED "yazılım hazır" demektir.
- Nasıl takılır: 1) Butonu ve LED'i kontrol paneline tak. 2) Buton: GP16 ↔ GND (Pico iç pull-up açık). 3) LED: GP17 → 330 Ω → LED uzun bacak (+); kısa bacak → GND.
- Bağlantı: Buton GP16'ya, LED GP17'ye. İkisi de Pico'ya bağlanır.
- Dikkat: Buton kolay ulaşılan yerde olmalı.

### 13. Seviye dönüştürücü (Adım 9, 5 adet · 2. araçta 2 takılı + 3 yedek)

- Nedir: 4 kanallı, çift yönlü dönüştürücü: 3,3 V ↔ 5 V.
- Ne işe yarar: Pico 3,3 V ile çalışır. BTS7960 kartı 5 V sinyal ister. Dönüştürücü 6 sinyali 5 V'a çevirir, Pico'yu korur.
- Nasıl takılır: 1) Pin başlıklarını lehimle. 2) LV ← Pico 3V3(OUT), HV ← Pico VBUS (5 V), iki taraftaki GND ← ortak GND. 3) 1. dönüştürücü: LV1–LV3 ← GP2, GP3, GP4; HV1–HV3 → sol kart RPWM, LPWM, EN. 4) 2. dönüştürücü: LV1–LV3 ← GP6, GP7, GP8; HV1–HV3 → sağ kart RPWM, LPWM, EN.
- Bağlantı: Yalnız BTS7960'lı araçta: Pico (LV tarafı) ↔ BTS7960 (HV tarafı).
- Dikkat: Pololu'lu araçta gerekmez; Pololu 3,3 V sinyalle doğrudan çalışır.

### 14. Kablolar (Adım 5 ve 12, 6 Y kablo · 16 AWG kırmızı ×4, siyah ×2)

- Nedir: XT60 1→2 Y kablolar, 16 AWG silikon kablo (kırmızı / siyah), XT60 konnektörler, 5,5 × 2,5 mm DC jak.
- Ne işe yarar: Bataryanın gücünü motor, Jetson ve servo kollarına dağıtır.
- Nasıl takılır: 1) Ana hattı kur: batarya → sigorta → ana şalter. 2) XT60 Y kablolarla üç kola ayır: motor, Jetson, servo. 3) Lehimleri makaronla yalıt. 4) Kabloları kablo bağıyla topla.
- Bağlantı: Kırmızı = +, siyah = −. Bütün GND'ler ortak.
- Dikkat: Kablolar tekere ve servo koluna değmemeli.
