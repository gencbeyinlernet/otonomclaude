# Otonom Araç – Şartname Analizi ve Kazanma Stratejisi

Kaynak: *18. Uluslararası MEB Robot Yarışması – Otonom Araç Kategori Kılavuzu (2026)*.
Kılavuzdaki müsabaka kartında tarih **05/2026**. Yeni sezon kılavuzu çıkınca bu belgeyi farklara göre güncelleyin.

---

## 1. Özet: Nasıl birinci olunur?

- **Puan = görev puanları (en fazla 600) + bitirme süresi katsayısı (240 − süre sn).**
- 1 saniye = 1 puan. 1 görev = 50–100 puan. → **Önce %100 görev, sonra hız.**
- Süre puanı **sadece parkuru bitirene** verilir. Takılıp kalmak = süre puanının tamamını kaybetmek.
- Gerçekçi birincilik hedefi: tüm görevler + 60–75 sn'de bitiş ≈ **765–780 puan**.
- Yaya geçidi, hemzemin geçit, tümsek yeri/sırası, sollanacak aracın yeri ve park renk sırası **her yarışmacı için değişebilir**. → Hiçbir şeyi koordinata göre kodlamayın; her şeyi kamerayla algılayın.
- Işık, ekran, flaş gibi çevresel nedenlerle **itiraz kabul edilmez**. → Görüntü işleme ışığa dayanıklı olmalı.

## 2. Puan tablosu (Müsabaka Kartı)

| Görev | Puan | Şart |
|---|---|---|
| Buton ile başlatma | 50 | Bilgisayar bağlamadan, butonla hazır hâle gelmeli |
| Trafik ışığı başlangıcı | 50 (2. deneme 25) | Yeşilden sonra **≤ 3 sn** içinde hareket. 2. denemede 15 sn'de kalkmazsa o tur diskalifiye |
| Yaya geçidi | 50 | Geçide **≤ 30 cm** kala dur, **≥ 5 sn** bekle |
| Hemzemin geçit | 50 | Aynı: ≤ 30 cm, ≥ 5 sn |
| Hız tümseği | 50 | Şeritten/parkurdan çıkmadan geç. Elle yardım = 0 puan |
| Araç sollama | 100 | Sadece "sollama serbest" bölgesinde sollamalı |
| Çıkmaz yol | 100 | Çıkmaz yola girmeden **sağa** dönmeli |
| Kırmızı alana park | 100 | Aracın tamamı kırmızı alanın içinde durmalı |
| Bölge tamamlama | 50 | Parkurdan çıkmadan; sollama yasağı bölgelerinde şerit ihlali yapmadan |
| Bitirme süresi katsayısı | 240 − süre | Sadece parkuru tamamlayana |

- Azami tur süresi: **4 dk (240 sn)**. Süre araç **hareket ettiği an** başlar; ışıkta beklemek süreye sayılmaz.
- Eşitlikte kısa süre kazanır.
- Şerit ihlali: aracın **herhangi bir parçasının** orta beyaz çizgiyi geçip karşı şeridin siyah zeminine taşması.

## 3. Diskalifiye ve teknik kontrol riskleri

| Kural | Ne yapmalı |
|---|---|
| 20 × 30 cm kutuya **rahatça** sığmalı, yükseklik ≤ 25 cm, tekerlek çapı ≤ 10 cm | Kamera direği, kablo, buton dahil ölçün. Hedef ≤ 18 × 28 × 23 cm |
| **Sadece kamera.** Mesafe, IR, ultrasonik, Lidar ve "her türlü elektronik veya mekanik sensör" yasak | **Enkoder, IMU, derinlik kamerası, GPS kullanmayın.** Kontrolde "kamera dışında sensör içermiyor mu" bakılıyor; bağlı olmasa da kartta durması risk |
| Wi-Fi, Bluetooth, IR, RF modülleri yarışmada **kapalı** olmalı | Raspberry Pi 5: `config.txt` ile `dtoverlay=disable-wifi`, `dtoverlay=disable-bt`. Jetson: M.2 Wi-Fi kartını sökün. ESP32 yerine kablosuz modülü olmayan MCU (Pico/Arduino Nano). RC alıcısı olmasın |
| Yazılım tamamen takıma ait | Blok tabanlı/hazır kontrol yazılımı yasak. Donkeycar, openpilot gibi hazır otonom sürüş projeleri kullanmayın. OpenCV gibi kütüphaneler kullanılabilir; karar ve kontrol kodu sizin olmalı |
| Yarışma günü sadece tekerlek ve pil değişir | Gövde değişirse diskalifiye. Tasarımı kayıt fotoğrafından önce dondurun |
| Kare kod sabit gövdede olmalı | Sökülebilir parçaya yapıştırmayın |
| Hakem izni olmadan araca dokunmak | O tur diskalifiye |
| Şarj için ek süre yok | Dolu yedek bataryalarla gelin |
| Piste iz/zarar, kesici parça, sıvı/yanıcı enerji yasak | Kauçuk teker, yuvarlatılmış kenar, Li-Po/Li-ion pil |

Gri alanları (ör. pil voltajı ölçümü) resmî kanaldan **yazılı** sorun.

## 4. Parkur analizi (Şekil 1)

- Alan **10 m × 6 m**, siyah zemin, beyaz şerit çizgileri.
- İki şeritli yol genişliği ≈ **100 cm** (yaya geçidi 1000 mm; park alanı 3 × 280 + 4 × 40 = 1000 mm). Şerit ≈ 50 cm.
- Kesik orta çizgi aralığı 200 mm (Şekil 2). Bu bilinen aralık, kamerayla mesafe/hız ölçmek için kullanılabilir.

**Rota (Şekil 1'den yorum):**

1. Başlangıç sol üstte, doğuya doğru. Trafik ışığı başlangıçtan **1 m** ileride (±%10), aracın sağında.
2. Üst düzlük: sollama yasağı (karşı şeritte sarı araç), geçit.
3. Sağ üst viraj (sarı araç) → sağ dikey kol: hız tümseği.
4. Alt düzlük batıya: geçit, sarı araç, sonra sollama serbest bölge.
5. Sol altta T-kavşak: düz devam **çıkmaz yol**. Doğrusu **sağa dönüp** S kısmına girmek.
6. S kısmı: 3. sıra doğuya → sağda U dönüşü → 2. sıra batıya.
7. 2. sıranın sonunda kırmızı/mavi/yeşil park alanları.

- Rota uzunluğu (ölçekten kaba tahmin): **35–40 m**.
- Gönderilen renkli S pist görseli 2026 Şekil 1'den farklı (çıkmaz yol yok). Esas alınacak olan güncel kılavuzdaki şekil.

**Nesneler:**

| Nesne | Ölçü | Algılama ipucu |
|---|---|---|
| Yaya geçidi | 1000 × 400 mm; 50 mm çubuk, 50 mm ara, 200 mm boy | Paralel kısa beyaz çubuklar |
| Hemzemin geçit | 1000 × 400 mm; ray + travers deseni | Izgara deseni |
| Hız tümseği | 1000 × 300 mm, **10 mm** yükseklik, sarı-siyah | Yerde sarı-siyah şeritler |
| Park alanları | Her biri **400 × 280 mm**, 40 mm beyaz ayraç; şerit sonundan 300 mm sonra | Büyük renkli dikdörtgenler |
| Trafik ışığı | 30–35 cm yükseklik | 3 lamba; konum + renk |
| Tabelalar | 13 cm levha + 20 cm direk; nesnenin **başlangıcına hizalı**, yol kenarında | Yaya, hemzemin, tümsek, sollama serbest, çıkmaz yol, park |
| Sollanacak araç | **Turuncu**, 20 × 30 × 25 cm, 1 adet | Kendi şeridinde turuncu blok |
| Yasak bölge araçları | **Sarı**, 20 × 45 × 25 cm | Karşı şeritte sarı blok |
| Bölge sınırları | Yol kenarında **mavi** işaretler | — |

## 5. Süre bütçesi

| Kalem | 0,7 m/s | 1,0 m/s |
|---|---|---|
| Sürüş (~38 m) | ~54 sn | ~38 sn |
| 2 × durma (5,5 sn) + yavaşlama | ~13 sn | ~13 sn |
| Sollama, park, viraj yavaşlaması | ~6 sn | ~6 sn |
| **Toplam / süre puanı** | **~73 sn → +167** | **~57 sn → +183** |

Sonuç: Düzlüklerde ≥ 1 m/s yapabilen araç gerekir. **107 RPM motor bunun için yavaş** (bkz. malzeme listesi).

## 6. Görev bazlı strateji

**Buton + trafik ışığı (100):**
- Program açılışta otomatik başlasın (systemd servisi). Butona basınca "hazır" LED'i yansın.
- Işık kutusunu bul; 3 lambadan hangisinin yandığını **konum + renk** ile belirle.
- Yeşili 3 ardışık karede görünce kalk. Önce kırmızı/sarı görülmüş olmalı (erken kalkış koruması). Hedef tepki < 0,5 sn.

**Yaya geçidi / hemzemin (100):**
- Kuşbakışı (IPM) görüntüde mesafeyi cm olarak ölç. Geçide 10–20 cm kala dur.
- **5,5–6 sn** bekle (5,0 sn risklidir).
- Yaya = paralel çubuk; hemzemin = ızgara. Tabela erken uyarı olarak kullanılır.
- Kameranın kör bölgesi durma mesafesinden kısa olmalı. Değilse geçidi uzaktan ölç, kalan mesafeyi görsel odometriyle say.

**Hız tümseği (50):**
- Taban yüksekliği ≥ 2 cm. Tümseğe yavaş gir.
- Tümsek üstünde direksiyonu son değerde tut (kamera açısı değişir, şerit hesabı bozulur).
- Sarı-siyah tümseği sarı araçla karıştırma: tümsek yerde düz, araç yüksek blok.

**Sollama (100):**
- "Sollama serbest" tabelasını görünce izin bayrağını aç.
- Kendi şeridinde turuncu blok + izin + karşı şerit boş → sol şeride geç, geç, sağa dön.
- Kamera sadece önü görür: turuncu blok görüntüden çıktıktan sonra ~75 cm daha ilerle (mesafeyi kesik çizgi sayarak ölç). İstersen yan kamera ile doğrula.
- Yasak bölgede **asla** şerit değiştirme.

**Çıkmaz yol (100):**
- Çıkmaz yol tabelası (mavi kare, beyaz T) + düz yolun bittiğini algıla.
- Kavşakta "sağ kenar çizgisini takip et" moduna geç → araç doğal olarak sağa döner.

**Park (100):**
- Kırmızıyı uzaktan bul. Renk sırası her yarışmada değişir.
- Şerit çizgileri bitmeden yanal kaymaya başla; 280 mm genişliğin ortasına hizalan.
- 20 × 30 araçla pay sadece **±4 cm yan, ±5 cm boy**. → Aracı küçük tutun.
- HSV'de kırmızı (0–10 ve 170–180) ile turuncuyu (≈10–25) ayırın; şekil/konumla doğrulayın.

**Bölge tamamlama (50):**
- Virajda iç şeride kesme yapma; şerit merkezini takip et.

**Elle yerleştirme sonrası:**
- Araç pistten çıkarsa yarışmacı onu çıktığı yere koyar. Araç kaldırılınca durmalı, yere konunca şeridi bulup **kendiliğinden** devam etmeli.

## 7. Yazılım mimarisi

```
Kamera (sabit pozlama) → distorsiyon düzeltme + kuşbakışı (IPM)
  → Şerit algılama (beyaz eşik, sağ kenar + orta çizgi)
  → Nesne dedektörleri (ışık, geçitler, tümsek, turuncu/sarı araç, park renkleri, tabelalar)
  → Görev durum makinesi (FSM)
  → Kontrol: Pure Pursuit direksiyon + hız profili
  → MCU (PWM, 200 ms komut gelmezse dur)
  → Kayıt: her turun görüntü + kararları diske
```

- Durumlar: BEKLE_BUTON → BEKLE_YEŞİL → ŞERİT_TAKİP ↔ {DUR_GEÇİT, TÜMSEK, SOLLAMA, KAVŞAK_SAĞ, PARK} → BİTTİ; ayrıca KAYIP (şerit yok → dur, ara).
- Enkoder yasak → hız/mesafe kamerayla: kesik çizgi sayımı veya kuşbakışı görüntüde faz korelasyonu (`cv2.phaseCorrelate`).
- Pozlama, beyaz dengesi ve odak **kilitli** olmalı. Kısa pozlama (≤ 4 ms) hareket bulanıklığını önler.
- Renk eşikleri tek bir ayar dosyasında olmalı; deneme turunda salon ışığına göre güncellenir.
- Tabelalar için klasik yöntem (renk + şekil + şablon) veya kendi topladığınız veriyle eğittiğiniz küçük bir model.

## 8. Geliştirme planı

1. Donanım, güç, kamera montajı; kablolu gamepad ile elle sürüş.
2. Tüm nesnelerin farklı ışıkta video kaydı (veri seti).
3. Kamera kalibrasyonu (satranç tahtası) + kuşbakışı dönüşüm.
4. Şerit takibi: önce yavaş, sonra hızlı.
5. Buton + trafik ışığı (LED'li ışık simülatörüyle test).
6. Geçitlerde durma, tümsek.
7. Sollama, çıkmaz yol, park.
8. Tam tur + hız profili optimizasyonu.
9. Dayanıklılık: nesne yerlerini ve park renklerini rastgele değiştirip 50+ tam tur. Başarı oranını tabloya yazın.

**Test pisti:** mat siyah zemin (parlak zemin yansıma yapar), beyaz bant, gerçek ölçüde tabelalar, turuncu 20 × 30 × 25 kutu, sarı 20 × 45 × 25 kutu, 10 mm tümsek, 3 renk park alanı. Yer yoksa en az: başlangıç + geçitli düzlük + U dönüşü + T-kavşak/çıkmaz yol + park.

## 9. Yarışma günü kontrol listesi

- Deneme turunda pozlama/beyaz dengesi/renk eşiklerini salona göre ayarla.
- Wi-Fi/BT kapalı (kart sökülü) imajla gel; hakeme gösterebil.
- Dolu yedek bataryalar; aynı tip yedek elektronik.
- Kare kod sağlam, araç kayıt fotoğrafıyla aynı.
- Bekleme süreleri 5,5–6 sn; geçitte durma mesafesi 10–20 cm.
