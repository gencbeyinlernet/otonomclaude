# Malzeme Listesi – Son Hâl: Jetson Orin Nano (2 Araç, ≤ 220.000 ₺)

Kaynaklar: *Otonom Araç Bütçe ve Proforma Taslağı*, takım arkadaşının değerlendirmesi, 2026 Otonom Araç Kategori Kılavuzu, satıcı/üretici sayfaları (arama sonuçları).

- Taslakta olan ürünlerde taslaktaki birim fiyat kullanıldı.
- **"Bütçe payı"** yazan satırlar yeni ürünlerdir. Fiyat tahminidir, satıcıdan teyit edilecek.
- İki araç aynı donanımla kurulur; birbirinin yedek parçası olur.
- Yedek parçalar kullanılan parçayla **aynı model** olmalı (Kılavuz 5.1).

---

## 1. Ana kart kararı: Jetson Orin Nano Super

- Takım kararı: Jetson Orin Nano Super 8 GB (2 adet).
- Avantajları: GPU ile derin öğrenme (YOLO vb.) hızlı çalışır; Wi-Fi/BT kartı (M.2 Key E) **sökülebilir** → kablosuz kuralı fiziksel olarak sağlanır.
- Bedeli: Pi 5'e göre ≈ 53.000 ₺ fazla. Bütçeye sığması için Bölüm 4'teki kalemler kesildi.

**Jetson'a özel notlar:**

| Konu | Uygulama |
|---|---|
| Kutudan çıkanlar | Modül + taşıyıcı kart, soğutucu fan, 19 V adaptör, Wi-Fi/BT kartı |
| Depolama | Kitte depolama yok → 500 GB NVMe SSD (listede); ilk kurulum için 128 GB microSD |
| Araçta besleme | 3S → **ayrı sigorta** → 5,5 × 2,5 mm DC jak. Taşıyıcı kartın DC girişi **9–20 V** (NVIDIA forumundaki kart spesifikasyonu alıntıları); 3S (10,5–12,6 V) doğrudan uygun. 19 V step-up yalnızca testte voltaj düşüşünden reset olursa eklenir. |
| Masada besleme | Kitin kendi 19 V adaptörü (laboratuvar güç kaynağına gerek kalmaz) |
| Yarışma | Wi-Fi/BT kartı sökülür; program açılışta otomatik başlar (systemd) |
| Kamera / Pico | Jetson USB portlarına bağlanır |
| Buton / LED | Jetson 40 pin GPIO (3,3 V) |

## 2. Şasi: Hiwonder Ackermann Steering Chassis × 2 (ALINDI)

| Özellik | Değer | Durum |
|---|---|---|
| Taban plakası | 270 × 120,5 mm, alüminyum | Tekerlekli dış ölçü değil |
| Tekerlekli dış ölçü | Bir satıcı 320 × 250 × 130 mm diyor | **Teyitsiz – gelince ölçülecek** |
| Arka motorlar | 2 × 12 V JGB37-520, **enkoderli**, 1:90 (≈ 107 RPM) | Yarış aracında kullanılmayacak |
| Direksiyon servosu | LD-1501MG dijital, 17 kg·cm | Kullanılacak ✅ |
| En küçük dönüş yarıçapı | 0,173 m | Parkura yeter ✅ |
| Pakette | 4 kanallı **enkoder** motor sürücü kartı | Yarış aracında kullanılmayacak |

**Geldiğinde ilk iş:** İç ölçüsü 200 × 300 mm karton kutu testi; teker çapı ≤ 100 mm; kamera direği dahil yükseklik ≤ 230 mm.

**Genişlik 20 cm'yi aşarsa:** 1) enkodersiz motor, 2) dar teker/kısa kaplin, 3) 3B baskı yeni arka motor braketi.

## 3. Son liste (takımın kesinleştirdiği hâl)

Ürün linkleri: [03-urun-linkleri.md](03-urun-linkleri.md)

| # | Ürün adı / marka / model | Adet | Tutar ₺ | Not |
|---|---|---|---|---|
| 1 | **Hiwonder Ackermann Steering Chassis** (metal; LD-1501MG servo + JGB37-520 motorlu) | 2 | 36.000,00 | **ALINDI** |
| 2 | **NVIDIA Jetson Orin Nano Super Developer Kit 8 GB** – parça no **945-13766-0005-000** | 2 | 73.080,00 | Fan + 19 V adaptör kutuda |
| 3 | **WD Blue SN580 500 GB M.2 2280 NVMe (WDS500G3B0E)** – yedek: Samsung 980 500 GB (MZ-V8V500BW) | 2 | 6.000,00 | SATA M.2 alınmaz |
| 4 | **Arducam 1080P Low Light Wide Angle USB Camera** – **B0200**, Sony IMX291, 100°, UVC (Samm MP02535) | 3 | 12.271,74 | Biri yedek; mikrofon kullanılmaz |
| 5 | **JGB37-520 redüktörlü DC motor, 12 V, 1:30 (≈ 320 RPM), enkodersiz**, 6 mm D mil | 6 | 2.494,50 | 4 + 2 yedek |
| 6 | **Hiwonder LD-1501MG** dijital servo, 17 kg·cm, metal dişli | 1 | 1.500,00 | Tek satışı bulunamadı → Hiwonder'a sor; yoksa iptal |
| 7 | **Raspberry Pi Pico H** (RP2040, pin başlıklı) – ürün kodu **SC0917** | 3 | 4.500,00 | Pico W / WH değil; biri yedek |
| 8 | **Pololu Dual VNH5019 (2507)** çift kanallı motor sürücü (5,5–24 V, 12 A sürekli / 30 A tepe) – Türkiye'de yoksa Cytron MDD10A Rev2.0 | 2 | 9.000,00 | 3,3 V lojik uyumlu; iki araçta aynı model |
| 9 | **ProFuse 11,1 V 3S 2200 mAh 40C Li-Po (XT60)** ×4 + **SkyRC iMAX B6 V2** şarj cihazı + 12 V 5 A adaptör + XT60 şarj kablosu | 1 set | 24.000,00 | Türkiye'de stoklu modeller |
| 10 | **12 V→19 V 5 A (95 W) kapalı kutulu step-up** ×2 + **Hobbywing UBEC 5A V2-Air (HW30607000)** ×2 (6,0 V ayarlı) + **XT60 1→2 Y kablo** ×4 | 2 set | 11.000,00 | Jetson ve servo beslemesi |
| 11 | **KCD1 12 V 20 A anahtar** + **LA38 metal acil stop, bas-çevir (NC)** + **kablolu bıçak sigorta yuvası + 15 A sigorta** | 2 set | 7.000,00 | Her araçta bağımsız |
| 12 | XT60 erkek-dişi ×10 çift, 16 AWG + 22 AWG silikon kablo, 5,5 × 2,5 mm DC fiş ×2, **BSS138 4 kanal seviye dönüştürücü** ×3, USB-A–micro USB 30 cm ×3, M3 vida/aralayıcı seti, makaron, kablo bağı | İki araçlık | 7.000,00 | |
| 13 | **WD16H-P0 16 mm metal anlık (1NO) buton** ×2 + **5 mm yeşil LED + 330 Ω** ×2 | 2 set | 1.000,00 | Acil durdurmadan ayrı |
| 14 | **Hiwonder Ackermann şasiyle aynı teker** (6 mm mil kaplinli) | 1 set | 4.500,00 | **Şasi ölçüldükten sonra al** |
| 15 | Mat siyah PVC zemin, 5 cm beyaz zemin bandı, tabelalar (13 cm levha + 20 cm direk), LED'li trafik ışığı (Arduino Nano), turuncu/sarı kutu, 1000 × 300 × 10 mm tümsek, kırmızı/mavi/yeşil 400 × 280 mm park alanı | 1 set | 15.000,00 | Test pisti |
| | **TOPLAM** | | **214.346,24** | 220.000'e **5.653,76** pay |

**Listede olmayan, okulda yoksa gerekenler:** multimetre, havya seti, Li-Po güvenlik çantası, 3D yazıcı erişimi, Jetson ilk kurulumu için 1 adet 64–128 GB microSD.
Okulda multimetre/havya yoksa: batarya satırı 18.000 ₺'ye (1 şarj seti + 3 ek batarya) indirilerek bütçe korunur.

## 4. Jetson için kesilenler (Pi 5 listesine göre)

| Kalem | Fark ₺ | Neden kabul edilebilir |
|---|---|---|
| **3D yazıcı** | −28.000 | Okul / Deneyap / baskı servisi kullanılır. **Okulda yoksa söyleyin** (kamera bağlantısı ve gerekirse motor braketi basılacak) |
| Laboratuvar güç kaynağı | −10.000 | Jetson masada kendi 19 V adaptörüyle çalışır |
| Lehim istasyonu → ayarlı havya seti | −6.500 | Kablo lehimi için yeterli |
| Yedek motor sürücü | −4.500 | İki araç birbirinin yedeği |
| 2. şarj seti → 3 ek batarya | −6.000 | Tek şarj cihazıyla bataryalar yarıştan önceki gün doldurulur |

## 5. Bağlantı şeması

```
3S Li-Po (11,1–12,6 V) ─ XT60 ─ Sigorta ─ Ana anahtar/acil durdurma
   ├─> Motor sürücü (VNH5019; yoksa motor başına 1 TB6612, kanallar paralel) ─> 2 × JGB37-520 12 V
   ├─> 5 A sigorta ─> Jetson Orin Nano (DC jak 5,5 × 2,5 mm, giriş 9–20 V)
   └─> 6 V UBEC ─> LD-1501MG servo (+/−)

Jetson Orin Nano
   ├─ USB ─> Arducam IMX291 kamera (UVC)
   ├─ USB ─> Pico (seri haberleşme + Pico'nun beslemesi)
   └─ GPIO (3,3 V) ─> Başlat butonu, hazır LED'i

Pico (3,3 V lojik)
   ├─ PWM + yön pinleri ─> motor sürücü (3,3 V uyumlu)
   └─ PWM ─> seviye dönüştürücü ─> servo sinyali
Tüm GND'ler ortak.
```

## 6. Siparişten önce

1. Kamera: Samm sayfasında görüş açısı (100°), stok ve fiyatı kontrol et. Mikrofonu kullanma; gerekirse sök.
2. Motor sürücüsünün akımı, JGB37-520'nin kilitlenme akımından yüksek olmalı.
3. Şarj setinin içeriğini (batarya adedi, şarj cihazı) yazılı al. Konnektörler XT60 olsun.
4. Jetson 3S'ten doğrudan beslenir (DC giriş 9–20 V). Batarya hücre başına 3,5 V'un altına indirilmez.
5. **Dar tekerleği şasi gelip ölçülmeden alma.**

## 7. Kurulum notları

- Yarışmada Jetson'un M.2 Key E Wi-Fi/BT kartını sök.
- Motor, servo, Jetson ve Pico beslemeleri ayrı regülatörden; GND ortak.
- Program açılışta otomatik başlasın; butona basınca hazır olsun.
