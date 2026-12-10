# Malzeme Listesi – Şartnameye Göre Revize (2 Araç)

Kaynak: *Otonom Araç Bütçe ve Proforma Taslağı* (tek araç, 298.699,02 TL) + 2026 Otonom Araç Kategori Kılavuzu.
Birim fiyatlar taslaktaki fiyatlardır. Değişen ürünlerin fiyatını satıcıdan teyit edin.

---

## 1. Listeden ÇIKARILMASI gerekenler (şartnameye aykırı)

| Ürün | Taslak tutar | Neden |
|---|---|---|
| 2D LiDAR × 2 | 54.000,00 | Lidar açıkça yasak (Madde 2.1.7) |
| RealSense D435i derinlik kamerası | 31.856,24 | Mesafe ölçer + dahili IMU ("i") → sensör yasağı |
| RTK GNSS alıcı + anten | 30.000,00 | Sensör; kapalı salonda işe yaramaz; RF alıcı |
| Tekerlek enkoderi seti | 3.000,00 | Enkoder bir sensördür |
| IMU 9 eksen | 3.500,00 | Sensör |
| Ultrasonik sensör × 4 | 1.000,00 | Açıkça yasak |
| Kablosuz kumanda + alıcı | 6.500,00 | RF uzaktan kontrol yasak (Madde 2.3) |
| TB6612FNG × 2 | 255,38 | Yasak değil ama gereksiz: 1,2 A sürekli akım 37 mm motorlara yetmez |
| **Toplam tasarruf (tek araç)** | **130.111,62** | |

> Bu ürünler araçta takılı olmasa bile teknik kontrolde sorun çıkarabilir. Yarış aracına hiç koymayın.

## 2. DEĞİŞTİRİLMESİ gerekenler

| Taslaktaki | Yerine | Neden |
|---|---|---|
| ESP32 × 2 | Raspberry Pi Pico (**W olmayan**) veya Arduino Nano (klasik) | ESP32'de Wi-Fi/BT dahili; yarışmada kapalı olmalı, ispatı zor |
| 12 V 37 mm **107 RPM** motor | 12 V 37 mm **~300–330 RPM, enkodersiz** | 107 RPM + 65–85 mm teker ≈ 0,36–0,48 m/s. 300 RPM + 65 mm ≈ 1,0 m/s. Süre puanında ≈ 50 puan fark |
| MG995 servo | Dijital, metal dişli, hızlı servo (≈ 0,1 sn/60°) | MG995 analog; ölü bölgesi ve titremesi şerit takibini bozar. Şasinin kendi dijital servosu varsa onu kullanın |
| 1 TB NVMe | 256–512 GB NVMe yeterli | Video kaydı için yeter; tasarruf |

## 3. Sipariş öncesi KONTROL edilecekler

- **Hiwonder Ackermann şasi ölçüsü:** Hiwonder'ın birden çok Ackermann şasisi var, ölçüleri farklı. Tekerlekler dahil dış ölçüyü satıcıdan yazılı alın. Kamera ve elektronikle birlikte **20 × 30 × 25 cm kutuya rahatça** girmeli.
- **Şasiyle gelen parçalar:** Enkoderli motor veya IMU'lu kontrol kartı geliyorsa yarış aracında kullanmayın.
- **Jetson Orin Nano geliştirme kiti:** Kutudan Wi-Fi kartı (M.2) takılı gelir. Yarışmada sökün. Geliştirmede Ethernet ya da Wi-Fi kullanabilirsiniz.
- **Jetson güç girişi:** 3S batarya + DC-DC ile besleyin; giriş voltaj aralığını kit dokümanından doğrulayın.
- **ELP kamera lensi:** Geniş açı (~100–120°) seçin. 170° balık gözü distorsiyonu artırır.
- **Batarya:** 12 V motor için 3S Li-Po/Li-ion. Araç başına en az 2–3 dolu batarya (şarj için ek süre yok).

## 4. 2 araç için revize liste

| # | Malzeme | Adet | Birim ₺ | Tutar ₺ | Not |
|---|---|---|---|---|---|
| 1 | NVIDIA Jetson Orin Nano Super 8 GB geliştirme kiti | 2 | 36.540,00 | 73.080,00 | Wi-Fi kartı yarışmada sökülecek |
| 2 | Ackermann direksiyonlu şasi (ölçüsü teyitli) | 2 | 18.000,00 | 36.000,00 | ≤ 20 × 30 cm |
| 3 | ELP IMX291 USB kamera, geniş açı | 3 | 6.000,00 | 18.000,00 | Araç başı 1 + 1 yedek/ikinci kamera |
| 4 | 12 V 37 mm ~300 RPM redüktörlü DC motor, **enkodersiz** | 6 | 415,75 | 2.494,50 | Araç başı 2 + 2 yedek |
| 5 | Dijital metal dişli servo | 3 | 215,90 | 647,70 | Fiyat teyit edilecek |
| 6 | NVMe SSD (256–512 GB) | 2 | 6.000,00 | 12.000,00 | Küçük kapasite daha ucuz |
| 7 | Raspberry Pi Pico (W olmayan) / Arduino Nano | 3 | 1.500,00 | 4.500,00 | Fiyat ESP32'den düşük olur |
| 8 | Çift kanallı DC motor sürücü (uygun akım) | 2 | 4.500,00 | 9.000,00 | |
| 9 | Akıllı şarj cihazı + korumalı batarya seti | 2 | 12.000,00 | 24.000,00 | İkinci set = yedek bataryalar |
| 10 | DC-DC regülatör + güç dağıtım seti | 2 | 5.500,00 | 11.000,00 | |
| 11 | Acil durdurma, sigorta, güvenlik seti | 2 | 3.500,00 | 7.000,00 | Güç anahtarı sensör değildir |
| 12 | Montaj profili, bağlantı, kablo seti | 2 | 7.000,00 | 14.000,00 | |
| 13 | Yedek tekerlek + mekanik bağlantı seti | 1 | 4.500,00 | 4.500,00 | Ortak |
| 14 | Elektronik laboratuvar güç kaynağı | 1 | 10.000,00 | 10.000,00 | Ortak |
| 15 | Dijital multimetre | 1 | 4.000,00 | 4.000,00 | Ortak |
| 16 | Lehim istasyonu + ekipman | 1 | 9.000,00 | 9.000,00 | Ortak |
| 17 | 3D yazıcı + filament | 1 | 28.000,00 | 28.000,00 | Ortak; kamera direği ve gövde |
| 18 | Test parkuru, trafik işareti, çizgi seti | 1 | 10.000,00 | 10.000,00 | Ortak |
| | **TAHMİNİ TOPLAM (2 araç)** | | | **277.222,20** | |

Karşılaştırma: Taslağı 2 araç için ikiye katlamak **597.398,04 ₺** ederdi.

## 5. Listeye EKLENECEKLER (ucuz, fiyat sorulacak)

- Başlat butonu + durum LED'i + ana güç anahtarı × 2 (buton = 50 puan)
- Kablolu USB gamepad × 1 (geliştirmede elle sürüş ve veri toplama; kablosuz değil)
- Li-Po güvenlik çantası × 1
- Trafik ışığı simülatörü: kırmızı/sarı/yeşil LED + Arduino Nano (rastgele süreli başlangıç testi)
- Test pisti için: mat siyah zemin, beyaz bant, turuncu kutu (20 × 30 × 25 cm), sarı kutu (20 × 45 × 25 cm), 10 mm tümsek, kırmızı/mavi/yeşil park alanları
- Kamera kalibrasyonu için basılı satranç tahtası

## 6. Daha ucuz alternatif (isteğe bağlı)

- Jetson yerine **Raspberry Pi 5 (8 GB) + Active Cooler**: klasik görüntü işleme için yeterli. ABD liste fiyatına göre Jetson'un yaklaşık üçte biri. 2 CSI kamera portu var.
- Jetson avantajı: GPU ile derin öğrenme (tabela/nesne tanıma) rahat çalışır.
