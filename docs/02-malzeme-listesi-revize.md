# Malzeme Listesi – Şartnameye Göre Son Hâl (2 Araç, ≤ 220.000 ₺)

Kaynaklar: *Otonom Araç Bütçe ve Proforma Taslağı*, takım arkadaşının değerlendirmesi, 2026 Otonom Araç Kategori Kılavuzu.

- Taslakta olan ürünlerde taslaktaki birim fiyat kullanıldı.
- **"Bütçe payı"** yazan satırlar yeni ürünlerdir. Fiyat tahminidir, satıcıdan teyit edilecek.
- İki araç aynı donanımla kurulur: aynı yazılım, karşılaştırılabilir testler, ortak yedekler.

---

## 1. Siparişten çıkarılanlar (yarışma aracına konmayacak)

| Ürün | Tutar ₺ | Neden |
|---|---|---|
| 2D LiDAR × 2 | 54.000,00 | Lidar açıkça yasak (Md. 2.1.7) |
| RTK GNSS takımı | 30.000,00 | Kamera dışı konum sensörü |
| RealSense D435i | 31.856,24 | IMU + aktif IR; yazılı uygunluk olmadan alınmaz |
| Tekerlek enkoderi seti | 3.000,00 | Kamera dışı sensör |
| 9 eksen IMU | 3.500,00 | Kamera dışı sensör |
| Ultrasonik × 4 | 1.000,00 | Açıkça yasak |
| Kablosuz kumanda + alıcı | 6.500,00 | Uzaktan kontrol yasak (Md. 2.3) |
| **Toplam** | **129.856,24** | |

Ayrıca çıkarılanlar: TB6612FNG × 2 (görev tekrarı), MG995 (şasi servosuyla geliyor), 107 RPM motor (yavaş), 1 TB NVMe (Pi 5 microSD'den açılır).

## 2. 220.000 ₺ için ana karar: Jetson yerine Raspberry Pi 5

- 2 Jetson = 73.080 ₺. 2 Pi 5 seti ≈ 20.000 ₺. Fark ≈ **53.000 ₺**.
- Pi 5 (8 GB) klasik görüntü işleme (şerit, renk, desen, tabela) için yeterli.
- Pi 5 kart fiyatı mağazalarda **4.410–7.278 ₺** arası görüldü (tarihleri belirsiz). Soğutucu + microSD ile set başına 10.000 ₺ pay ayrıldı.
- Pi 5'in Wi-Fi/BT'si kartın üzerinde. Yarışmada `config.txt` ile kapatılır: `dtoverlay=disable-wifi`, `dtoverlay=disable-bt`.

**Jetson'da kalmak istenirse:** Okulda 3D yazıcı, laboratuvar güç kaynağı, lehim istasyonu ve multimetre varsa (51.000 ₺ düşer) + NVMe yerine microSD + yedek kamera ve yedek sürücü çıkarılırsa ≈ **218.574,50 ₺**. Pay neredeyse yok.

## 3. Şasi hakkında bulunanlar (arama sonuçları, teyit edilecek)

- Hiwonder Ackermann metal şasi: taban plakası **270 × 120,5 mm**.
- **Tekerlekler dahil toplam genişlik bulunamadı.** 20 cm sınırına yakın olabilir. Siparişten önce satıcıdan yazılı alın.
- Paket **enkoderli** JGB37-520 motorlarla geliyor. → Enkoderli motorlar yarış aracına takılmayacak; yerine **enkodersiz**, aynı gövdeli motor.
- Paket LD-1501MG dijital servo ile geliyor. → Sadece 1 yedek servo.
- Taslaktaki "107 RPM" yavaş. **~1:30 redüksiyon (~330 RPM)** seçilecek.

## 4. Son sipariş listesi

| # | Malzeme | Adet | Birim ₺ | Tutar ₺ | Not |
|---|---|---|---|---|---|
| 1 | Raspberry Pi 5 8 GB + Active Cooler + 128 GB microSD | 2 | 10.000,00 | 20.000,00 | Bütçe payı |
| 2 | Hiwonder Ackermann şasi (ölçü teyitli) | 2 | 18.000,00 | 36.000,00 | Tekerlekli ölçü ≤ 20 × 30 cm |
| 3 | ELP IMX291 USB kamera, geniş açı (~100–120°) | 2 | 6.000,00 | 12.000,00 | Araç başı 1 |
| 4 | JGB37-520 12 V ~330 RPM motor, **enkodersiz** | 6 | 415,75 | 2.494,50 | Araç başı 2 + 2 yedek |
| 5 | Yedek dijital servo (LD-1501MG veya dengi) | 1 | 1.500,00 | 1.500,00 | Bütçe payı |
| 6 | Raspberry Pi Pico (**W olmayan**) / Arduino Nano | 3 | 1.500,00 | 4.500,00 | ESP32 yerine; araç başı 1 + 1 yedek |
| 7 | Çift kanallı DC motor sürücüsü (kilitlenme akımına uygun) | 2 | 4.500,00 | 9.000,00 | Araç başı 1 |
| 8 | Akıllı şarj cihazı + korumalı batarya seti (3S) | 2 | 12.000,00 | 24.000,00 | Toplam en az 4 batarya, 2 şarj cihazı |
| 9 | DC-DC regülatör + güç dağıtım seti | 2 | 5.500,00 | 11.000,00 | Pi 5 için 5 V 5 A; servo ve motor ayrı |
| 10 | Acil durdurma, sigorta, güvenlik seti | 2 | 3.500,00 | 7.000,00 | Her araçta bağımsız |
| 11 | Montaj profili, bağlantı, kablo seti | 2 | 7.000,00 | 14.000,00 | Konnektör, yedek kamera kablosu dahil |
| 12 | Başlatma butonu + hazır LED'i (acil durdurmadan ayrı) | 2 | 500,00 | 1.000,00 | Bütçe payı; buton = 50 puan |
| 13 | Yedek tekerlek + mekanik bağlantı seti | 1 | 4.500,00 | 4.500,00 | Ortak |
| 14 | Elektronik laboratuvar güç kaynağı | 1 | 10.000,00 | 10.000,00 | Ortak |
| 15 | Dijital multimetre | 1 | 4.000,00 | 4.000,00 | Ortak |
| 16 | Lehim istasyonu + ekipman | 1 | 9.000,00 | 9.000,00 | Ortak |
| 17 | 3D yazıcı + filament | 1 | 28.000,00 | 28.000,00 | Ortak; kamera bağlantısı ve gövde |
| 18 | Test parkuru, trafik işareti, çizgi seti | 1 | 15.000,00 | 15.000,00 | Ortak |
| 19 | Kablolu USB gamepad + Li-Po güvenlik çantası | 1 | 1.500,00 | 1.500,00 | Bütçe payı |
| | **TAHMİNİ GENEL TOPLAM** | | | **214.494,50** | 220.000'e **5.505,50** pay |

- Okulda varsa 14–17. satırlar düşülür: **51.000 ₺** tasarruf. Bu parayla yedek kamera ve yedek motor sürücüsü alınabilir.

## 5. Sipariş öncesi istenecek bilgiler

1. Şasinin tam model adı, bağlantısı, **tekerlekler dahil dış ölçüsü**, tekerlek çapı, paket içeriği.
2. Enkodersiz motorun tam modeli: RPM, tork, kilitlenme akımı.
3. Motor sürücüsünün sürekli/tepe akımı (motor kilitlenme akımından yüksek olmalı).
4. Kameranın lens açısı, yakın netleme, kullanılacak çözünürlükte gerçek kare hızı.
5. Batarya setindeki batarya ve şarj cihazı adetleri.
