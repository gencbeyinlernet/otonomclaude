# Yazılım, kodlar ve görevler

Arabanın bütün kodu hazır: `kod/` klasörü (sitede Kodlar sayfası, indir: kod.zip). Jetson kamerayı okur ve karar verir; Raspberry Pi Pico motorları ve direksiyonu sürer.

## 1. Araba nasıl düşünüyor?

Her karede (saniyede 30 kez) aynı sıra çalışır: Kamera (640 × 480) → Kuşbakışı dönüşüm (yer düzlemi, 1 cm = 4 piksel) → Algılama (şerit, trafik ışığı, geçit, tümsek, turuncu araç, park alanı, tabela) → Görev yöneticisi (durum makinesi) → Pico'ya `S <hız> <direksiyon>` komutu → VNH5019 motor sürücü ve servo.

Durum makinesi (gorev.py): BEKLE_BUTON → BEKLE_ISIK → SERIT ⇄ {DUR_GECIT, TUMSEK, SOLLAMA, KAVSAK_SAG, KAYIP} → PARK → BITTI. Görev bitince araç SERIT (şerit takibi) durumuna döner. Şerit kaybolursa KAYIP: durur, çizgi görününce devam eder.

Güvenlik: Pico 200 ms Jetson'dan komut alamazsa motorları kendisi durdurur.

## 2. Kod dosyaları

- `pico/main.py`: Pico: motorlar, direksiyon, buton, LED. Jetson'dan gelen hız ve direksiyon komutunu uygular. 0,2 sn komut gelmezse motorları durdurur.
- `jetson/ana.py`: Ana program. Kamerayı okur, bütün algılayıcıları sırayla çalıştırır, kararı Pico'ya yollar.
- `jetson/ayarlar.py`: Bütün ayarlar. Hızlar, mesafeler, renkler, süreler. Ayar yapılacak tek yer burası.
- `jetson/gorev.py`: Görev yöneticisi (durum makinesi). Hangi görevde olduğunu bilir; hız ve direksiyon kararını verir.
- `jetson/serit.py`: Şerit takibi. Beyaz çizgileri bulur, Pure Pursuit ile direksiyon açısını hesaplar.
- `jetson/nesneler.py`: Nesne algılama. Trafik ışığı, yaya ve hemzemin geçidi, tümsek, turuncu araç, kırmızı park alanı.
- `jetson/tabela.py`: Tabela tanıma. Tabelaları kayıtlı şablon resimlerle karşılaştırır.
- `jetson/kusbakisi.py`: Kuşbakışı dönüşüm. Görüntüyü yukarıdan bakıyormuş gibi düzleştirir; mesafe doğrudan cm çıkar.
- `jetson/kamera.py`: Kamera. Kamerayı açar, pozlamayı kilitler (salon ışığı renkleri bozmasın).
- `jetson/pico_baglanti.py`: Pico bağlantısı. USB seri port: S ve L komutlarını yollar, BUTON mesajını okur.
- `jetson/test_donanim.py`: Donanım testi. Kamera, Pico, buton, LED, direksiyon ve motorları sırayla dener.
- `jetson/kalibrasyon.py`: Kamera kalibrasyonu. Yere konan 4 işarete tıklayarak kuşbakışı ayarı.
- `jetson/renk_ayar.py`: Renk ayarı. Kaydırıcılarla renk aralığını bulur.
- `jetson/sablon_kaydet.py`: Tabela şablonu kaydetme. Yarışma tabelalarının fotoğrafından şablon çıkarır.
- `jetson/sentetik_test.py`: Bilgisayarda test. Yapay kamera görüntüleriyle 28 test: hepsi TAMAM demeli.
- `jetson/otonom.service`: Otomatik başlatma. Jetson açılınca programı kendiliğinden başlatır.

## 3. Görevler: araç ne görüyor, ne yapıyor?

### Buton ile başlatma (50 puan)

- Kural: Araç bilgisayar bağlanmadan, butona basınca hazır hâle gelmeli.
- Araç nasıl görüyor: Buton Pico'nun GP16 pinine bağlı. Basılınca Pico Jetson'a BUTON yazar.
- Ne yapıyor: Program Jetson açılınca kendiliğinden başlar (otonom.service). Butona basılınca trafik ışığını beklemeye geçer, LED yanar.
- Kod: pico/main.py · gorev.py → BEKLE_BUTON
- Ayarlar (ayarlar.py): —
- Nasıl denenir: test_donanim.py 4. adım: butona bas, 'BUTON TAMAM' yazmalı.

### Trafik ışığı (50 puan)

- Kural: Yeşil yandıktan sonra en geç 3 sn içinde hareket etmeli. Işık başlangıçtan 1 m ileride, sağda.
- Araç nasıl görüyor: Görüntünün sağ üst bölgesinde çok parlak, yuvarlak, renkli leke arar: kırmızı, sarı ya da yeşil.
- Ne yapıyor: Yeşili art arda 3 karede (0,1 sn) görünce kalkar. Süre araç hareket edince başlar.
- Kod: nesneler.trafik_isigi · BEKLE_ISIK
- Ayarlar (ayarlar.py): ISIK_BOLGESI, ISIK_LAMBA_V_MIN, YESIL_ONAY_KARE
- Nasıl denenir: LED'li ışıkla dene: kırmızıda beklemeli, yeşilde hemen kalkmalı.

### Şerit takibi ve bölge tamamlama (50 puan)

- Kural: Parkurdan çıkmadan, sollama yasağı olan bölgelerde şerit ihlali yapmadan bölgeyi bitirmek.
- Araç nasıl görüyor: Kuşbakışı görüntüde beyaz çizgileri kayan pencerelerle bulur. Sağ ve sol çizginin ortası şeridin ortasıdır.
- Ne yapıyor: Pure Pursuit: 45 cm ileriye bakıp oraya gidecek direksiyon açısını hesaplar. Virajda yavaşlar. Şerit kaybolursa durur (KAYIP).
- Kod: serit.py · gorev.py → SERIT, KAYIP
- Ayarlar (ayarlar.py): ILERI_BAKIS_CM, HIZ_DUZ, HIZ_VIRAJ, SERIT_KAYIP_S
- Nasıl denenir: python3 ana.py --goster: kuşbakışı pencerede kırmızı nokta şeridin ortasında olmalı.

### Yaya geçidi (50 puan)

- Kural: Geçide en fazla 30 cm kala durmalı, en az 5 sn beklemeli.
- Araç nasıl görüyor: Şeridi enine kesen beyaz çubuk deseni. Mesafe kuşbakışından doğrudan cm olarak ölçülür.
- Ne yapıyor: 60 cm'de yavaşlar, 15 cm kala durur, 5,8 sn bekler, devam eder. Geçtiği geçitte tekrar durmaz.
- Kod: nesneler.gecit_bul · DUR_GECIT
- Ayarlar (ayarlar.py): GECIT_DURMA_CM, GECIT_BEKLEME_S, GECIT_YAVASLA_CM
- Nasıl denenir: Bant ile geçit çiz. Durduğunda tampon ile geçit arasını cetvelle ölç.

### Hemzemin geçit (50 puan)

- Kural: Yaya geçidi ile aynı: en fazla 30 cm kala dur, en az 5 sn bekle.
- Araç nasıl görüyor: Rayları gösteren boydan boya çizgiler + traversler. Tek bir enine çizgi geçit sayılmaz.
- Ne yapıyor: Yaya geçidiyle aynı: 15 cm kala dur, 5,8 sn bekle.
- Kod: nesneler.gecit_bul · DUR_GECIT
- Ayarlar (ayarlar.py): GECIT_DURMA_CM, GECIT_BEKLEME_S
- Nasıl denenir: Yarışmadaki hemzemin geçit çizimini kopyala, araç durmalı.

### Hız tümseği (50 puan)

- Kural: Şeritten ve parkurdan çıkmadan geçmeli. Elle yardım = 0 puan. Tümsek 100 × 30 cm, 1 cm yüksek, sarı-siyah.
- Araç nasıl görüyor: Yerde, kendi şeridinde sarı renk bandı.
- Ne yapıyor: 50 cm kala yavaşlar. Tümseğin üstündeyken direksiyonu düz tutar, 1,5 sn sonra normale döner.
- Kod: nesneler.tumsek_bul · TUMSEK
- Ayarlar (ayarlar.py): SARI, TUMSEK_YAVASLA_CM, TUMSEK_GECIS_S
- Nasıl denenir: 1 cm'lik çıta + sarı-siyah bant ile dene.

### Araç sollama (100 puan)

- Kural: Sadece "sollama serbest" bölgesinde sollamalı. Sollanacak araç turuncu, 20 × 30 × 25 cm.
- Araç nasıl görüyor: Turuncu renkli blok ve tabanının yere değdiği noktadan mesafesi. "Sollama serbest" tabelası şablonla tanınır.
- Ne yapıyor: Tabeladan sonra araç 70 cm kala sola geçer, 1,6 sn yanından gider, sağa döner. Tabela okunamazsa 45 cm'de yine solar (turuncu araç kurala göre zaten serbest bölgede).
- Kod: nesneler.turuncu_arac · tabela.py · SOLLAMA
- Ayarlar (ayarlar.py): TURUNCU, SOLLAMA_BASLA_CM, SOLLAMA_SOLA_S, SOLLAMA_YANINDA_S, SOLLAMA_SAGA_S
- Nasıl denenir: Turuncu kutu koy. Süreleri, araç karşı şeride taşmadan geçecek şekilde ayarla.

### Çıkmaz yol (100 puan)

- Kural: Çıkmaz yola girmeden sağa dönmeli.
- Araç nasıl görüyor: "Çıkmaz yol" tabelası + sağ kenar çizgisinin kesildiği yer (kavşak ağzı).
- Ne yapıyor: Tabelayı görünce sağ çizgiyi takip etmeye başlar. Sağda yol açılınca 2,2 sn sağa döner, sonra şerit takibine döner.
- Kod: tabela.py · nesneler.sag_bosluk · KAVSAK_SAG
- Ayarlar (ayarlar.py): KAVSAK_SAG_S, KAVSAK_DIREKSIYON
- Nasıl denenir: T kavşak çiz, tabelayı koy. Araç düz gitmemeli.

### Kırmızı alana park (100 puan)

- Kural: Aracın tamamı kırmızı alanın içinde durmalı. 3 alan (kırmızı, mavi, yeşil) her turda farklı sırada.
- Araç nasıl görüyor: Yerdeki kırmızı dikdörtgen; ortasının yeri ve uç kenarının mesafesi.
- Ne yapıyor: Kırmızı alanın ortasına yönelir, uç kenara 4 cm kala durur. Kenar görünmez olursa kalan mesafeyi hızdan hesaplar. LED yanıp söner: bitti.
- Kod: nesneler.park_alani · PARK → BITTI
- Ayarlar (ayarlar.py): KIRMIZI_1, KIRMIZI_2, PARK_DURMA_PAYI_CM
- Nasıl denenir: Renklerin yerini değiştirerek 10 kez dene.

## 4. Yazılım kurulumu (adım adım)

İki bilgisayar var:

| Kart | Görevi | Dosyalar |
|---|---|---|
| **Jetson Orin Nano** | Kamerayı okur, yolu ve nesneleri görür, karar verir | `jetson/` |
| **Raspberry Pi Pico** | Motorları ve direksiyonu sürer, butonu okur | `pico/main.py` |

Jetson her karede Pico'ya `S <hız> <direksiyon>` gönderir. Kablo çıkarsa Pico 0,2 sn içinde motorları durdurur.

### Kurulum 1: Jetson'u hazırla (bir kez)

1. Windows bilgisayarda NVIDIA'nın **Jetson ISO** dosyasını (JetPack 7.2.1) indir, **Balena Etcher** ile USB belleğe yaz.
2. Jetson'u bellekten aç (Esc → Boot Manager), güncelleme sorulursa 30 sn içinde **Y**, hedef olarak **NVMe SSD** seç. (Önce donanım yazılımı 36 veya üstü olmalı.)
3. Jetson'a ekran, klavye ve **Ethernet** kablosu tak. Kullanıcı adını `otonom` yap.
4. Terminalde şunları çalıştır:

```bash
sudo apt update
sudo apt install -y python3-serial python3-numpy v4l-utils git
python3 -c "import cv2; print(cv2.__version__)"   # OpenCV JetPack ile gelir; hata verirse: sudo apt install -y python3-opencv
sudo usermod -aG dialout,video otonom   # sonra oturumu kapatıp aç
git clone https://github.com/gencbeyinlernet/otonomclaude.git
```

5. Hızı en yükseğe al: ekranın sağ üstündeki güç menüsünden en yüksek modu (**MAXN SUPER**) seç, sonra `sudo jetson_clocks` çalıştır.

### Kurulum 2: Pico'yu hazırla (bir kez)

1. Pico'nun **BOOTSEL** tuşuna basılı tutup USB'yi tak. Bilgisayarda `RPI-RP2` diski açılır.
2. micropython.org'dan **Raspberry Pi Pico** için `.uf2` dosyasını indir ve diske sürükle.
3. **Thonny**'yi aç → sağ altta "MicroPython (Raspberry Pi Pico)" seç.
4. `pico/main.py` dosyasını aç → *Farklı kaydet* → *Raspberry Pi Pico* → adı `main.py` olsun.
5. Pico'yu Jetson'a USB ile bağla. `ls /dev/ttyACM*` komutu `/dev/ttyACM0` göstermeli.

### Kurulum 3: Donanım testi (tekerler havada!)

```bash
cd ~/otonomclaude/kod/jetson
python3 test_donanim.py
```

Kamera, LED, buton, direksiyon, motorlar ve güvenlik durdurması tek tek denenir. Ters dönen bir şey varsa `pico/main.py` içindeki `SERVO_TERS`, `SOL_MOTOR_TERS` ya da `SAG_MOTOR_TERS` değerini `True` yap.

**Direksiyonu ortala:** Thonny konsolunda `P 1500` yaz. Tekerler tam düz değilse 1450, 1550 gibi değerleri dene. Bulduğun sayıyı `SERVO_ORTA_US` satırına yaz.

### Kurulum 4: Kamera kalibrasyonu (kamera yerinden oynarsa tekrarla)

1. Kameranın tam altındaki noktayı yere işaretle.
2. Oradan şu dört noktaya bant yapıştır: 20 cm sol ve 30 cm ileri, 20 cm sağ ve 30 cm ileri, 20 cm sağ ve 80 cm ileri, 20 cm sol ve 80 cm ileri.
3. Programı çalıştır: `python3 kalibrasyon.py`.
4. Dört noktaya sırayla tıkla, sonra `s` tuşuna bas. Kuşbakışı pencerede şerit çizgileri **paralel** görünmeli.

### Kurulum 5: Renk ve tabela ayarı (yarışma salonunda, deneme turunda)

```bash
python3 renk_ayar.py turuncu    # sari, kirmizi, yesil, mavi, beyaz
python3 sablon_kaydet.py yaya   # hemzemin, tumsek, sollama_serbest, cikmaz_yol, park
```

Renk ayarında çıkan sayıları `ayarlar.py` içindeki satıra yaz. Her tabeladan 2–3 şablon kaydet.

### Kurulum 6: Pistte dene

```bash
python3 ana.py --goster          # ekranda ne gördüğünü ve ne karar verdiğini gösterir
python3 ana.py --goster --kayit  # ayrıca kayit/ klasörüne görüntü ve karar yazar
```

Butona bas. Araba ışığın yeşil yanmasını bekler, sonra gider. Ekran açıkken `q` tuşu programı kapatır.

### Kurulum 7: Yarışma modu (Jetson açılınca kendisi başlasın)

```bash
sudo cp otonom.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable otonom.service
```

Yarışmadan önce **Wi-Fi kartını sök** ve **Ethernet kablosunu çıkar**. Kurallara göre araçta kablosuz bağlantı olmamalı.

## 5. Pist simülasyonu

Sitedeki Simülasyon sayfasında araç temsilî bir pistte tur atar. Durum adları, hızlar, mesafeler ve bekleme süreleri gerçek kodla (gorev.py, ayarlar.py) aynıdır. Örnek turda 9 görevin hepsi yapılır, tur yaklaşık 58 sn sürer: 600 görev puanı + (240 − 58) ≈ 782 puan. Yeni pist düğmesi geçit, tümsek, turuncu araç ve park renklerinin yerini değiştirir. Pistin şekli temsilîdir; gerçek pistte süreleri deneme turunda ayarlayın.

## 6. Sitede ne nerede?

- Parçalar: 14 parça, her biri ayrı sayfa (animasyon, nedir, ne işe yarar, nasıl takılır).
- Montaj: 12 adım, her biri ayrı sayfa; tam montaj videosu.
- Kablolama: güç hattı, Pico pin planı, ilk test.
- Yazılım kurulumu, Kodlar, Görevler, Simülasyon.
- Sunum: 29 slaytın hepsi resim olarak; PowerPoint ve PDF indirilebilir.
- Görseller: bitmiş araç, kural kutusu, parça kartları, parça fotoğrafları, montaj resimleri.
- Videolar: montaj videosu (1080p ve 720p), 12 adım videosu, 14 parça animasyonu.
- İndir: Word, PowerPoint, PDF, video, görsel, kod ZIP; bütün site tek ZIP.
