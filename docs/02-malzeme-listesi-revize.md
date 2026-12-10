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
| Depolama | Kitte depolama yok → 128 GB A2 microSD (NVMe sonradan eklenebilir) |
| Araçta besleme | 3S → **19 V sabit çıkışlı step-up (≥ 60 W)** → 5,5 × 2,5 mm DC jak (orijinal adaptörle aynı voltaj) |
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

| # | Malzeme | Adet | Tutar ₺ | Siparişte yazılacak net özellik |
|---|---|---|---|---|
| 1 | Hiwonder Ackermann şasi | 2 | 36.000,00 | **ALINDI** |
| 2 | Jetson Orin Nano Super 8 GB Developer Kit | 2 | 73.080,00 | Fan ve 19 V adaptör kitte |
| 3 | NVMe SSD 500/512 GB | 2 | 6.000,00 | M.2 2280, PCIe NVMe (SATA değil) |
| 4 | Arducam IMX291 USB kamera | 3 | 12.271,74 | B0200, 100°; biri yedek; mikrofon kullanılmayacak |
| 5 | Enkodersiz motor | 6 | 2.494,50 | **JGB37-520, 12 V, 1:30 (≈ 333 RPM), enkodersiz**, 6 mm D mil |
| 6 | Yedek servo | 1 | 1.500,00 | **Hiwonder LD-1501MG** (şasidekiyle aynı) |
| 7 | Raspberry Pi Pico | 3 | 4.500,00 | **W olmayan**; biri yedek |
| 8 | Çift kanallı motor sürücü | 2 | 9.000,00 | **Cytron MDD10A** veya eşdeğeri: 12 V, kanal başı ≥ 5 A, 3,3 V lojik |
| 9 | Batarya + balanslı şarj sistemi | 4 batarya + şarj | 24.000,00 | **3S Li-Po 2200–3000 mAh, XT60, ≥ 25C** + balanslı Li-Po şarj cihazı |
| 10 | Orin güç dönüştürücü + servo BEC + dağıtım | 2 set | 11.000,00 | **19 V ≥ 60 W step-up** (Jetson) + **6 V ≥ 5 A UBEC** (servo) |
| 11 | Ana şalter, motor acil durdurma, sigorta | 2 set | 7.000,00 | |
| 12 | Kablo, konnektör, braket, montaj | İki araçlık | 7.000,00 | XT60, 14–16 AWG, 5,5 × 2,5 mm DC fiş, **3,3→5 V seviye dönüştürücü**, USB kablolar |
| 13 | Başlatma butonu + hazır LED'i | 2 set | 1.000,00 | Acil durdurmadan ayrı |
| 14 | Yedek tekerlek seti | 1 set | 4.500,00 | **Şasi ölçüldükten sonra al** |
| 15 | Test pisti, tabelalar, görev objeleri | 1 set | 15.000,00 | |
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
   ├─> Motor sürücü (MDD10A, 5–30 V) ─> 2 × JGB37-520 12 V
   ├─> 19 V step-up ─> Jetson Orin Nano (DC jak 5,5 × 2,5 mm)
   └─> 6 V UBEC ─> LD-1501MG servo (+/−)

Jetson Orin Nano
   ├─ USB ─> Arducam IMX291 kamera (UVC)
   ├─ USB ─> Pico (seri haberleşme + Pico'nun beslemesi)
   └─ GPIO (3,3 V) ─> Başlat butonu, hazır LED'i

Pico (3,3 V lojik)
   ├─ PWM + DIR × 2 ─> MDD10A (3,3 V uyumlu)
   └─ PWM ─> seviye dönüştürücü ─> servo sinyali
Tüm GND'ler ortak.
```

## 6. Siparişten önce

1. Kamera: Samm sayfasında görüş açısı (100°), stok ve fiyatı kontrol et. Mikrofonu kullanma; gerekirse sök.
2. Motor sürücüsünün akımı, JGB37-520'nin kilitlenme akımından yüksek olmalı.
3. Şarj setinin içeriğini (batarya adedi, şarj cihazı) yazılı al. Konnektörler XT60 olsun.
4. 19 V step-up en az 60 W olmalı (Jetson MAXN SUPER modunda ≈ 25 W çeker).
5. **Dar tekerleği şasi gelip ölçülmeden alma.**

## 7. Kurulum notları

- Yarışmada Jetson'un M.2 Key E Wi-Fi/BT kartını sök.
- Motor, servo, Jetson ve Pico beslemeleri ayrı regülatörden; GND ortak.
- Program açılışta otomatik başlasın; butona basınca hazır olsun.
