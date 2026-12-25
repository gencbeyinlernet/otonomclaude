# Araç kodları: adım adım kurulum

**Kod yazmana gerek yok.** Bütün kod hazır. Sen sadece programları kurup kodu doğru yere kopyalayacak, birkaç ayar satırını değiştireceksin.

## 0. Hangi program, hangi bilgisayarda?

| Nerede | Program | Ne için |
|---|---|---|
| Okul bilgisayarı (Windows) | **Thonny** (thonny.org, ücretsiz) | Pico'ya MicroPython ve `main.py` yüklemek |
| Okul bilgisayarı (Windows) | Tarayıcı | Siteden **Kodları indir (ZIP)** |
| Ubuntu 22.04 kurulu bir bilgisayar | **NVIDIA SDK Manager** | Jetson'a işletim sistemini (JetPack 6.2) SSD'ye yüklemek. Bir kez. |
| Jetson | **Terminal** (Ctrl + Alt + T) | Komutları çalıştırmak |
| Jetson | **Metin düzenleyici** (dosyaya çift tıkla) | `ayarlar.py` içindeki sayıları değiştirmek |

İki kart, iki ayrı kod:

| Kart | Görevi | Kod nerede durur |
|---|---|---|
| **Jetson Orin Nano** | Kamerayı okur, yolu ve nesneleri görür, karar verir | Jetson'da `~/otonomclaude/kod/jetson/` |
| **Raspberry Pi Pico** | Motorları ve direksiyonu sürer, butonu okur | Pico'nun içinde `main.py` |

Jetson her karede Pico'ya `S <hız> <direksiyon>` gönderir. Kablo çıkarsa Pico 0,2 sn içinde motorları durdurur.

**Ayar değiştirilecek tek yerler:**

- Pico: `main.py` dosyasının en üstündeki ayar satırları (`SURUCU`, `SERVO_ORTA_US`, `..._TERS`).
- Jetson: `kod/jetson/ayarlar.py` (renkler, hızlar, mesafeler).

## 1. Jetson'u hazırla (bir kez, her araç için)

1. Ubuntu 22.04 bilgisayara **NVIDIA SDK Manager**'ı kur (developer.nvidia.com/sdk-manager, ücretsiz NVIDIA hesabı ister).
2. Jetson'u kurtarma moduna al: güç kapalıyken taşıyıcı kartta **FC REC** ile **GND** pinlerini jumper ile kısa devre et, gücü ver. USB-C kablosuyla Ubuntu bilgisayara bağla.
3. SDK Manager'da Jetson Orin Nano (8 GB) ve **JetPack 6.2** seç. Hedef depolama olarak **NVMe** (SSD) seç. Kurulum bitince jumper'ı çıkar.
4. Jetson'a DisplayPort ekran, USB klavye-fare ve **Ethernet** kablosu tak (HDMI yok). Kullanıcı adını `otonom` yap.
5. Terminali aç (Ctrl + Alt + T) ve şunları sırayla yapıştır:

```bash
sudo apt update
sudo apt install -y python3-serial python3-numpy v4l-utils git
python3 -c "import cv2; print(cv2.__version__)"   # sayı yazmalı; hata verirse: sudo apt install -y python3-opencv
sudo usermod -aG dialout,video otonom             # sonra oturumu kapatıp aç
sudo systemctl disable --now ModemManager          # Pico'nun seri portuna karışmasın
git clone https://github.com/gencbeyinlernet/otonomclaude.git
```

İnternet yoksa: siteden **Kodları indir (ZIP)**, USB belleğe at, Jetson'da ev klasörüne `otonomclaude` adıyla aç.

6. Hızı en yükseğe al: ekranın sağ üstündeki güç menüsünden **MAXN SUPER** seç, sonra `sudo jetson_clocks` çalıştır.

## 2. Pico'yu hazırla (bir kez, her araç için)

1. Okul bilgisayarına **Thonny**'yi kur. Siteden **Kodları indir (ZIP)** ve klasöre çıkar.
2. Pico'nun **BOOTSEL** tuşuna basılı tutarak USB kablosunu bilgisayara tak. `RPI-RP2` adlı bir disk açılır.
3. micropython.org/download/RPI_PICO adresinden **Raspberry Pi Pico** (W olmayan) için `.uf2` dosyasını indir, `RPI-RP2` diskine sürükle. Disk kapanır, Pico yeniden başlar.
4. Thonny'yi aç. Sağ alttaki yazıya tıkla → **MicroPython (Raspberry Pi Pico)** seç. Alttaki *Shell* bölümünde `>>>` görünmeli.
5. *Dosya → Aç → Bu bilgisayar* → ZIP'ten çıkan `kod/pico/main.py` dosyasını aç.
6. En üstteki `SURUCU` satırını **araçtaki karta göre** değiştir:
   - **1. araç** (Pololu Dual VNH5019): `SURUCU = "VNH5019"`
   - **2. araç** (iki BTS7960): `SURUCU = "BTS7960"`
7. *Dosya → Farklı kaydet* → **Raspberry Pi Pico** → adı tam olarak `main.py` yaz → Tamam. Pico her açılışta bu dosyayı çalıştırır.
8. Thonny'de yeşil **Çalıştır** (F5) düğmesine bas, Shell'e `?` yaz, Enter. `DURUM surucu=VNH5019 ...` (ya da BTS7960) satırı gelmeli.
9. Thonny'yi kapat. Pico'yu micro USB ile Jetson'a bağla. Jetson terminalinde `ls /dev/ttyACM*` komutu `/dev/ttyACM0` göstermeli.

Bağlantılar (pin planı) **Kablolama** sayfasında. Pinler iki araçta aynı; yalnızca bağlandıkları kart farklı.

**Pico'yu sonradan Jetson üzerinden güncellemek istersen** (isteğe bağlı):

```bash
sudo apt install -y python3-pip
pip3 install --user mpremote
cd ~/otonomclaude/kod/pico
~/.local/bin/mpremote connect /dev/ttyACM0 cp main.py :main.py + reset
```

Bunu yaparken araç programı (`ana.py` ya da servis) kapalı olmalı.

## 3. Donanım testi (tekerler havada!)

Batarya takılı, iki şalter açık, araç bir kutunun üstünde, tekerler boşta:

```bash
cd ~/otonomclaude/kod/jetson
python3 test_donanim.py
```

Kamera, LED, buton, direksiyon, motorlar ve güvenlik durdurması tek tek denenir. Ters dönen bir şey varsa Thonny'de Pico'daki `main.py`'yi aç, `SERVO_TERS`, `SOL_MOTOR_TERS` ya da `SAG_MOTOR_TERS` değerini `True` yap, kaydet.

**Direksiyonu ortala:** Pico'yu Thonny'ye bağla, F5'e bas, Shell'e `P 1500` yaz (servo için batarya takılı olmalı). Tekerler tam düz değilse 1450, 1550 gibi değerleri dene. Bulduğun sayıyı `SERVO_ORTA_US` satırına yaz, kaydet. Her aracın sayısı farklı olabilir.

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

Renk ayarında çıkan sayıları `ayarlar.py` içindeki ilgili satıra yaz (Dosyalar → `otonomclaude/kod/jetson/ayarlar.py` → çift tıkla → değiştir → Kaydet). Her tabeladan 2–3 şablon kaydet.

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

Kapatmak için: `sudo systemctl disable --now otonom.service`.

Yarışmadan önce **Wi-Fi kartını sök**, **Ethernet kablosunu çıkar**, FlySky alıcısı takılıysa onu da sök. Kurallara göre araçta kablosuz bağlantı olmamalı.

## 8. İkinci araç

Aynı adımları tekrarla. Tek farklar: Pico'daki `SURUCU = "BTS7960"` ve her aracın kendi `SERVO_ORTA_US` sayısı, kendi kamera kalibrasyonu.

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
