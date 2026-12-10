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

Bu bir öneridir; kod yazılırken pin numaraları buna göre ayarlanır. Pico'ya pin başlıkları lehimlenir. Pico, Jetson'dan USB ile komut alır ve PWM'e çevirir. Jetson'dan 200 ms komut gelmezse Pico motorları durdurmalı.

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
