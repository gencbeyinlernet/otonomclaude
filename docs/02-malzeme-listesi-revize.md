# Malzeme Listesi – Son Hâl (2 Araç, ≤ 220.000 ₺)

Kaynaklar: *Otonom Araç Bütçe ve Proforma Taslağı*, takım arkadaşının değerlendirmesi, 2026 Otonom Araç Kategori Kılavuzu, satıcı/üretici sayfaları (arama sonuçları).

- Taslakta olan ürünlerde taslaktaki birim fiyat kullanıldı.
- **"Bütçe payı"** yazan satırlar yeni ürünlerdir. Fiyat tahminidir, satıcıdan teyit edilecek.
- İki araç aynı donanımla kurulur; birbirinin yedek parçası olur.

---

## 1. Şasi: Hiwonder Ackermann Steering Chassis × 2 (ALINDI)

Ürün: https://www.hiwonder.com/products/ackermann-steering-chassis (variant 40410112000087)

**Bilinenler (arama sonuçları):**

| Özellik | Değer | Durum |
|---|---|---|
| Taban plakası | 270 × 120,5 mm, alüminyum | Tekerlekli dış ölçü değil |
| Tekerlekli dış ölçü | Bir satıcı 320 × 250 × 130 mm diyor | **Teyitsiz – gelince ölçülecek** |
| Arka motorlar | 2 × 12 V JGB37-520, **enkoderli**, 1:90 (≈ 107 RPM) | Yarış aracında kullanılmayacak |
| Direksiyon servosu | LD-1501MG dijital, 17 kg·cm | Kullanılacak ✅ |
| En küçük dönüş yarıçapı | 0,173 m (40° direksiyon) | Parkura yeter ✅ |
| Pakette | 4 kanallı **enkoder** motor sürücü kartı | Yarış aracında kullanılmayacak |

**Riskler ve çözümler:**

| Risk | Sonuç | Çözüm |
|---|---|---|
| Genişlik > 20 cm | Yarışmaya alınmaz | Aşağıdaki ölçüm + daraltma planı |
| Enkoderli motor | Teknik kontrolde sensör sayılır | Enkodersiz 1:30 motorla değiştir |
| 107 RPM | 0,36–0,56 m/s, ≈ 50 puan süre kaybı | 1:30 (≈ 333 RPM) → 1,1–1,5 m/s (teker çapına göre) |
| Paketteki kontrol kartları | Enkoder arayüzü / olası IMU | Araca takma; kendi Pico + sürücümüz |

**Geldiğinde ilk iş – ölçüm (karar noktası):**

1. Şasiyi kur, tekerlekler düz.
2. İç ölçüsü tam **200 × 300 mm** bir karton kutu yap. Araç zorlanmadan girmeli.
3. Ölç: en geniş nokta (ön ve arka tekerlek dış yüzleri), toplam uzunluk, teker çapı (≤ 100 mm).
4. Kamera direği dahil yükseklik hedefi ≤ 230 mm (sınır 250 mm).

**Genişlik 20 cm'yi aşarsa (sırayla dene):**

1. Enkoderli motorları **enkodersiz** JGB37-520 ile değiştir (enkoder kapağı olmayan motor daha kısa → aks daralır). Bu zaten planda.
2. Daha dar teker veya daha kısa göbek/kaplin kullan.
3. Son çare: 3B baskı yeni arka motor braketi (motorları ön-arka kaydırarak yan yana değil, iç içe yerleştirme).
4. Ön aks genişliğini de kontrol et; direksiyon kolları dahil.

## 2. Siparişten çıkarılanlar

| Ürün | Neden |
|---|---|
| 2D LiDAR × 2, RTK GNSS, RealSense D435i, enkoder seti, IMU, ultrasonik × 4, kablosuz kumanda | Şartname: kamera dışı sensör ve uzaktan kontrol yasak (129.856,24 ₺) |
| Jetson Orin Nano × 2 | 220.000 ₺ bütçeye sığmıyor; Pi 5 yeterli |
| ESP32 | Dahili Wi-Fi/BT; yerine kablosuz modülü olmayan Pico |
| TB6612FNG | 1,2 A sürekli / 3,2 A tepe akım; JGB37 motor kalkışta ve tümsekte daha fazla çeker → ısıl korumaya girip yarışta motoru durdurabilir |
| MG995 servo | Analog, titrek; şasinin LD-1501MG servosu daha iyi. Kural 5.1: arızada **aynı tip** parça takılır → yedek de LD-1501MG olmalı |
| 12 V 37 mm 107 RPM motor (Robotistan) | Şasideki motorla aynı hız (0,36–0,56 m/s); ≈ 1 m/s gerekiyor |
| 1 TB NVMe | Gereksiz |

## 3. Son liste

| # | Malzeme | Adet | Birim ₺ | Tutar ₺ | Not |
|---|---|---|---|---|---|
| 1 | Hiwonder Ackermann şasi | 2 | 18.000,00 | 36.000,00 | **ALINDI** (taslak fiyatı) |
| 2 | Raspberry Pi 5 8 GB + Active Cooler + 128 GB microSD | 2 | 10.000,00 | 20.000,00 | Bütçe payı |
| 3 | Yedek microSD (yarış imajının kopyası) | 2 | 500,00 | 1.000,00 | Bütçe payı |
| 4 | Arducam 1080P düşük ışık geniş açı USB kamera (B0200, IMX291, 100°) – Samm | 3 | 4.090,58 | 12.271,74 | Araç başı 1 + 1 yedek; mikrofonu kullanılmayacak (gerekirse sökülür) |
| 5 | JGB37-520 12 V **1:30 (≈ 333 RPM), enkodersiz** | 6 | 415,75 | 2.494,50 | Araç başı 2 + 2 yedek; aynı gövde, şasiye uyması beklenir (gelince dene) |
| 6 | Yedek LD-1501MG servo | 1 | 1.500,00 | 1.500,00 | Bütçe payı |
| 7 | Raspberry Pi Pico (**W olmayan**) | 3 | 1.500,00 | 4.500,00 | Araç başı 1 + 1 yedek; üst sınır |
| 8 | Cytron MDD10A çift kanallı motor sürücü (veya eşdeğeri: 12 V, kanal başı ≥ 5 A sürekli, 3,3 V lojik uyumlu) | 3 | 4.500,00 | 13.500,00 | Araç başı 1 + 1 yedek; üst sınır |
| 9 | 3S Li-Po 2200–3000 mAh (XT60, ≥ 25C) + dengeli (balans) Li-Po şarj cihazı | 2 set | 12.000,00 | 24.000,00 | Toplam en az 4 batarya, 2 şarj cihazı |
| 10 | DC-DC: Pi 5 için 5,1 V 5 A step-down + servo için **6 V** ≥ 5 A UBEC | 2 | 5.500,00 | 11.000,00 | Servo asla doğrudan 3S'e bağlanmaz |
| 11 | Acil durdurma, sigorta, güvenlik seti | 2 | 3.500,00 | 7.000,00 | Her araçta bağımsız |
| 12 | Montaj seti: XT60, 14–16 AWG silikon kablo, sigorta yuvası, 3,3→5 V seviye dönüştürücü (servo sinyali), Pico USB kablosu, aralayıcı/vida | 1 | 7.000,00 | 7.000,00 | İki araca yeter |
| 13 | Başlatma butonu + hazır LED'i (acil durdurmadan ayrı) | 2 | 500,00 | 1.000,00 | Bütçe payı; buton = 50 puan |
| 14 | Yedek / dar tekerlek + mekanik bağlantı seti | 1 | 4.500,00 | 4.500,00 | Genişlik aşarsa dar teker |
| 15 | Elektronik laboratuvar güç kaynağı | 1 | 10.000,00 | 10.000,00 | Ortak |
| 16 | Dijital multimetre | 1 | 4.000,00 | 4.000,00 | Ortak |
| 17 | Lehim istasyonu + ekipman | 1 | 9.000,00 | 9.000,00 | Ortak |
| 18 | 3D yazıcı + filament | 1 | 28.000,00 | 28.000,00 | Kamera direği, gerekirse motor braketi |
| 19 | Test parkuru, trafik işareti, çizgi seti | 1 | 15.000,00 | 15.000,00 | Ortak |
| 20 | Kablolu USB gamepad + Li-Po güvenlik çantası | 1 | 1.500,00 | 1.500,00 | Bütçe payı |
| | **TAHMİNİ GENEL TOPLAM** | | | **213.266,24** | 220.000'e **6.733,76** pay |

- Şasi hariç verilecek yeni sipariş: **177.266,24 ₺**.
- Okulda varsa 15–18. satırlar düşülür: **51.000 ₺** tasarruf.

## 4. Siparişten önce

1. Kamera: Samm sayfasında **görüş açısı (100°)**, stok durumu ve fiyatı kontrol et. Mikrofon da teknik olarak bir sensör; kullanma, hakem sorarsa sökülebilir olsun.
2. Yedekler kullanılan parçayla **aynı model** olmalı (Kılavuz 5.1).
3. Motor sürücüsünün akımı, JGB37-520'nin kilitlenme akımından yüksek olmalı.
4. Batarya setindeki batarya ve şarj cihazı adetlerini yazılı al.
5. Resmî kanala yazılı sor: "Raspberry Pi'nin dahili Wi-Fi/Bluetooth'u yazılımla tamamen kapatılmışsa uygun mudur?"
6. **Önce şasi gelsin ve ölçülsün.** Genişlik sorunu varsa tekerlek/braket kalemleri ona göre seçilir.

## 5. Bağlantı şeması (uyum kontrolü)

```
3S Li-Po (11,1–12,6 V) ─ XT60 ─ Sigorta ─ Ana anahtar/acil durdurma
   ├─> Motor sürücü (MDD10A, 5–30 V) ─> 2 × JGB37-520 12 V
   ├─> 5,1 V 5 A step-down ─> Raspberry Pi 5 (GPIO 5 V)
   └─> 6 V UBEC ─> LD-1501MG servo (+/−)

Raspberry Pi 5
   ├─ USB ─> Arducam IMX291 kamera (UVC)
   ├─ USB ─> Pico (seri haberleşme + Pico'nun beslemesi)
   └─ GPIO ─> Başlat butonu, hazır LED'i

Pico (3,3 V lojik)
   ├─ PWM + DIR × 2 ─> MDD10A (3,3 V uyumlu)
   └─ PWM ─> seviye dönüştürücü ─> servo sinyali
Tüm GND'ler ortak.
```

## 6. Kurulum notları

- Pi 5'i 5 V 5 A DC-DC ile besle. GPIO'dan beslenirse `config.txt` içine `usb_max_current_enable=1` ekle.
- Yarışma imajında `dtoverlay=disable-wifi` ve `dtoverlay=disable-bt`.
- Motor, servo, Pi ve Pico beslemeleri ayrı regülatörden; toprak (GND) ortak.
