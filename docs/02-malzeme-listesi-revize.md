# Malzeme Listesi – Son Hâl (2 Araç, ≤ 220.000 ₺)

Kaynaklar: *Otonom Araç Bütçe ve Proforma Taslağı*, takım arkadaşının değerlendirmesi, 2026 Otonom Araç Kategori Kılavuzu, satıcı/üretici sayfaları (arama sonuçları).

- Taslakta olan ürünlerde taslaktaki birim fiyat kullanıldı.
- **"Bütçe payı"** yazan satırlar yeni ürünlerdir. Fiyat tahminidir, satıcıdan teyit edilecek.
- İki araç aynı donanımla kurulur. Böylece birbirinin yedek parçası olur (kılavuz: aynı tip parça aynı konumda değiştirilebilir).

---

## 1. Önemli düzeltme: Hiwonder Ackermann şasi ALINMAYACAK

| Bulgu | Kaynak |
|---|---|
| Bir satıcı ölçüyü **320 × 250 × 130 mm** veriyor → 20 × 30 cm'ye sığmaz | Alibaba ürün sayfası |
| Taban plakası 270 × 120,5 mm; arka 2 motor sırt sırta → kaba hesapla genişlik ≈ 21–24 cm | Hiwonder / ThinkRobotics + hesap |
| Motorlar **enkoderli**, redüksiyon **1:90** (≈ 107 RPM) → hem yasak riski hem yavaş | Hiwonder ürün sayfası |
| En küçük dönüş yarıçapı 0,173 m (iyi, ama ölçü sorunu çözmüyor) | Hiwonder SSS |

Sonuç: Satıcı tekerlekler dahil dış ölçünün **≤ 19 × 29 cm** olduğunu yazılı vermeden bu şasi alınmaz. Ölçü aşımı = yarışmaya kabul edilmeme.

## 2. Yerine: kendi şasimiz (diferansiyel sürüş, 18 × 26 cm hedef)

- 2 adet 25 mm redüktörlü motor (JGA25-370, enkodersiz) + 2 adet 65 mm teker + 1 sarhoş teker.
- Gövde: 3B baskı / alüminyum veya pleksi plaka. Kaba hesap genişlik ≈ 18 cm.
- Neden:
  - 20 × 30 cm'ye **kesin** sığar; ölçüyü biz belirleriz.
  - Park payı ±4 cm. Yerinde dönerek hizalanmak bunu kolaylaştırır.
  - Çıkmaz yolda sağa dönüş ve sollamada şerit değişimi kolay.
  - Servo yok → daha az parça, daha az arıza.
  - Kural değişirse gövde yeniden basılır.
- Dezavantaj: Enkoder olmadığı için düz giderken hafif kayma olur. Kamera ile şerit takibi bunu zaten düzeltir.
- Taban yüksekliği ≥ 15 mm; sarhoş teker 10 mm tümseği aşabilmeli (mutlaka test).

## 3. Siparişten çıkarılanlar

| Ürün | Neden |
|---|---|
| 2D LiDAR × 2, RTK GNSS, RealSense D435i, enkoder seti, IMU, ultrasonik × 4, kablosuz kumanda | Şartname: kamera dışı sensör ve uzaktan kontrol yasak (129.856,24 ₺) |
| Jetson Orin Nano × 2 | 220.000 ₺ bütçeye sığmıyor; Pi 5 yeterli |
| Hiwonder Ackermann şasi | Ölçü aşımı riski (Bölüm 1) |
| JGB37-520 motor, MG995/yedek servo | Yeni şasiye uymuyor / gerek yok |
| ESP32 | Dahili Wi-Fi/BT; yerine kablosuz modülü olmayan Pico |
| TB6612FNG, 1 TB NVMe | Görev tekrarı / gerek yok |

## 4. Son sipariş listesi

| # | Malzeme | Adet | Birim ₺ | Tutar ₺ | Not |
|---|---|---|---|---|---|
| 1 | Raspberry Pi 5 8 GB + Active Cooler + 128 GB microSD | 2 | 10.000,00 | 20.000,00 | Bütçe payı |
| 2 | Yedek microSD (yarış imajının kopyası) | 2 | 500,00 | 1.000,00 | Bütçe payı |
| 3 | ELP IMX291 USB kamera, lens ~100–120° (balık gözü değil) | 3 | 6.000,00 | 18.000,00 | Araç başı 1 + 1 yedek |
| 4 | Şase parçaları: plaka, motor braketi, 65 mm teker × 2, sarhoş teker, vida/aralayıcı | 2 | 5.000,00 | 10.000,00 | Bütçe payı |
| 5 | JGA25-370 12 V redüktörlü motor, **enkodersiz**, ~300–400 RPM | 6 | 500,00 | 3.000,00 | Araç başı 2 + 2 yedek; bütçe payı |
| 6 | Raspberry Pi Pico (**W olmayan**) | 3 | 1.500,00 | 4.500,00 | Araç başı 1 + 1 yedek; üst sınır |
| 7 | Çift kanallı DC motor sürücüsü (≥ 3 A sürekli/kanal) | 3 | 4.500,00 | 13.500,00 | Araç başı 1 + 1 yedek; üst sınır |
| 8 | Akıllı şarj cihazı + korumalı 3S batarya seti | 2 | 12.000,00 | 24.000,00 | Toplam en az 4 batarya, 2 şarj cihazı |
| 9 | DC-DC regülatör (Pi 5 için 5 V 5 A) + güç dağıtım | 2 | 5.500,00 | 11.000,00 | |
| 10 | Acil durdurma, sigorta, güvenlik seti | 2 | 3.500,00 | 7.000,00 | Her araçta bağımsız |
| 11 | Montaj, konnektör, kablo seti | 2 | 7.000,00 | 14.000,00 | Yedek kamera kablosu dahil |
| 12 | Başlatma butonu + hazır LED'i (acil durdurmadan ayrı) | 2 | 500,00 | 1.000,00 | Bütçe payı; buton = 50 puan |
| 13 | Yedek tekerlek + mekanik bağlantı seti | 1 | 4.500,00 | 4.500,00 | Ortak |
| 14 | Elektronik laboratuvar güç kaynağı | 1 | 10.000,00 | 10.000,00 | Ortak |
| 15 | Dijital multimetre | 1 | 4.000,00 | 4.000,00 | Ortak |
| 16 | Lehim istasyonu + ekipman | 1 | 9.000,00 | 9.000,00 | Ortak |
| 17 | 3D yazıcı + filament | 1 | 28.000,00 | 28.000,00 | Ortak; **şase için kritik** |
| 18 | Test parkuru, trafik işareti, çizgi seti | 1 | 20.000,00 | 20.000,00 | Ortak; gerçek ölçüye yakın |
| 19 | Kablolu USB gamepad + Li-Po güvenlik çantası | 1 | 1.500,00 | 1.500,00 | Bütçe payı |
| | **TAHMİNİ GENEL TOPLAM** | | | **204.000,00** | 220.000'e **16.000** pay (fiyat farkları için) |

- Okulda varsa 14–17. satırlar düşülür: **51.000 ₺** daha tasarruf.

## 5. Siparişten önce

1. Kameranın **lens açısını** ve yakın netlemesini satıcıya sorun.
2. Motorun RPM, tork ve kilitlenme akımını alın; sürücü akımı bundan yüksek olmalı.
3. Batarya setindeki batarya ve şarj cihazı adetlerini yazılı alın.
4. Resmî kanaldan sorun: "Raspberry Pi'nin dahili Wi-Fi/Bluetooth'u yazılımla tamamen kapatılmışsa uygun mudur?" (Kural "kapalı olmalıdır" diyor; yazılı teyit en güvenlisi.)

## 6. Kurulum notları

- Pi 5'i 5 V 5 A DC-DC ile besleyin. GPIO'dan beslenirse `config.txt` içine `usb_max_current_enable=1` ekleyin.
- Yarışma imajında `dtoverlay=disable-wifi` ve `dtoverlay=disable-bt`.
- Motor, Pi ve Pico beslemeleri ayrı regülatörden; toprak (GND) ortak.
