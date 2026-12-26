# Araç kodları: adım adım kurulum

**Kod yazmana gerek yok.** Bütün kod hazır. Sen sadece programları kurup kodu doğru yere kopyalayacak, birkaç ayar satırını değiştireceksin.

## 0. Hangi program, hangi bilgisayarda?

| Nerede | Program | Ne için |
|---|---|---|
| Okul bilgisayarı (Windows) | **Thonny** (thonny.org, ücretsiz) | Pico'ya MicroPython ve `main.py` yüklemek |
| Okul bilgisayarı (Windows) | Tarayıcı | Siteden **Kodları indir (ZIP)** |
| Okul bilgisayarı (Windows) | **Balena Etcher** (etcher.balena.io, ücretsiz) | Jetson kurulum dosyasını (Jetson ISO) USB belleğe yazmak. Bir kez. |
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

Kaynak: NVIDIA Jetson Orin Nano Developer Kit kullanıcı rehberi (Quick Start). Adımların resimli hali sitede **Kılavuz → Bölüm 3**.

1. Wi-Fi kartını çıkar, SSD'yi alttaki uzun (2280) M.2 Key M yuvasına tak.
2. DisplayPort ekran ve USB klavye tak (HDMI yok). 19 V adaptörü tak. NVIDIA logosunda **Esc**'e bas ve üstteki donanım yazılımı sürümüne bak.
   - **36 veya üstü:** 3. adıma geç.
   - **36'dan küçük:** önce JetPack 5.1.3 SD kart imajıyla (JP513-orin-nano-sd-card-image_b29.zip) güncelle: Kılavuz → Bölüm 3'teki komutlar.
3. Windows bilgisayarda NVIDIA'nın JetPack sayfasından en güncel **Jetson ISO** dosyasını indir (yazılırken JetPack 7.2.1). **Balena Etcher** ile 16 GB+ USB belleğe yaz.
4. Belleği Jetson'a tak, aç. NVIDIA logosunda **Esc → Boot Manager → USB bellek**. Güncelleme sorulursa **30 sn içinde Y** bas. Menüde **Install Jetson ISO**, hedef olarak **NVMe SSD** seç.
5. İlk açılışta kullanıcı adını `otonom` yap, **Ethernet** kablosunu tak.
6. Terminali aç (Ctrl + Alt + T) ve şunları sırayla yapıştır:

```bash
sudo apt update
sudo apt install -y python3-serial python3-numpy python3-opencv v4l-utils git pipx
python3 -c "import cv2, serial, numpy; print(cv2.__version__)"   # sayı yazmalı
sudo usermod -aG dialout,video otonom             # sonra oturumu kapatıp aç
sudo systemctl disable --now ModemManager          # Pico'nun seri portuna karışmasın
git clone https://github.com/gencbeyinlernet/otonomclaude.git
```

İnternet yoksa: siteden **Kodları indir (ZIP)**, USB belleğe at, Jetson'da ev klasörüne `otonomclaude` adıyla aç.

7. Hızı en yükseğe al: ekranın üst çubuğundaki güç modu yazısına tıkla → **Power Mode → MAXN SUPER**. Kontrol: `sudo /usr/sbin/nvpmodel -q`.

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
pipx install mpremote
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

## 9. Kumanda ile sürüş (yalnız antrenman)

FlySky FS-i6X kumanda + FS-iA6B alıcı. Ayrıntılı resimli adımlar: **Kılavuz → Bölüm 13**.

| Alıcı (iBUS SERVO çıkışı) | Nereye |
|---|---|
| − | Pico GND |
| + | Pico VBUS (pin 40, 5 V) |
| S (sinyal) | Seviye dönüştürücü HV1 → LV1 → **Pico GP1 (pin 2)** |

- Kumandada: RX setup → Output mode → Serial: **i-BUS**. Aux channels → Channel 5 = **SwA**. Failsafe → Channel 5 = SwA yukarı.
- **SwA aşağı:** araç kumandayla sürülür, Jetson komutları yok sayılır. Sağ çubuk ileri-geri = hız (CH2), sağa-sola = direksiyon (CH1).
- **SwA yukarı ya da sinyal 0,1 sn kesilirse:** motorlar durur, direksiyon ortalanır.
- Hız sınırı `main.py` içinde `KUMANDA_MAKS_HIZ = 50`.
- Kontrol: Thonny Shell'de `?` yaz → `kumanda=var` ve CH1, CH2, CH5 değerleri (1000–2000).
- Alıcı takılı değilse kod normal çalışır. **Yarışta alıcıyı sök** (kablosuz yasak).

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
