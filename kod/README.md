# Araç kodları: adım adım kurulum

İki bilgisayar var:

| Kart | Görevi | Dosyalar |
|---|---|---|
| **Jetson Orin Nano** | Kamerayı okur, yolu ve nesneleri görür, karar verir | `jetson/` |
| **Raspberry Pi Pico** | Motorları ve direksiyonu sürer, butonu okur | `pico/main.py` |

Jetson her karede Pico'ya `S <hız> <direksiyon>` gönderir. Kablo çıkarsa Pico 0,2 sn içinde motorları durdurur.

## 1. Jetson'u hazırla (bir kez)

1. Başka bir bilgisayara (Ubuntu 22.04) **NVIDIA SDK Manager** kur.
2. Jetson'u kurtarma modunda USB-C ile bağla ve **JetPack 6.2**'yi NVMe SSD'ye yükle.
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

## 2. Pico'yu hazırla (bir kez)

1. Pico'nun **BOOTSEL** tuşuna basılı tutup USB'yi tak. Bilgisayarda `RPI-RP2` diski açılır.
2. micropython.org'dan **Raspberry Pi Pico** için `.uf2` dosyasını indir ve diske sürükle.
3. **Thonny**'yi aç → sağ altta "MicroPython (Raspberry Pi Pico)" seç.
4. `pico/main.py` dosyasını aç → *Farklı kaydet* → *Raspberry Pi Pico* → adı `main.py` olsun.
5. Kaydetmeden önce dosyanın başındaki `SURUCU` satırını araçtaki karta göre ayarla:
   - Pololu Dual VNH5019 takılıysa: `SURUCU = "VNH5019"`
   - İki BTS7960 kartı takılıysa: `SURUCU = "BTS7960"`

   BTS7960 bağlantısı (her motora bir kart; sinyaller seviye dönüştürücüden 5 V'a çıkar): GP2 → sol kart RPWM, GP3 → sol kart LPWM, GP4 → sol kart R_EN ve L_EN (birleştir); GP6, GP7, GP8 → sağ kart için aynısı. Kartların VCC'si Pico'nun VBUS (5 V) pinine, GND'si Pico GND'ye. R_IS ve L_IS boş kalır. Motor gücü kartın B+ / B− vidalı girişine, motor uçları M+ / M− çıkışına bağlanır.
5. Pico'yu Jetson'a USB ile bağla. `ls /dev/ttyACM*` komutu `/dev/ttyACM0` göstermeli.

## 3. Donanım testi (tekerler havada!)

```bash
cd ~/otonomclaude/kod/jetson
python3 test_donanim.py
```

Kamera, LED, buton, direksiyon, motorlar ve güvenlik durdurması tek tek denenir. Ters dönen bir şey varsa `pico/main.py` içindeki `SERVO_TERS`, `SOL_MOTOR_TERS` ya da `SAG_MOTOR_TERS` değerini `True` yap.

**Direksiyonu ortala:** Thonny konsolunda `P 1500` yaz. Tekerler tam düz değilse 1450, 1550 gibi değerleri dene. Bulduğun sayıyı `SERVO_ORTA_US` satırına yaz.

## 4. Kamera kalibrasyonu (kamera yerinden oynarsa tekrarla)

1. Kameranın tam altındaki noktayı yere işaretle.
2. Oradan şu dört noktaya bant yapıştır: 20 cm sol ve 30 cm ileri, 20 cm sağ ve 30 cm ileri, 20 cm sağ ve 80 cm ileri, 20 cm sol ve 80 cm ileri.
3. Programı çalıştır: `python3 kalibrasyon.py`.
4. Dört noktaya sırayla tıkla, sonra `s` tuşuna bas. Kuşbakışı pencerede şerit çizgileri **paralel** görünmeli.

## 5. Renk ve tabela ayarı (yarışma salonunda, deneme turunda)

```bash
python3 renk_ayar.py turuncu    # sari, kirmizi, yesil, mavi, beyaz
python3 sablon_kaydet.py yaya   # hemzemin, tumsek, sollama_serbest, cikmaz_yol, park
```

Renk ayarında çıkan sayıları `ayarlar.py` içindeki satıra yaz. Her tabeladan 2–3 şablon kaydet.

## 6. Pistte dene

```bash
python3 ana.py --goster          # ekranda ne gördüğünü ve ne karar verdiğini gösterir
python3 ana.py --goster --kayit  # ayrıca kayit/ klasörüne görüntü ve karar yazar
```

Butona bas. Araba ışığın yeşil yanmasını bekler, sonra gider. Ekran açıkken `q` tuşu programı kapatır.

## 7. Yarışma modu (Jetson açılınca kendisi başlasın)

```bash
sudo cp otonom.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable otonom.service
```

Yarışmadan önce **Wi-Fi kartını sök** ve **Ethernet kablosunu çıkar**. Kurallara göre araçta kablosuz bağlantı olmamalı.

## Pistteki görevler: kod ne yapıyor?

| Görev | Nasıl görüyor | Ne yapıyor | Dosya |
|---|---|---|---|
| Buton | Pico GP16 | Butona basılınca başlar | `pico/main.py` |
| Trafik ışığı | Sağ üstte parlak ve yuvarlak yeşil leke | 3 karede yeşil görünce kalkar (0,1 sn) | `nesneler.trafik_isigi` |
| Şerit takibi | Kuşbakışı görüntüde beyaz çizgiler | Pure Pursuit ile 45 cm ileriye bakarak döner | `serit.py` |
| Yaya geçidi / hemzemin | Şeridi kesen beyaz desen, mesafe cm olarak | 15 cm kala durur, 5,8 sn bekler | `nesneler.gecit_bul` |
| Hız tümseği | Yerde sarı-siyah bant | Yavaşlar, direksiyonu düz tutar | `nesneler.tumsek_bul` |
| Sollama | "Sollama serbest" tabelası + turuncu araç | Tabeladan sonra 70 cm kala sola geçer, aracı geçer, sağa döner | `nesneler.turuncu_arac` |
| Çıkmaz yol | Tabela ve sağ çizgide açıklık | İlk sağ açılışta sağa döner | `tabela.py`, `nesneler.sag_bosluk` |
| Park | Yerde kırmızı alan | Ortasına yönelir, uç kenara 4 cm kala durur | `nesneler.park_alani` |
| Güvenlik | Şerit kaybolursa | Durur, çizgi görününce devam eder | `gorev.py` |

Bütün sayılar `ayarlar.py` dosyasında. Kodu bilgisayarda denemek için `python3 sentetik_test.py` çalıştır. 28 testin hepsi "TAMAM" demeli.
