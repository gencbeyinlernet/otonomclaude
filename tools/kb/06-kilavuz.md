# Adım adım kurulum kılavuzu (14 bölüm)
Sitede: kilavuz.html. Bölümler bu sırayla yapılır.

## Bölüm 1: Hazırlık: parçaları tanı ve ayır

Masayı hazırla, her parçayı bul, iki araca ayır. Süre: 45 dk.

Aletler: Multimetre, Küçük yıldız ve düz tornavida, Şasi kutusundan çıkan alyen anahtarları, Yan keski, Kablo soyucu (yoksa dikkatle maket bıçağı), Maskeleme bandı + kalem (etiket için).

### 1.1 İki kutu hazırla
- Birine "1. araç · Pololu", diğerine "2. araç · BTS7960" yaz.
- Aşağıdaki tabloya göre parçaları kutulara koy. Yedekleri üçüncü bir kutuya koy.
- Her parçayı aşağıdaki 'Bu bölümde gerekenler' kartlarıyla karşılaştır. Emin olamazsan karttaki 'Gerçek fotoğraf' bağlantısına bas: satıcının sayfasında gerçek fotoğrafı var.

| Parça | 1. araç | 2. araç | Yedek |
|---|---|---|---||
| Hiwonder şasi | 1 | 1 | — |
| Jetson kiti (19 V adaptörlü) | 1 | 1 | — |
| NVMe SSD | 1 | 1 | — |
| Arducam kamera | 1 | 1 | — |
| JGB37 motor (enkodersiz) | 2 | 2 | 2 |
| Raspberry Pi Pico | 1 | 1 | 1 |
| Pololu Dual VNH5019 | 1 | — | — |
| BTS7960 | — | 2 | 1 |
| Seviye dönüştürücü | 1 (yalnız kumanda için) | 2 | 2 |
| Li-Po 2200 mAh | 1 | 1 | 1 |
| Tinylab 4200 mAh (deneme) | 1 | 1 | — |
| UBEC | 1 | 1 | — |
| XT60 Y kablo | 2 | 3 | 1 |
| KCD1 şalter | 2 | 2 | 2 |
| Sigorta yuvası | 2 | 2 | 2 |
| 15 A sigorta | 1 | 1 | 4 |
| 4 A sigorta | 1 | 1 | 3 |
| DC fiş (5,5 × 2,5) | 1 | 1 | 2 |
| Başlat butonu | 1 | 1 | 2 |
| Yeşil LED + 330 Ω | 1 | 1 | — |
| Micro USB kablo | 1 | 1 | 1 |

### 1.2 Bataryaları güvene al
- Bütün bataryaları LiPo çantasına koy. Montaj bitene kadar çantada kalsın.
- Multimetreyi DC voltaja (V⎓, 20 V kademesi) al. Kırmızı probu XT60'ın + ucuna, siyahı − ucuna değdir.
- Okunan değer 11,1–12,6 V arası olmalı. 9 V'un altındaysa o bataryayı kullanma.

Dikkat: Şişmiş, ezik ya da kokan bataryayı kullanma. Li-Po'yu gözetimsiz şarj etme; şarjı çantanın içinde yap.

### 1.3 Multimetreyi tanı (bütün kılavuzda kullanacaksın)
- V⎓ (DC volt): batarya ve çıkış voltajı ölçmek için.
- Bip (süreklilik, ses simgesi): iki nokta birbirine bağlı mı? Bağlıysa öter. Kısa devre aramak için.
- Bip modunu dene: iki probu birbirine değdir, ötmeli.

### 1.4 Atölye kuralları
- Çalışma sırasında batarya hiçbir kabloya takılı olmasın; yalnızca ölçüm ve testte tak.
- Kurşunlu lehim (63/37) kullanıyorsun: lehimden sonra ellerini yıka, masada yemek yeme, odayı havalandır.
- Her bağlantıdan sonra makaron geçir, çıplak metal kalmasın.

Kontrol listesi: Bütün parçalar sayıldı, iki kutuya ayrıldı. · Bataryaların voltajı ölçüldü, hepsi 11,1 V'un üstünde. · Multimetrenin bip modu çalışıyor.

## Bölüm 2: Lehim işleri (masa başında)

Pinleri, klemensleri ve güç kablolarını araç dışında, masada hazırla. Süre: 3–4 saat.

Aletler: Havya (lehim seti), Tassol 63/37 1 mm lehim teli, RMA-223 flux, Makaron (52'li XT60 setinde var) + çakmak ya da sıcak hava, İzopropil alkol + kulak çubuğu (flux temizliği), Breadboard (varsa, pin başlığını düz lehimlemek için), Multimetre, Yan keski, Kablo soyucu.

### 2.1 Havyayı hazırla
- Havyayı 330–350 °C'ye ayarla. XT60 ve kalın kablo için 380 °C'ye çıkar.
- Ucu ısınınca biraz lehim eritip ucu parlat (kalayla). Nemli süngerde sık sık sil.
- İyi lehim parlak ve koni şeklindedir. Top gibi ya da mat görünüyorsa yeniden ısıt, biraz flux sür.

Dikkat: Havyayı her zaman standına koy. Ucu 300 °C'nin üstündedir.

### 2.2 Pico'ya pin başlıkları (her Pico için)
- 40'lık erkek pin başlığını pense ile 20 + 20 olarak ikiye kır.
- Breadboard varsa: iki başlığı breadboard'a, aralarında Pico genişliği kadar boşluk bırakarak tak. Pico'yu üstüne, yazılar yukarıda olacak şekilde oturt. Böylece pinler düz kalır.
- Önce iki köşe pini lehimle, düz duruyor mu bak. Sonra kalan pinleri lehimle.
- Komşu pinler arasında lehim köprüsü olmamalı. Şüphelendiğin iki komşu pini multimetrenin bip moduyla dene: ötmemeli (GND pinleri hariç).

### 2.3 Pololu'yu hazırla (yalnız 1. araç)
- Kartla gelen 3 adet 2'li vidalı klemensi (5 mm) kartın üzerinde VIN · GND, M1A · M1B ve M2A · M2B yazan büyük deliklere tak. Kablo giren ağızlar kartın dışına baksın. Alttan lehimle; bol lehim kullan, bu hatlardan yüksek akım geçer.
- Kartın sol kenarındaki 13 küçük delik kontrol pinleridir (M1INA, M1INB, M1PWM, M2INA, M2INB, M2PWM, VDD, GND ve diğerleri). Kartla gelen 40'lık erkek pin şeridinden 13'lük bir parça kır ve bu deliklere lehimle.
- Arduino'ya takılan uzun dişi başlıklara ve küçük köprü parçasına (shorting block) gerek yok; kullanma.

Dikkat: Pin adlarını kartın üzerindeki yazıdan oku. Bu kılavuzdaki şemalar ölçekli değildir.

### 2.4 Seviye dönüştürücülere pin başlığı (3 tane)
- Her dönüştürücünün iki kenarına 6'lık düz pin başlığı lehimle.
- Ayırma: 2 tanesi 2. araç (BTS7960) için, 1 tanesi kumanda alıcısı için (1. araç).

### 2.5 Ana güç kablosunu yap (her araç için 1)
- Gereken: 1 XT60 giriş fişi, 1 XT60 çıkış fişi, 1 sigorta yuvası, 1 KCD1 şalter, ≈40 cm kırmızı ve ≈25 cm siyah 16 AWG kablo, makaron.
- Giriş fişi bataryanın fişine takılan eşi olmalı. Çıkış fişi bataryanın fişiyle aynı tip olmalı; böylece XT60 Y kablosu bataryaya takılır gibi buraya takılır.
- XT60'ın gövdesinde + ve − yazar. Kırmızı her zaman +, siyah her zaman −.
- Kırmızı hat: giriş fişi + → sigorta yuvasının bir teli → sigorta yuvasının diğer teli → şalterin giriş ayağı → şalterin çıkış ayağı → çıkış fişi +.
- Siyah hat: giriş fişi − → doğrudan çıkış fişi −.
- Şalterin hangi ayakları kullanacağını multimetreyle bul: şalter açıkken (ON) bip öten iki ayak giriş ve çıkıştır. Üçüncü ayak varsa ışık içindir; istersen siyah hatta bağla, istemezsen boş bırak.
- Her lehimden önce makaronu kabloya geçir. Lehimden sonra makaronu bağlantının üstüne çek ve ısıt.
- 15 A sigortayı yuvaya tak.

Dikkat: XT60 lehiminde iki ucun lehimi birbirine değmemeli. Lehim bitince + ile − arasında bip ötmemeli.

### 2.6 Kol kablolarını yap
- Her kolun giriş fişi, XT60 Y'nin çıkışına takılan eş olmalı (bataryanın fişine takılan tiple aynı).
- Motor kolu, 1. araç: kırmızı → KCD1 motor kesme şalteri → Pololu VIN klemensine gidecek uç. Siyah → Pololu GND klemensine gidecek uç.
- Motor kolu, 2. araç: kırmızı → KCD1 → yeni bir XT60 çıkış fişi (+); siyah → aynı fişin −'si. Bu fişe üçüncü XT60 Y takılır; Y'nin iki çıkışından iki BTS7960'a kısa birer kablo yaparsın (+ → B+, − → B−).
- Jetson kolu: kırmızı → 4 A sigorta yuvası → DC fişin iç ucu (+). Siyah → DC fişin dış ucu (−).
- UBEC kolu: UBEC'in giriş kablosunu (kırmızı +, siyah −) bir XT60 fişe lehimle.

Dikkat: DC fişi bitince kontrol et: kırmızı kablo ile fişin ortasındaki delik arasında bip ötmeli. Fişi kutudaki 19 V adaptörün fişiyle yan yana koy: aynı boyda olmalı.

### 2.7 Buton, LED ve küçük kablolar
- Butonun iki ayağına birer ≈20 cm kablo lehimle, uçlarına dişi jumper ucu bağla (dişi-dişi jumper'ı ortadan kesip kullanabilirsin).
- LED: uzun bacağa 330 Ω direncin bir ucunu lehimle, direncin diğer ucuna kablo. Kısa bacağa ayrı bir kablo. Makaronla yalıt.
- 2. araç için: her BTS7960'ta R_EN ve L_EN aynı sinyali alır. İki dişi jumper'ın erkek tarafını kes, ikisini tek kabloya lehimle, makaronla. Böylece bir ucu dönüştürücüye, iki ucu R_EN ve L_EN'e gider. Her kart için bir tane yap.

### 2.8 Tinylab bataryanın fişine bak
- Fişi XT60 ise bir şey yapma.
- Değilse XT60 lehimlemen gerekir. Kabloları tek tek kes: önce kırmızıyı kes, lehimle, makaronla; sonra siyahı. İki kabloyu aynı anda kesersen keski kısa devre yapar.

Dikkat: Bu iş tehlikelidir. Emin değilsen deneyimli birine yaptır.

Kontrol listesi: Pico'ların pinleri düz, köprü yok. · Pololu'nun klemensleri ve pinleri lehimli. · Ana güç kablosu: şalter kapalıyken giriş + ile çıkış + arasında bip yok, açıkken var. · Hiçbir kabloda + ile − arasında bip yok. · DC fişin ortası +: kırmızı kabloyla bip ötüyor. · Bütün lehimler makaronlu.

## Bölüm 3: Jetson kurulumu (masa başında)

Wi-Fi kartını çıkar, SSD'yi tak, NVIDIA'nın resmi yoluyla (JetPack 7.2.1, Jetson ISO) işletim sistemini SSD'ye kur. Süre: 2–3 saat (indirme dahil).

Aletler: Küçük yıldız tornavida, DisplayPort ekran (ya da DP–HDMI adaptör; Jetson'da HDMI yok), USB klavye ve fare, 16 GB veya büyük USB bellek (içi silinir), Ethernet kablosu, Windows bilgisayar (indirme için), 128 GB microSD (yalnız eski donanım yazılımı çıkarsa).

### 3.1 Wi-Fi kartını çıkar
- Jetson'un fişi takılı olmasın. Statik elektrik için önce metal bir yüzeye dokun.
- Jetson modülü (soğutuculu kart) taşıyıcı karta iki vidayla tutturulmuştur. Bu iki vidayı sök. Modül eğik şekilde hafifçe kalkar; dışarı doğru kaydırarak çıkar.
- Altındaki küçük M.2 Key E yuvasında Wi-Fi kartı vardır. Üzerindeki iki ince anten kablosunu tırnağınla dikkatle yukarı çekerek çıkar, vidasını sök, kartı çıkar.
- Anten kablolarını bantla kenara sabitle. Wi-Fi kartını zarfa koy; yarışta hakem sorarsa gösterirsin.
- Modülü aynı eğikle yuvasına sok, aşağı bastır, iki vidasını tak.

Dikkat: Kural: araçta kablosuz bağlantı olmayacak. Kartı şimdi çıkarırsan unutmazsın. İnternet için Ethernet kablosu kullan.

### 3.2 SSD'yi tak
- Taşıyıcı kartı çevir. Altta iki M.2 Key M yuvası vardır: uzun olan 2280 boy (PCIe ×4), kısa olan 2230 boy. SSD'miz 2280 boydur: uzun yuvaya tak.
- SSD'yi yaklaşık 30° eğikle yuvaya sok, düz bastır, vidayla sabitle.

Dikkat: Zorlamadan girmiyorsa yanlış yuvadasın. Wi-Fi yuvası (Key E) farklı dişlidir; SSD oraya girmez.

### 3.3 Portları tanı
- Bundan sonra şu portları kullanacaksın (NVIDIA'nın resmi parça listesi):

| Port | Ne için |
|---|---||
| DC girişi 5,5 × 2,5 mm | Güç. Masada kutudaki 19 V adaptör, araçta batarya kolu |
| DisplayPort | Ekran (tek görüntü çıkışı; HDMI yok, USB-C'den görüntü yok) |
| USB-A ×4 | Klavye, fare, USB bellek; araçta kamera ve Pico |
| USB-C | Yalnız veri: dizüstü bağlantısı (192.168.55.1) |
| Ethernet | İnternet (kurulum ve güncelleme) |
| Yeşil LED (USB-C yanında) | Güç gelince yanar |
| microSD yuvası | Modülün altında |

### 3.4 Donanım yazılımı sürümünü kontrol et
- Ekranı DisplayPort'a, klavyeyi USB'ye tak. 19 V adaptörü tak; Jetson kendiliğinden açılır.
- NVIDIA logosu görünür görünmez Esc tuşuna tekrar tekrar bas. Ayar menüsü açılır; üst satırda sürüm yazar.
- Sürüm 36 veya üstü (ör. 36.4.3) ise: bir sonraki adımı ATLA, "Kurulum belleğini hazırla" adımına geç.
- Sürüm 36'dan küçük (ör. 35.x) ise: önce bir sonraki adımı yap.

Dikkat: Bu kontrolü atlama: donanım yazılımı eskiyse kurulum yarıda kalır.

### 3.5 Yalnız sürüm 36'dan küçükse: donanım yazılımını güncelle
- Windows bilgisayarda NVIDIA'nın JetPack 5.1.3 sayfasından Orin Nano SD kart imajını indir. Dosya adı JP513-orin-nano-sd-card-image_b29.zip olmalı.
- Balena Etcher ile microSD'ye yaz, kartı modülün altındaki yuvaya tak, Jetson'u aç, ilk kurulum ekranını bitir, Ethernet'i tak.
- Terminalde (Ctrl + Alt + T) güncellemenin sıraya alındığını kontrol et, sonra yeniden başlat. Açılışta ilerleme çubuğu görünür; bekle.
- Yeniden açılınca QSPI güncelleyicisini kur ve tekrar yeniden başlat. Bitince Jetson'u kapat, microSD'yi çıkar.

```bash
sudo systemctl status nv-l4t-bootloader-config
sudo reboot
# yeniden açıldıktan sonra:
sudo nvbootctrl dump-slots-info
sudo apt update
sudo apt install nvidia-l4t-jetson-orin-nano-qspi-updater
sudo reboot
```

Dikkat: Güncelleme sırasında gücü asla kesme. Birkaç kez kendiliğinden yeniden başlayabilir; bu normaldir.

### 3.6 Kurulum belleğini hazırla (Windows bilgisayarda)
- NVIDIA'nın JetPack indirme sayfasından (developer.nvidia.com/embedded/jetpack) en güncel "Jetson ISO" dosyasını indir. Bu kılavuz yazılırken sürüm JetPack 7.2.1 (r39.2.1).
- Balena Etcher'ı kur (etcher.balena.io). Etcher'da ISO dosyasını seç, hedef olarak USB belleği seç, "Flash" de.

Dikkat: ISO dosyasını belleğe kopyalayıp yapıştırmak işe yaramaz; mutlaka Etcher ile yaz. ISO'yu microSD'ye yazma: JetPack 7.2'den itibaren SD kart imajı yok.

### 3.7 JetPack'i SSD'ye kur
- Jetson kapalıyken: SSD takılı, ekran, klavye, fare ve USB bellek takılı olsun. 19 V adaptörü tak.
- NVIDIA logosu görününce Esc'e bas → ok tuşlarıyla Boot Manager → Enter → USB belleği seç → Enter.
- Donanım yazılımı güncellemesi sorulursa 30 saniye içinde Y tuşuna bas. Güncelleme iki tur sürer, arada yeniden başlayabilir; bekle.
- Menüde "Install Jetson ISO r39.2.1" seç. Hedef disk olarak NVMe SSD'yi seç (microSD'yi değil), onayla.
- Kurulum bitince yeniden başlat; isterse USB belleği çıkar.

Dikkat: En sık yapılan hata: Y sorusunu kaçırmak. Kaçırırsan kurulum sonra hata verir; baştan başla ve Y'ye bas. Seçtiğin diskin içi tamamen silinir.

### 3.8 İlk açılış
- Lisansı kabul et. Dil, klavye (Türkçe Q), saat dilimi (İstanbul) seç.
- Ethernet kablosunu okulun ağına tak. Kullanıcı adı: otonom. Bilgisayar adı: arac1 (2. araçta arac2). Şifreyi bir yere yaz.
- Masaüstü gelince kurulum bitti.

### 3.9 Gerekli programları kur
- Terminali aç: Ctrl + Alt + T. Aşağıdaki satırları sırayla kopyala, yapıştır, Enter'a bas. Şifre sorarsa yaz (yazarken görünmez).

```bash
sudo apt update
sudo apt install -y python3-serial python3-numpy python3-opencv v4l-utils git pipx
python3 -c "import cv2, serial, numpy; print(cv2.__version__)"
sudo usermod -aG dialout,video otonom
sudo systemctl disable --now ModemManager
cd ~ && git clone https://github.com/gencbeyinlernet/otonomclaude.git
```

Dikkat: 3. satır bir sürüm numarası yazmalı (ör. 4.x). 4. satırdan sonra oturumu kapatıp yeniden aç; yoksa Pico'ya erişim izni gelmez.

### 3.10 Hızı en yükseğe al
- Ekranın üst çubuğundaki güç modu yazısına tıkla → Power Mode → MAXN SUPER.
- Terminalden kontrol: aşağıdaki komut seçili modu yazar.

```bash
sudo /usr/sbin/nvpmodel -q
```

Dikkat: Varsayılan mod genelde 25 W'tır. MAXN SUPER'de fan daha çok çalışır; fanın önünü kapatma.

Kontrol listesi: Wi-Fi kartı çıkarıldı, zarfta. · SSD uzun (2280) yuvada ve vidalı. · Donanım yazılımı sürümü 36 veya üstü. · Jetson SSD'den açılıyor, masaüstü geliyor. · python3 -c "import cv2, serial, numpy" hata vermiyor. · ~/otonomclaude/kod/jetson klasörü var. · nvpmodel -q MAXN SUPER yazıyor.

## Bölüm 4: Uzaktan bağlantı ve kod yükleme

Dizüstünden kablo ile Jetson'a bağlan, kodu düzenle, güncelle. Süre: 30 dk.

Aletler: Dizüstü bilgisayar (Windows), USB-C kablo (veri destekli), Visual Studio Code (ücretsiz).

### 4.1 USB-C kablo ile bağlan (kablosuz değil)
- Jetson açıkken USB-C portunu dizüstüne bağla. Dizüstünde yeni bir kablolu ağ bağlantısı belirir.
- Windows'ta PowerShell'i aç ve yaz:

```bash
ssh otonom@192.168.55.1
```

Dikkat: İlk bağlantıda 'yes' yaz, sonra Jetson şifreni gir. Bu bağlantı USB kablosu üzerindendir; kablosuz değildir.

### 4.2 Kodu Visual Studio Code ile düzenle
- Dizüstüne Visual Studio Code'u kur (code.visualstudio.com).
- Sol menüden Eklentiler → 'Remote - SSH' eklentisini kur.
- F1 → 'Remote-SSH: Connect to Host' → otonom@192.168.55.1 → şifre.
- Dosya → Klasör aç → /home/otonom/otonomclaude/kod/jetson.
- Ayar değiştireceğin tek dosya ayarlar.py. Değiştir, Ctrl + S ile kaydet. Kod Jetson'un içine kaydedilir.
- Alttaki Terminal (Ctrl + ö) Jetson'da çalışır: python3 test_donanim.py gibi komutları buraya yazarsın.

### 4.3 Kodu güncelle (sitede yeni sürüm olunca)
- Jetson'a Ethernet takılıyken:

```bash
cd ~/otonomclaude && git pull
```

Dikkat: Kendi değiştirdiğin ayarlar.py ile çakışırsa git hata verir. Önce ayarlarını bir kenara not al: cp kod/jetson/ayarlar.py ~/ayarlar_yedek.py

### 4.4 Pico'yu Jetson'dan güncelle (Thonny'siz)
- Bir kez kur:

```bash
pipx install mpremote
cd ~/otonomclaude/kod/pico
~/.local/bin/mpremote connect /dev/ttyACM0 cp main.py :main.py + reset
```

Dikkat: Önce Pico'daki main.py'nin SURUCU satırını araca göre düzenle. Bu sırada araç programı (ana.py ya da servis) kapalı olmalı.

### 4.5 Pencereleri görmek
- ana.py --goster ve kalibrasyon.py pencere açar. Bunlar için Jetson'a ekran tak.
- Ekransız denemede --kayit kullan; görüntüler kayit/ klasörüne yazılır, sonra VS Code'da açıp bakarsın.

Kontrol listesi: ssh otonom@192.168.55.1 çalışıyor. · VS Code ile ayarlar.py açılıp kaydedilebiliyor. · git pull çalışıyor (Ethernet ile).

## Bölüm 5: Pico'yu programla (okul bilgisayarında)

MicroPython'u yükle, main.py'yi araca göre ayarla ve Pico'ya kaydet. Süre: 30 dk.

Aletler: Windows bilgisayar, Thonny (thonny.org, ücretsiz), Micro USB kablo (veri destekli).

### 5.1 MicroPython'u yükle
- Pico'nun beyaz BOOTSEL tuşuna basılı tut, USB kablosunu bilgisayara tak, tuşu bırak. Bilgisayarda RPI-RP2 adlı bir disk açılır.
- micropython.org/download/RPI_PICO adresinden en son .uf2 dosyasını indir (W olmayan Raspberry Pi Pico için).
- Dosyayı RPI-RP2 diskine sürükle. Disk kendiliğinden kapanır; Pico hazır.
- Aşağıda önce Raspberry Pi'nin resmi pin şeması, sonra aracın kullandığı pinler (renkli) var.

### 5.2 main.py'yi aç ve ayarla
- Siteden İndir → Kodları indir (ZIP). Klasöre çıkar.
- Thonny'yi aç. Sağ alttaki yazıya tıkla → 'MicroPython (Raspberry Pi Pico)'. Alttaki Shell'de >>> görünmeli.
- Dosya → Aç → Bu bilgisayar → kod/pico/main.py.
- En üstteki ayar satırını araca göre değiştir:

| Araç | Yazılacak satır |
|---|---||
| 1. araç (Pololu) | SURUCU = "VNH5019" |
| 2. araç (BTS7960) | SURUCU = "BTS7960" |

### 5.3 Pico'ya kaydet ve dene
- Dosya → Farklı kaydet → Raspberry Pi Pico → adı tam olarak main.py → Tamam.
- Yeşil Çalıştır düğmesine (F5) bas. Shell'e ? yaz, Enter.
- DURUM surucu=VNH5019 ... (ya da BTS7960) satırı gelmeli. Kumanda takılı değilse kumanda=yok yazar; bu normal.
- Thonny'yi kapat, kabloyu çıkar. Pico'yu etiketle: '1. araç' ya da '2. araç'.

Dikkat: Pico'yu araca takmadan önce bu testi yap. Sorun burada çıkarsa kablolama sorunu değildir.

Kontrol listesi: Thonny'de ? komutu DURUM satırı veriyor. · Pico'daki SURUCU araçtaki karta uygun. · Pico etiketlendi.

## Bölüm 6: Şasi: motorları değiştir

Şasiyi aç, ölç, enkoderli motorları çıkar, enkodersiz JGB37'leri tak. Süre: 1–2 saat.

Aletler: Multimetre, Küçük yıldız ve düz tornavida, Şasi kutusundan çıkan alyen anahtarları, Yan keski, Kablo soyucu (yoksa dikkatle maket bıçağı), Maskeleme bandı + kalem (etiket için), Havya ve lehim.

### 6.1 Ölç
- Teker dış yüzleri arasındaki genişliği, uzunluğu ve yüksekliği ölç, not al.
- Kural: araç 20 × 30 cm kutuya sığmalı, yükseklik en fazla 25 cm, teker çapı en fazla 10 cm.

Dikkat: Genişlik 20 cm'yi aşıyorsa durma noktası: montaja geçmeden önce çözüm bul (dar teker ya da kısa motor braketi).

### 6.2 Üst plakayı sök
- Üst plakayı tutan vidaları sök, plakayı kaldır. Vidaları ayrı bir kaba koy.

### 6.3 Enkoderli motorları çıkar
- Arka tekerin vidasını gevşet, tekeri milden çek.
- Motoru brakete tutan vidaları sök, motoru çıkar.
- Kural: kameradan başka sensör yok. Enkoder de sensördür; bu motorlar kullanılmaz.

### 6.4 JGB37 motorları tak
- Motorun etiketinde 12 V ve 320 RPM (ya da sipariş ettiğin değer) yazdığını kontrol et.
- Motor uçlarına ≈25 cm kırmızı ve siyah kablo lehimle. Motorun gövdesinde + işareti varsa kırmızıyı oraya; yoksa önemli değil, yön yazılımdan düzeltilir.
- Motoru eski motorun yerine aynı vidalarla tak, tekeri D kesitli mile oturt, vidasını sık.
- Kabloların ucuna maskeleme bandıyla 'SOL' ve 'SAĞ' yaz (araca arkadan bakarken sol/sağ).

### 6.5 Tekerleri dene
- Elinle çevir: teker sürtmeden dönmeli. Ön tekerleri sağa sola çevir: servo kolu takılmadan rahat hareket etmeli.

Kontrol listesi: Ölçüler not edildi, 20 × 30 × 25 cm içinde. · İki JGB37 takılı, tekerler sağlam. · Motor kabloları SOL / SAĞ etiketli.

## Bölüm 7: Güç hattını şasiye yerleştir

Bataryayı, ana kabloyu ve XT60 Y'leri yerleştir; her kolun voltajını ölç. Süre: 1 saat.

Aletler: Multimetre, Cırt cırt bant, Kablo bağı.

### 7.1 Bataryayı yerleştir
- Bataryayı alt katın ortasına koy, cırt cırt bantla sabitle. XT60 fişi kolay sökülecek yöne baksın.
- 2200 ve 4200 mAh'ı ayrı ayrı yerleştirip dene: hangisi rahat sığıyor, not al.
- Şimdilik bataryayı takma.

### 7.2 Ana kabloyu ve Y'leri yerleştir
- Ana kabloyu bataryanın yanına koy. Şalteri şimdilik geçici olarak bantla; kontrol paneli 11. bölümde.
- Ana kablonun çıkışına 1. XT60 Y'yi tak. Y'nin bir çıkışına 2. XT60 Y'yi tak. Böylece 3 boş çıkış olur: motor, Jetson, UBEC.

### 7.3 Voltajı ölç (cihazlar takılı değilken)
- Ana şalter kapalı. Bataryayı tak.
- Ana şalteri aç. Multimetreyle her boş Y çıkışını ölç: 11,1–12,6 V görmelisin. − işareti görürsen probları ters tutmuşsundur.
- Ana şalteri kapat: hiçbir çıkışta voltaj olmamalı.
- Bataryayı çıkar.

Dikkat: Voltaj yoksa sigortayı kontrol et. Sigorta yandıysa (ortasındaki tel kopuk) bir yerde kısa devre vardır: yenisini takmadan önce bul.

Kontrol listesi: Batarya sabit. · Üç kolda da 11–12,6 V var, şalter kapalıyken 0 V. · Batarya çıkarıldı.

## Bölüm 8: Motor sürücüyü bağla

1. araçta Pololu, 2. araçta iki BTS7960: güç, motor ve sinyal kabloları. Süre: 1–2 saat.

Aletler: Küçük düz tornavida (klemens vidası), Dişi-dişi jumper kablolar, Aralayıcı (M3) ve vida.

### 8.1 1. araç: Pololu'yu yerleştir ve güç bağla
- Pololu'yu alt kata, motorlara yakın, aralayıcılarla sabitle. Karta metal değmesin.
- Motor kolu kablosu: kırmızı → VIN, siyah → GND klemensi. Vidayı sık, kabloyu çekip dene.
- Sol motor → M1A ve M1B. Sağ motor → M2A ve M2B.

### 8.2 1. araç: Pico → Pololu sinyal kabloları
- Dişi-dişi jumper ile şemadaki sırayla bağla. Numaralar şemadaki kablolarla aynı.
- EN/DIAG ve CS pinleri boş kalır: EN hatları kartın içinde VDD'ye çekilidir, bu yüzden VDD mutlaka 3V3'e bağlanır. Seviye dönüştürücü yok: kart 2,1 V üstünü 'yüksek' sayar, Pico'nun 3,3 V'u yeter.

| No | Pico pini | Pololu pini | Görev |
|---|---|---|---||
| 1 | GP2 (4) | M1INA | Sol motor yönü |
| 2 | GP3 (5) | M1INB | Sol motor yönü |
| 3 | GP4 (6) | M1PWM | Sol motor hızı |
| 4 | GP6 (9) | M2INA | Sağ motor yönü |
| 5 | GP7 (10) | M2INB | Sağ motor yönü |
| 6 | GP8 (11) | M2PWM | Sağ motor hızı |
| 7 | 3V3(OUT) (36) | VDD | Mantık beslemesi |
| 8 | GND (38) | GND | Ortak toprak |

### 8.3 2. araç: BTS7960'ları yerleştir ve güç bağla
- İki BTS7960'ı yan yana sabitle; soğutucuların üstü açık kalsın. Kartları 'SOL' ve 'SAĞ' diye etiketle.
- Motor kolundaki üçüncü XT60 Y'nin iki çıkışından: + → B+, − → B− (her iki kart).
- Sol motor → sol kartın M+ ve M−. Sağ motor → sağ kartın M+ ve M−.

### 8.4 2. araç: Pico → seviye dönüştürücü → BTS7960 sinyal kabloları
- Önce besleme: Pico 3V3(OUT) (36) → iki dönüştürücünün LV pini. Pico VBUS (40) → iki dönüştürücünün HV pini ve iki BTS kartının VCC pini. Pico GND → bütün GND pinleri.
- Sonra sinyaller: şemadaki sırayla.
- R_IS ve L_IS boş kalır.

| Pico pini | Dönüştürücü | BTS7960 pini |
|---|---|---||
| GP2 (4) | 1: LV1 → HV1 | Sol RPWM |
| GP3 (5) | 1: LV2 → HV2 | Sol LPWM |
| GP4 (6) | 1: LV3 → HV3 | Sol R_EN + L_EN |
| GP6 (9) | 2: LV1 → HV1 | Sağ RPWM |
| GP7 (10) | 2: LV2 → HV2 | Sağ LPWM |
| GP8 (11) | 2: LV3 → HV3 | Sağ R_EN + L_EN |
| 3V3(OUT) (36) | 1 ve 2: LV | — |
| VBUS (40) | 1 ve 2: HV | İki kartın VCC |
| GND | 1 ve 2: her iki GND | İki kartın GND |

Dikkat: VBUS 5 V'tur. Pico'nun GP pinlerine asla doğrudan 5 V gelmemeli; 5 V yalnızca dönüştürücünün HV tarafına ve kartların VCC'sine gider.

Kontrol listesi: Motor kabloları sürücüye sıkı bağlı. · Sinyal kabloları tabloyla tek tek karşılaştırıldı. · Pico'daki SURUCU ayarı karta uygun.

## Bölüm 9: Servo ve UBEC

UBEC'i 6,0 V'a ayarla, ölç, sonra servoyu bağla. Süre: 30 dk.

Aletler: Multimetre, Erkek-dişi jumper kablolar.

### 9.1 UBEC'i ayarla ve ölç
- UBEC'in üzerindeki ya da kutusundaki voltaj seçimini 6,0 V yap.
- UBEC'in XT60 fişini Y'nin boş çıkışına tak. Bataryayı tak, ana şalteri aç.
- UBEC çıkış fişinde + ile − arasını ölç: 5,9–6,1 V olmalı.
- Ana şalteri kapat, bataryayı çıkar.

Dikkat: 7 V'tan yüksek görürsen servoyu bağlama; ayarı düzelt. Servo bataryaya doğrudan asla bağlanmaz.

### 9.2 Servoyu bağla
- Servo fişinin 3 kablosu: açık renk (turuncu/sarı/beyaz) sinyal, ortadaki kırmızı +, koyu renk (kahve/siyah) −.
- Erkek-dişi jumper'larla: sinyal → Pico GP15 (20). + → UBEC +. − → UBEC −.
- Pico GND (18) → UBEC − (ortak toprak).

Kontrol listesi: UBEC çıkışı 6,0 V ölçüldü. · Servo sinyali GP15'te. · Pico GND ile UBEC − birleşik.

## Bölüm 10: Jetson, Pico ve kamerayı yerleştir

Üst katı kapat, Jetson'u, Pico'yu ve kamerayı sabitle, USB'leri tak. Süre: 1–2 saat.

Aletler: Aralayıcı seti, Çift taraflı köpük bant, Kablo bağı, 3B yazıcı (kamera direği).

### 10.1 Üst katı kapat
- Bütün kabloları üst kattaki deliklerden geçir. Üst plakayı ara direklere vidala.
- Kabloları kablo bağıyla topla: tekere ve direksiyon koluna değmesin.

### 10.2 Jetson'u sabitle
- Jetson'u üst katın ortasına, aralayıcılarla vidala. Fanın üstü açık kalsın.
- M3 aralayıcı Jetson'un deliklerine girmezse M2.5 aralayıcı kullan; zorlama.
- Jetson kolundaki DC fişi Jetson'un DC IN girişine tak (araçta 19 V adaptör kullanılmaz).

### 10.3 Pico'yu sabitle
- Pico'yu Jetson'un yanına çift taraflı köpük bantla yapıştır (alttaki lehimler plakaya değmesin).
- Micro USB kablosuyla Jetson'un bir USB-A portuna bağla. Pico'nun gücü bu kablodan gelir.

### 10.4 Kamerayı tak
- 3B baskı kamera direğini üst katın önüne vidala. Kamerayı öne ve biraz yere bakacak şekilde vidala.
- USB kablosunu Jetson'un bir USB-A portuna tak, kabloyu direğe kablo bağıyla tuttur.
- QR kodu gövdede görünür yere yapıştır.

Dikkat: Kamera açısı kalibrasyondan sonra değişirse kalibrasyon yeniden yapılır. Vidaları iyi sık.

Kontrol listesi: Jetson, Pico ve kamera sabit. · Kablolar tekere değmiyor. · Araç 20 × 30 × 25 cm içinde.

## Bölüm 11: Kontrol paneli: şalterler, buton, LED

İki şalteri, başlat butonunu ve LED'i kolay ulaşılan panele tak. Süre: 1 saat.

Aletler: 3B baskı kontrol paneli, Dişi jumper kablolar.

### 11.1 Paneli hazırla
- Paneli 3B yazıcıda bas: iki şalter için şalterin satıcı sayfasındaki delik ölçüsüne göre dikdörtgen delik, buton için 16 mm yuvarlak delik, LED için 5 mm delik.
- Şalterlerin üstüne etiket yapıştır: 'ANA' ve 'MOTOR'.

### 11.2 Şalterleri yerleştir
- Ana şalteri ve motor kesme şalterini panele bastırarak oturt.
- Kabloların gerilmediğinden emin ol.

### 11.3 Buton ve LED'i bağla
- Butonun bir ayağı → Pico GP16 (21). Diğer ayağı → GND.
- LED: GP17 (22) → 330 Ω → uzun bacak. Kısa bacak → GND.

Dikkat: Başlat butonu 50 puan değerinde. Hakemin kolayca basabileceği yerde olmalı.

Kontrol listesi: İki şalter etiketli ve yerinde. · Buton GP16'da, LED GP17'de.

## Bölüm 12: İlk enerji ve donanım testi

Kısa devre yok mu bak, sırayla enerji ver, her parçayı programla dene. Süre: 1 saat.

Aletler: Multimetre, Aracı tekerleri havada tutacak bir kutu.

### 12.1 Enerji vermeden önce
- Aracı bir kutunun üstüne koy: tekerler havada olsun.
- Batarya takılı değilken: ana kablonun giriş fişinde + ile − arasını bip modunda ölç. Ötmemeli.

### 12.2 Sırayla enerji ver
- İki şalter kapalı. Bataryayı tak.
- Ana şalteri aç. Jetson açılmalı, fan dönmeli. Pico'nun üzerindeki küçük LED bir kez yanıp sönebilir.
- Motor kesme şalteri şimdilik kapalı kalsın.

### 12.3 Donanım testini çalıştır
- Dizüstünden ssh ile bağlan (4. bölüm) ya da Jetson'a ekran-klavye tak.
- Testin motor kısmına gelince motor kesme şalterini aç.

```bash
cd ~/otonomclaude/kod/jetson
python3 test_donanim.py
```

Dikkat: Test kamera, LED, buton, direksiyon, motorlar ve güvenlik durdurmasını sırayla dener. Bir parça ters çalışırsa aşağıdaki tabloya bak.

### 12.4 Ters çalışanı düzelt
- Düzeltmeler Pico'daki main.py'nin en üstündeki satırlarda yapılır (Thonny ya da mpremote ile, 4. ve 5. bölüm).

| Belirti | Düzeltme (main.py) |
|---|---||
| Sol teker geri dönüyor | SOL_MOTOR_TERS = True |
| Sağ teker geri dönüyor | SAG_MOTOR_TERS = True |
| Direksiyon ters | SERVO_TERS = True |
| Tekerler düz değil | Thonny Shell'de P 1450, P 1550 dene; düz olan sayıyı SERVO_ORTA_US'e yaz |
| Motor hiç dönmüyor | SURUCU doğru mu? Shell'de ? yaz. Motor kesme şalteri açık mı? |
| Jetson yeniden başlıyor | Batarya zayıf olabilir (10,5 V altı). Şarj et; yine olursa bize yaz. |

### 12.5 Bataryaları karşılaştır
- Aynı testleri 2200 ve 4200 mAh ile yap. Hangisinin daha rahat sığdığını, aracın ağırlığını ve bir şarjla kaç dakika çalıştığını not al.
- Yarışta hangi bataryanın kullanılacağına bu ölçülere göre karar ver.

Kontrol listesi: Kısa devre yok. · Jetson bataryayla açılıyor. · test_donanim.py bütün adımları geçti. · Tekerler düz, yönler doğru.

## Bölüm 13: Kumanda ile sürüş (yalnız geliştirme)

FlySky alıcıyı eşle, Pico'ya bağla, aracı elle sür. Süre: 1 saat.

Aletler: 4 kalem pil (AA, kumanda için), Dişi-dişi jumper, Alıcıyla gelen bind kablosu.

### 13.1 Kumandayı hazırla
- Kumandaya 4 kalem pil tak, aç.
- Menüye girmek için OK tuşuna basılı tut. Menü adları kumandanın yazılım sürümüne göre biraz farklı olabilir.
- System setup → RX setup → Output mode: Serial kısmını i-BUS yap. Kaydetmek için CANCEL tuşuna basılı tut.
- Functions setup → Aux. channels: Channel 5 kaynağını SwA anahtarı yap. CANCEL'e basılı tutarak kaydet.

### 13.2 Alıcıyı eşle (bind)
- Bind kablosunu alıcının B/VCC pinine tak.
- Alıcıya güç ver (bir sonraki adımdaki bağlantıyla, Pico USB'den beslenirken). Alıcının ışığı hızlı yanıp söner.
- Kumanda kapalıyken BIND KEY tuşuna basılı tut ve kumandayı aç. Alıcının ışığı sürekli yanınca eşleşme tamam.
- Bind kablosunu çıkar, alıcının ve kumandanın gücünü kapatıp aç.

### 13.3 Alıcıyı Pico'ya bağla
- Alıcının iBUS SERVO çıkışından 3 kablo: − (GND), + (5 V), S (sinyal).
- Sinyal seviye dönüştürücüden geçer: S → HV1, LV1 → Pico GP1 (2). 2. araçta dönüştürücü 1'in boş 4. kanalını kullan.

Dikkat: Alıcının sinyalini doğrudan Pico'ya bağlama; dönüştürücü Pico'yu korur.

### 13.4 Arıza güvenliğini (failsafe) ayarla
- Functions setup → Failsafe: Channel 5'i aç, SwA anahtarını yukarı (kapalı) konuma getir, CANCEL'e basılı tutarak kaydet.
- Böylece kumanda sinyali kesilirse alıcı 'kumanda kapalı' gönderir. Pico ayrıca 0,1 sn sinyal gelmezse aracı durdurur.

### 13.5 Tekerler havadayken dene
- Thonny Shell'de ? yaz: kumanda=var ve CH1, CH2, CH5 sayıları görünmeli. Cubukları oynat: sayılar 1000–2000 arası değişmeli.
- SwA anahtarını aşağı indir: kumanda modu açılır (mod=1). Sağ çubuk ileri-geri: hız; sağa-sola: direksiyon.
- Kumandayı kapat: tekerler 0,1 sn içinde durmalı. Durmuyorsa aracı yere indirme; failsafe ayarını tekrar yap.
- Hız sınırı main.py'de KUMANDA_MAKS_HIZ (başta 50). Yerde ilk sürüşü düşük hızla yap.

Dikkat: Kural: yarışta araçta kablosuz alıcı olmayacak. Yarıştan önce alıcıyı ve kablolarını sök. Kod alıcı yokken normal çalışır.

Kontrol listesi: ? komutunda kumanda=var. · SwA aşağıdayken araç kumandayla sürülüyor. · Kumanda kapanınca araç duruyor.

## Bölüm 14: Pist ve yazılım: aracı otonom çalıştır

Kamerayı kalibre et, renkleri ve tabelaları öğret, pistte dene, yarışmaya hazırla. Süre: Yarışmaya kadar.

Aletler: Bant ve metre (kalibrasyon için), Yerel test pisti, Ekran (pencereleri görmek için).

### 14.1 Kamerayı kalibre et
- Kameranın tam altındaki noktayı yere işaretle.
- Dört noktaya bant yapıştır: 20 cm sol + 30 cm ileri, 20 cm sağ + 30 cm ileri, 20 cm sağ + 80 cm ileri, 20 cm sol + 80 cm ileri.
- Dört noktaya sırayla tıkla, s tuşuna bas. Kuşbakışı pencerede şeritler paralel görünmeli.

```bash
cd ~/otonomclaude/kod/jetson
python3 kalibrasyon.py
```

### 14.2 Renkleri ve tabelaları öğret (yarışma salonunda tekrarla)
- Renk ayarında çıkan sayıları ayarlar.py'deki ilgili satıra yaz (VS Code ile).
- Her tabeladan 2–3 şablon kaydet.

```bash
python3 renk_ayar.py turuncu     # sari, kirmizi, yesil, mavi, beyaz
python3 sablon_kaydet.py yaya    # hemzemin, tumsek, sollama_serbest, cikmaz_yol, park
```

### 14.3 Pistte dene
- Butona bas: araç yeşil ışığı bekler, sonra gider. Ekran açıkken q tuşu programı kapatır.
- Hızları ve mesafeleri ayarlar.py'de küçük adımlarla değiştir, her değişiklikten sonra dene.

```bash
python3 ana.py --goster           # ne gördüğünü ve kararını ekranda gösterir
python3 ana.py --goster --kayit   # ayrıca kayit/ klasörüne yazar
```

### 14.4 Yarışma modu (Jetson açılınca kendiliğinden başlasın)

```bash
sudo cp otonom.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable otonom.service
```

Dikkat: Kapatmak için: sudo systemctl disable --now otonom.service

### 14.5 Yarış öncesi kontrol listesi
- Wi-Fi kartı takılı değil (zarfta, hakeme gösterilebilir).
- Ethernet kablosu, USB-C kablosu ve FlySky alıcısı sökülü.
- Batarya dolu (12,4 V üstü). Yedek batarya çantada dolu.
- Araç 20 × 30 × 25 cm kutuya sığıyor, teker çapı 10 cm'den küçük.
- Ana şalter açılınca program kendiliğinden başlıyor, LED yanıyor; butona basınca araç ışığı bekliyor.

Kontrol listesi: Kalibrasyonda şeritler paralel. · Renk ve tabela şablonları kaydedildi. · Yerel pistte bir tur tamamlandı. · Servis açılışta başlıyor. · Yarış öncesi kontrol listesi tamam.
