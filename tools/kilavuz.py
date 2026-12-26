"""Adim adim kurulum kilavuzu: 14 bolum, sirayla. site_yap.py tarafindan cagrilir.

Her bolum: hedef, gerekenler (parca + alet), adimlar (bazilarinda hareketli sema veya tablo), kontrol listesi.
"""
import html
import json
import os

import sema

e = html.escape

# Parca resimleri: gercek fotograf varsa o, yoksa 3B cizim. "link": saticinin urun sayfasi (gercek fotograflar orada).
PARCA = {
    "sasi": ("Hiwonder Ackermann şasi", "site/img/sasi.jpg", "3B çizim", "https://www.hiwonder.com/products/ackermann-steering-chassis",
             "Siyah alüminyum iki kat plaka, 4 teker, önde direksiyon servosu takılı."),
    "jetson": ("Jetson Orin Nano Super geliştirme kiti", "site/img/p_jetson.jpg", "3B çizim", "https://openzeka.com/urun/nvidia-jetson-orin-nano-developer-kit/",
               "Büyük siyah soğutuculu, fanlı kart. Kutusunda 19 V adaptör var. Arkada USB, Ethernet, DisplayPort ve yuvarlak güç girişi."),
    "ssd": ("500 GB NVMe SSD", "site/img/p_ssd.jpg", "3B çizim", "https://www.trendyol.com/wd/blue-sn580-wds500g3b0e-500gb-4000-3600mb-s-m-2-2280-pcie-4-0-nvme-ssd-p-764861298",
            "Sakız boyunda (22 × 80 mm) ince kart. Bir ucunda altın renkli bağlantı dişleri, diğer ucunda vida yarığı."),
    "kamera": ("Arducam B0200 USB kamera", "site/img/p_kamera.jpg", "3B çizim", "https://market.samm.com/arducam-1080p-dusuk-isikli-genis-aci-bilgisayar-icin-mikrofonlu-usb-kamera-modulu",
               "Küçük kare kart, ortasında lens, USB kablosu ile gelir."),
    "motor": ("JGB37-520 motor (enkodersiz)", "site/img/p_motor.jpg", "3B çizim", "https://www.amazon.com.tr/dp/B0CCY96MP1",
              "Metal silindir motor + dişli kutusu, 6 mm D kesitli mil. Arkada iki lehim ucu var (enkodersiz)."),
    "servo": ("LD-1501MG servo", "site/img/p_servo.jpg", "3B çizim", "https://www.hiwonder.com/products/ackermann-steering-chassis",
              "Şasinin önünde takılı gelir. Siyah kutu, 3 kablolu fiş."),
    "pico": ("Raspberry Pi Pico", "site/foto/pico.jpg", "Gerçek fotoğraf · Raspberry Pi Ltd · CC BY-SA 4.0", "https://www.raspberrypi.com/products/raspberry-pi-pico/",
             "Yeşil, uzun ince kart. Bir ucunda micro USB, yanında beyaz BOOTSEL tuşu. Kenarlarda 20'şer lehim deliği."),
    "pololu": ("Pololu Dual VNH5019 (1. araç)", "site/img/p_vnh5019.jpg", "3B çizim", "https://robomalzeme.com/urun/66",
               "Mavi-mor kart, iki siyah sürücü yonga. Yanında vidalı klemensler ve pin başlıkları ayrı gelir (lehimlenecek)."),
    "bts": ("BTS7960 motor sürücü (2. araç)", "site/foto/yok.svg", "resim yok", "https://www.robolinkmarket.com/bts7960b-43a-motor-surucu-karti",
            "Kırmızı kart, üstünde büyük alüminyum soğutucu. Bir kenarda 4 vidalı klemens (B+, B−, M+, M−), diğerinde 8'li pin başlığı."),
    "seviye": ("Seviye dönüştürücü (4 kanal)", "site/img/p_seviye.jpg", "3B çizim", "https://www.robolinkmarket.com/logic-level-converter-4-kanal",
               "Tırnak boyunda küçük kart. Bir yanda LV, LV1–LV4, GND; diğer yanda HV, HV1–HV4, GND yazar."),
    "batarya": ("Li-Po 3S batarya", "site/img/p_batarya.jpg", "3B çizim", "https://www.robolinkmarket.com/111v-3s-2200mah-40c-lipo-batarya",
                "Dikdörtgen paket. Kalın kırmızı-siyah kablo + XT60 fiş; ince 4 kablolu beyaz balans fişi."),
    "ubec": ("Hobbywing UBEC 5 A", "site/img/p_ubec.jpg", "3B çizim", "https://www.hobbytime.com.tr/en/hobbywing-30607000-ubec-5-amper-v2air--28s-lipo-21446",
             "Makaronlu küçük kutu. Bir yanda kırmızı-siyah giriş kablosu, diğer yanda 3'lü servo fişi çıkışı."),
    "guvenlik": ("KCD1 şalter + sigorta yuvası", "site/img/p_guvenlik.jpg", "3B çizim", "https://www.motorobit.com/kcd1-green-dot-illuminated-on-off-switch-12v",
                 "Şalter: küçük dikdörtgen basmalı anahtar, arkada lehim ayakları. Sigorta yuvası: iki kablolu siyah kutu, içine bıçak sigorta girer."),
    "baslat": ("Başlat butonu + LED", "site/img/p_baslat.jpg", "3B çizim", "https://www.motorobit.com/wd16h-p0-16mm-flat-momentary-metal-button",
               "16 mm metal buton, arkada 2 ayak. LED: uzun bacak +, kısa bacak −."),
    "kablolar": ("XT60 Y, kablolar, DC fiş", "site/img/p_kablolar.jpg", "3B çizim", "https://www.robotistan.com/xt60-connector-1-male-2-female-parallel-connection-cable-xt1m2fpr",
                 "XT60 Y: bir girişli, iki çıkışlı sarı fişli kablo. DC fiş: yuvarlak, ortası delik erkek fiş."),
    "flysky": ("FlySky FS-i6X + iA6B", "site/foto/yok.svg", "resim yok", "https://www.hobbytime.com.tr/en/flysky-fsi6x-24ghz-10-kanal-dijital-kumanda-ve-ia6b-alici-seti-7103",
               "Kumanda (4 kalem pil ile çalışır) ve küçük alıcı kutusu. Alıcının yanında 'B/VCC', 'CH1–CH6' ve iBUS 'SERVO' yazan pinler var."),
}

ALET_TEMEL = ["Multimetre", "Küçük yıldız ve düz tornavida", "Şasi kutusundan çıkan alyen anahtarları", "Yan keski", "Kablo soyucu (yoksa dikkatle maket bıçağı)",
              "Maskeleme bandı + kalem (etiket için)"]
ALET_LEHIM = ["Havya (lehim seti)", "Tassol 63/37 1 mm lehim teli", "RMA-223 flux", "Makaron (52'li XT60 setinde var) + çakmak ya da sıcak hava",
              "İzopropil alkol + kulak çubuğu (flux temizliği)", "Breadboard (varsa, pin başlığını düz lehimlemek için)"]

B = []  # bolumler


def bolum(no, baslik, kisa, sure, parcalar, aletler, adimlar, kontrol, uyari=None):
    B.append(dict(no=no, baslik=baslik, kisa=kisa, sure=sure, parcalar=parcalar, aletler=aletler, adimlar=adimlar, kontrol=kontrol, uyari=uyari))


def A(baslik, *maddeler, sema=None, tablo=None, kod=None, uyari=None, resim=None):
    return dict(b=baslik, m=list(maddeler), sema=sema, tablo=tablo, kod=kod, uyari=uyari, resim=resim)


# ---------------------------------------------------------------------
bolum(1, "Hazırlık: parçaları tanı ve ayır", "Masayı hazırla, her parçayı bul, iki araca ayır.", "45 dk",
      ["sasi", "jetson", "ssd", "kamera", "motor", "pico", "pololu", "bts", "seviye", "batarya", "ubec", "guvenlik", "baslat", "kablolar", "flysky"],
      ALET_TEMEL,
      [A("İki kutu hazırla",
         "Birine \"1. araç · Pololu\", diğerine \"2. araç · BTS7960\" yaz.",
         "Aşağıdaki tabloya göre parçaları kutulara koy. Yedekleri üçüncü bir kutuya koy.",
         "Her parçayı aşağıdaki 'Bu bölümde gerekenler' kartlarıyla karşılaştır. Emin olamazsan karttaki 'Gerçek fotoğraf' bağlantısına bas: satıcının sayfasında gerçek fotoğrafı var.",
         tablo=[["Parça", "1. araç", "2. araç", "Yedek"],
                ["Hiwonder şasi", "1", "1", "—"], ["Jetson kiti (19 V adaptörlü)", "1", "1", "—"], ["NVMe SSD", "1", "1", "—"],
                ["Arducam kamera", "1", "1", "—"], ["JGB37 motor (enkodersiz)", "2", "2", "2"], ["Raspberry Pi Pico", "1", "1", "1"],
                ["Pololu Dual VNH5019", "1", "—", "—"], ["BTS7960", "—", "2", "1"],
                ["Seviye dönüştürücü", "1 (yalnız kumanda için)", "2", "2"], ["Li-Po 2200 mAh", "1", "1", "1"], ["Tinylab 4200 mAh (deneme)", "1", "1", "—"],
                ["UBEC", "1", "1", "—"], ["XT60 Y kablo", "2", "3", "1"], ["KCD1 şalter", "2", "2", "2"], ["Sigorta yuvası", "2", "2", "2"],
                ["15 A sigorta", "1", "1", "4"], ["4 A sigorta", "1", "1", "3"], ["DC fiş (5,5 × 2,5)", "1", "1", "2"],
                ["Başlat butonu", "1", "1", "2"], ["Yeşil LED + 330 Ω", "1", "1", "—"], ["Micro USB kablo", "1", "1", "1"]]),
       A("Bataryaları güvene al",
         "Bütün bataryaları LiPo çantasına koy. Montaj bitene kadar çantada kalsın.",
         "Multimetreyi DC voltaja (V⎓, 20 V kademesi) al. Kırmızı probu XT60'ın + ucuna, siyahı − ucuna değdir.",
         "Okunan değer 11,1–12,6 V arası olmalı. 9 V'un altındaysa o bataryayı kullanma.",
         uyari="Şişmiş, ezik ya da kokan bataryayı kullanma. Li-Po'yu gözetimsiz şarj etme; şarjı çantanın içinde yap."),
       A("Multimetreyi tanı (bütün kılavuzda kullanacaksın)",
         "V⎓ (DC volt): batarya ve çıkış voltajı ölçmek için.",
         "Bip (süreklilik, ses simgesi): iki nokta birbirine bağlı mı? Bağlıysa öter. Kısa devre aramak için.",
         "Bip modunu dene: iki probu birbirine değdir, ötmeli."),
       A("Atölye kuralları",
         "Çalışma sırasında batarya hiçbir kabloya takılı olmasın; yalnızca ölçüm ve testte tak.",
         "Kurşunlu lehim (63/37) kullanıyorsun: lehimden sonra ellerini yıka, masada yemek yeme, odayı havalandır.",
         "Her bağlantıdan sonra makaron geçir, çıplak metal kalmasın.")],
      ["Bütün parçalar sayıldı, iki kutuya ayrıldı.", "Bataryaların voltajı ölçüldü, hepsi 11,1 V'un üstünde.", "Multimetrenin bip modu çalışıyor."])

bolum(2, "Lehim işleri (masa başında)", "Pinleri, klemensleri ve güç kablolarını araç dışında, masada hazırla.", "3–4 saat",
      ["pico", "pololu", "seviye", "guvenlik", "kablolar", "ubec", "baslat", "batarya"],
      ALET_LEHIM + ["Multimetre", "Yan keski", "Kablo soyucu"],
      [A("Havyayı hazırla",
         "Havyayı 330–350 °C'ye ayarla. XT60 ve kalın kablo için 380 °C'ye çıkar.",
         "Ucu ısınınca biraz lehim eritip ucu parlat (kalayla). Nemli süngerde sık sık sil.",
         "İyi lehim parlak ve koni şeklindedir. Top gibi ya da mat görünüyorsa yeniden ısıt, biraz flux sür.",
         uyari="Havyayı her zaman standına koy. Ucu 300 °C'nin üstündedir."),
       A("Pico'ya pin başlıkları (her Pico için)",
         "40'lık erkek pin başlığını pense ile 20 + 20 olarak ikiye kır.",
         "Breadboard varsa: iki başlığı breadboard'a, aralarında Pico genişliği kadar boşluk bırakarak tak. Pico'yu üstüne, yazılar yukarıda olacak şekilde oturt. Böylece pinler düz kalır.",
         "Önce iki köşe pini lehimle, düz duruyor mu bak. Sonra kalan pinleri lehimle.",
         "Komşu pinler arasında lehim köprüsü olmamalı. Şüphelendiğin iki komşu pini multimetrenin bip moduyla dene: ötmemeli (GND pinleri hariç).",
         resim=("site/foto/pico.jpg", "Raspberry Pi Pico. Fotoğraf: Raspberry Pi Ltd, CC BY-SA 4.0")),
       A("Pololu'yu hazırla (yalnız 1. araç)",
         "Kartla gelen 3 adet 2'li vidalı klemensi (5 mm) kartın üzerinde VIN · GND, M1A · M1B ve M2A · M2B yazan büyük deliklere tak. Kablo giren ağızlar kartın dışına baksın. Alttan lehimle; bol lehim kullan, bu hatlardan yüksek akım geçer.",
         "Kartın sol kenarındaki 13 küçük delik kontrol pinleridir (M1INA, M1INB, M1PWM, M2INA, M2INB, M2PWM, VDD, GND ve diğerleri). Kartla gelen 40'lık erkek pin şeridinden 13'lük bir parça kır ve bu deliklere lehimle.",
         "Arduino'ya takılan uzun dişi başlıklara ve küçük köprü parçasına (shorting block) gerek yok; kullanma.",
         uyari="Pin adlarını kartın üzerindeki yazıdan oku. Bu kılavuzdaki şemalar ölçekli değildir."),
       A("Seviye dönüştürücülere pin başlığı (3 tane)",
         "Her dönüştürücünün iki kenarına 6'lık düz pin başlığı lehimle.",
         "Ayırma: 2 tanesi 2. araç (BTS7960) için, 1 tanesi kumanda alıcısı için (1. araç)."),
       A("Ana güç kablosunu yap (her araç için 1)",
         "Gereken: 1 XT60 giriş fişi, 1 XT60 çıkış fişi, 1 sigorta yuvası, 1 KCD1 şalter, ≈40 cm kırmızı ve ≈25 cm siyah 16 AWG kablo, makaron.",
         "Giriş fişi bataryanın fişine takılan eşi olmalı. Çıkış fişi bataryanın fişiyle aynı tip olmalı; böylece XT60 Y kablosu bataryaya takılır gibi buraya takılır.",
         "XT60'ın gövdesinde + ve − yazar. Kırmızı her zaman +, siyah her zaman −.",
         "Kırmızı hat: giriş fişi + → sigorta yuvasının bir teli → sigorta yuvasının diğer teli → şalterin giriş ayağı → şalterin çıkış ayağı → çıkış fişi +.",
         "Siyah hat: giriş fişi − → doğrudan çıkış fişi −.",
         "Şalterin hangi ayakları kullanacağını multimetreyle bul: şalter açıkken (ON) bip öten iki ayak giriş ve çıkıştır. Üçüncü ayak varsa ışık içindir; istersen siyah hatta bağla, istemezsen boş bırak.",
         "Her lehimden önce makaronu kabloya geçir. Lehimden sonra makaronu bağlantının üstüne çek ve ısıt.",
         "15 A sigortayı yuvaya tak.",
         sema="guc",
         uyari="XT60 lehiminde iki ucun lehimi birbirine değmemeli. Lehim bitince + ile − arasında bip ötmemeli."),
       A("Kol kablolarını yap",
         "Her kolun giriş fişi, XT60 Y'nin çıkışına takılan eş olmalı (bataryanın fişine takılan tiple aynı).",
         "Motor kolu, 1. araç: kırmızı → KCD1 motor kesme şalteri → Pololu VIN klemensine gidecek uç. Siyah → Pololu GND klemensine gidecek uç.",
         "Motor kolu, 2. araç: kırmızı → KCD1 → yeni bir XT60 çıkış fişi (+); siyah → aynı fişin −'si. Bu fişe üçüncü XT60 Y takılır; Y'nin iki çıkışından iki BTS7960'a kısa birer kablo yaparsın (+ → B+, − → B−).",
         "Jetson kolu: kırmızı → 4 A sigorta yuvası → DC fişin iç ucu (+). Siyah → DC fişin dış ucu (−).",
         "UBEC kolu: UBEC'in giriş kablosunu (kırmızı +, siyah −) bir XT60 fişe lehimle.",
         uyari="DC fişi bitince kontrol et: kırmızı kablo ile fişin ortasındaki delik arasında bip ötmeli. Fişi kutudaki 19 V adaptörün fişiyle yan yana koy: aynı boyda olmalı."),
       A("Buton, LED ve küçük kablolar",
         "Butonun iki ayağına birer ≈20 cm kablo lehimle, uçlarına dişi jumper ucu bağla (dişi-dişi jumper'ı ortadan kesip kullanabilirsin).",
         "LED: uzun bacağa 330 Ω direncin bir ucunu lehimle, direncin diğer ucuna kablo. Kısa bacağa ayrı bir kablo. Makaronla yalıt.",
         "2. araç için: her BTS7960'ta R_EN ve L_EN aynı sinyali alır. İki dişi jumper'ın erkek tarafını kes, ikisini tek kabloya lehimle, makaronla. Böylece bir ucu dönüştürücüye, iki ucu R_EN ve L_EN'e gider. Her kart için bir tane yap."),
       A("Tinylab bataryanın fişine bak",
         "Fişi XT60 ise bir şey yapma.",
         "Değilse XT60 lehimlemen gerekir. Kabloları tek tek kes: önce kırmızıyı kes, lehimle, makaronla; sonra siyahı. İki kabloyu aynı anda kesersen keski kısa devre yapar.",
         uyari="Bu iş tehlikelidir. Emin değilsen deneyimli birine yaptır.")],
      ["Pico'ların pinleri düz, köprü yok.", "Pololu'nun klemensleri ve pinleri lehimli.", "Ana güç kablosu: şalter kapalıyken giriş + ile çıkış + arasında bip yok, açıkken var.",
       "Hiçbir kabloda + ile − arasında bip yok.", "DC fişin ortası +: kırmızı kabloyla bip ötüyor.", "Bütün lehimler makaronlu."])

bolum(3, "Jetson kurulumu (masa başında)", "Wi-Fi kartını çıkar, SSD'yi tak, NVIDIA'nın resmi yoluyla (JetPack 7.2.1, Jetson ISO) işletim sistemini SSD'ye kur.", "2–3 saat (indirme dahil)",
      ["jetson", "ssd"],
      ["Küçük yıldız tornavida", "DisplayPort ekran (ya da DP–HDMI adaptör; Jetson'da HDMI yok)", "USB klavye ve fare", "16 GB veya büyük USB bellek (içi silinir)",
       "Ethernet kablosu", "Windows bilgisayar (indirme için)", "128 GB microSD (yalnız eski donanım yazılımı çıkarsa)"],
      [A("Wi-Fi kartını çıkar",
         "Jetson'un fişi takılı olmasın. Statik elektrik için önce metal bir yüzeye dokun.",
         "Jetson modülü (soğutuculu kart) taşıyıcı karta iki vidayla tutturulmuştur. Bu iki vidayı sök. Modül eğik şekilde hafifçe kalkar; dışarı doğru kaydırarak çıkar.",
         "Altındaki küçük M.2 Key E yuvasında Wi-Fi kartı vardır. Üzerindeki iki ince anten kablosunu tırnağınla dikkatle yukarı çekerek çıkar, vidasını sök, kartı çıkar.",
         "Anten kablolarını bantla kenara sabitle. Wi-Fi kartını zarfa koy; yarışta hakem sorarsa gösterirsin.",
         "Modülü aynı eğikle yuvasına sok, aşağı bastır, iki vidasını tak.",
         uyari="Kural: araçta kablosuz bağlantı olmayacak. Kartı şimdi çıkarırsan unutmazsın. İnternet için Ethernet kablosu kullan."),
       A("SSD'yi tak",
         "Taşıyıcı kartı çevir. Altta iki M.2 Key M yuvası vardır: uzun olan 2280 boy (PCIe ×4), kısa olan 2230 boy. SSD'miz 2280 boydur: uzun yuvaya tak.",
         "SSD'yi yaklaşık 30° eğikle yuvaya sok, düz bastır, vidayla sabitle.",
         uyari="Zorlamadan girmiyorsa yanlış yuvadasın. Wi-Fi yuvası (Key E) farklı dişlidir; SSD oraya girmez."),
       A("Portları tanı",
         "Bundan sonra şu portları kullanacaksın (NVIDIA'nın resmi parça listesi):",
         tablo=[["Port", "Ne için"], ["DC girişi 5,5 × 2,5 mm", "Güç. Masada kutudaki 19 V adaptör, araçta batarya kolu"],
                ["DisplayPort", "Ekran (tek görüntü çıkışı; HDMI yok, USB-C'den görüntü yok)"], ["USB-A ×4", "Klavye, fare, USB bellek; araçta kamera ve Pico"],
                ["USB-C", "Yalnız veri: dizüstü bağlantısı (192.168.55.1)"], ["Ethernet", "İnternet (kurulum ve güncelleme)"],
                ["Yeşil LED (USB-C yanında)", "Güç gelince yanar"], ["microSD yuvası", "Modülün altında"]],
         sema="jetson"),
       A("Donanım yazılımı sürümünü kontrol et",
         "Ekranı DisplayPort'a, klavyeyi USB'ye tak. 19 V adaptörü tak; Jetson kendiliğinden açılır.",
         "NVIDIA logosu görünür görünmez Esc tuşuna tekrar tekrar bas. Ayar menüsü açılır; üst satırda sürüm yazar.",
         "Sürüm 36 veya üstü (ör. 36.4.3) ise: bir sonraki adımı ATLA, \"Kurulum belleğini hazırla\" adımına geç.",
         "Sürüm 36'dan küçük (ör. 35.x) ise: önce bir sonraki adımı yap.",
         uyari="Bu kontrolü atlama: donanım yazılımı eskiyse kurulum yarıda kalır."),
       A("Yalnız sürüm 36'dan küçükse: donanım yazılımını güncelle",
         "Windows bilgisayarda NVIDIA'nın JetPack 5.1.3 sayfasından Orin Nano SD kart imajını indir. Dosya adı JP513-orin-nano-sd-card-image_b29.zip olmalı.",
         "Balena Etcher ile microSD'ye yaz, kartı modülün altındaki yuvaya tak, Jetson'u aç, ilk kurulum ekranını bitir, Ethernet'i tak.",
         "Terminalde (Ctrl + Alt + T) güncellemenin sıraya alındığını kontrol et, sonra yeniden başlat. Açılışta ilerleme çubuğu görünür; bekle.",
         "Yeniden açılınca QSPI güncelleyicisini kur ve tekrar yeniden başlat. Bitince Jetson'u kapat, microSD'yi çıkar.",
         kod="""sudo systemctl status nv-l4t-bootloader-config
sudo reboot
# yeniden açıldıktan sonra:
sudo nvbootctrl dump-slots-info
sudo apt update
sudo apt install nvidia-l4t-jetson-orin-nano-qspi-updater
sudo reboot""",
         uyari="Güncelleme sırasında gücü asla kesme. Birkaç kez kendiliğinden yeniden başlayabilir; bu normaldir."),
       A("Kurulum belleğini hazırla (Windows bilgisayarda)",
         "NVIDIA'nın JetPack indirme sayfasından (developer.nvidia.com/embedded/jetpack) en güncel \"Jetson ISO\" dosyasını indir. Bu kılavuz yazılırken sürüm JetPack 7.2.1 (r39.2.1).",
         "Balena Etcher'ı kur (etcher.balena.io). Etcher'da ISO dosyasını seç, hedef olarak USB belleği seç, \"Flash\" de.",
         uyari="ISO dosyasını belleğe kopyalayıp yapıştırmak işe yaramaz; mutlaka Etcher ile yaz. ISO'yu microSD'ye yazma: JetPack 7.2'den itibaren SD kart imajı yok."),
       A("JetPack'i SSD'ye kur",
         "Jetson kapalıyken: SSD takılı, ekran, klavye, fare ve USB bellek takılı olsun. 19 V adaptörü tak.",
         "NVIDIA logosu görününce Esc'e bas → ok tuşlarıyla Boot Manager → Enter → USB belleği seç → Enter.",
         "Donanım yazılımı güncellemesi sorulursa 30 saniye içinde Y tuşuna bas. Güncelleme iki tur sürer, arada yeniden başlayabilir; bekle.",
         "Menüde \"Install Jetson ISO r39.2.1\" seç. Hedef disk olarak NVMe SSD'yi seç (microSD'yi değil), onayla.",
         "Kurulum bitince yeniden başlat; isterse USB belleği çıkar.",
         uyari="En sık yapılan hata: Y sorusunu kaçırmak. Kaçırırsan kurulum sonra hata verir; baştan başla ve Y'ye bas. Seçtiğin diskin içi tamamen silinir."),
       A("İlk açılış",
         "Lisansı kabul et. Dil, klavye (Türkçe Q), saat dilimi (İstanbul) seç.",
         "Ethernet kablosunu okulun ağına tak. Kullanıcı adı: otonom. Bilgisayar adı: arac1 (2. araçta arac2). Şifreyi bir yere yaz.",
         "Masaüstü gelince kurulum bitti."),
       A("Gerekli programları kur",
         "Terminali aç: Ctrl + Alt + T. Aşağıdaki satırları sırayla kopyala, yapıştır, Enter'a bas. Şifre sorarsa yaz (yazarken görünmez).",
         kod="""sudo apt update
sudo apt install -y python3-serial python3-numpy python3-opencv v4l-utils git pipx
python3 -c "import cv2, serial, numpy; print(cv2.__version__)"
sudo usermod -aG dialout,video otonom
sudo systemctl disable --now ModemManager
cd ~ && git clone https://github.com/gencbeyinlernet/otonomclaude.git""",
         uyari="3. satır bir sürüm numarası yazmalı (ör. 4.x). 4. satırdan sonra oturumu kapatıp yeniden aç; yoksa Pico'ya erişim izni gelmez."),
       A("Hızı en yükseğe al",
         "Ekranın üst çubuğundaki güç modu yazısına tıkla → Power Mode → MAXN SUPER.",
         "Terminalden kontrol: aşağıdaki komut seçili modu yazar.",
         kod="sudo /usr/sbin/nvpmodel -q",
         uyari="Varsayılan mod genelde 25 W'tır. MAXN SUPER'de fan daha çok çalışır; fanın önünü kapatma.")],
      ["Wi-Fi kartı çıkarıldı, zarfta.", "SSD uzun (2280) yuvada ve vidalı.", "Donanım yazılımı sürümü 36 veya üstü.", "Jetson SSD'den açılıyor, masaüstü geliyor.",
       "python3 -c \"import cv2, serial, numpy\" hata vermiyor.", "~/otonomclaude/kod/jetson klasörü var.", "nvpmodel -q MAXN SUPER yazıyor."])

bolum(4, "Uzaktan bağlantı ve kod yükleme", "Dizüstünden kablo ile Jetson'a bağlan, kodu düzenle, güncelle.", "30 dk",
      ["jetson"],
      ["Dizüstü bilgisayar (Windows)", "USB-C kablo (veri destekli)", "Visual Studio Code (ücretsiz)"],
      [A("USB-C kablo ile bağlan (kablosuz değil)",
         "Jetson açıkken USB-C portunu dizüstüne bağla. Dizüstünde yeni bir kablolu ağ bağlantısı belirir.",
         "Windows'ta PowerShell'i aç ve yaz:",
         kod="ssh otonom@192.168.55.1",
         uyari="İlk bağlantıda 'yes' yaz, sonra Jetson şifreni gir. Bu bağlantı USB kablosu üzerindendir; kablosuz değildir."),
       A("Kodu Visual Studio Code ile düzenle",
         "Dizüstüne Visual Studio Code'u kur (code.visualstudio.com).",
         "Sol menüden Eklentiler → 'Remote - SSH' eklentisini kur.",
         "F1 → 'Remote-SSH: Connect to Host' → otonom@192.168.55.1 → şifre.",
         "Dosya → Klasör aç → /home/otonom/otonomclaude/kod/jetson.",
         "Ayar değiştireceğin tek dosya ayarlar.py. Değiştir, Ctrl + S ile kaydet. Kod Jetson'un içine kaydedilir.",
         "Alttaki Terminal (Ctrl + ö) Jetson'da çalışır: python3 test_donanim.py gibi komutları buraya yazarsın."),
       A("Kodu güncelle (sitede yeni sürüm olunca)",
         "Jetson'a Ethernet takılıyken:",
         kod="cd ~/otonomclaude && git pull",
         uyari="Kendi değiştirdiğin ayarlar.py ile çakışırsa git hata verir. Önce ayarlarını bir kenara not al: cp kod/jetson/ayarlar.py ~/ayarlar_yedek.py"),
       A("Pico'yu Jetson'dan güncelle (Thonny'siz)",
         "Bir kez kur:",
         kod="""pipx install mpremote
cd ~/otonomclaude/kod/pico
~/.local/bin/mpremote connect /dev/ttyACM0 cp main.py :main.py + reset""",
         uyari="Önce Pico'daki main.py'nin SURUCU satırını araca göre düzenle. Bu sırada araç programı (ana.py ya da servis) kapalı olmalı."),
       A("Pencereleri görmek",
         "ana.py --goster ve kalibrasyon.py pencere açar. Bunlar için Jetson'a ekran tak.",
         "Ekransız denemede --kayit kullan; görüntüler kayit/ klasörüne yazılır, sonra VS Code'da açıp bakarsın.")],
      ["ssh otonom@192.168.55.1 çalışıyor.", "VS Code ile ayarlar.py açılıp kaydedilebiliyor.", "git pull çalışıyor (Ethernet ile)."])

bolum(5, "Pico'yu programla (okul bilgisayarında)", "MicroPython'u yükle, main.py'yi araca göre ayarla ve Pico'ya kaydet.", "30 dk",
      ["pico"],
      ["Windows bilgisayar", "Thonny (thonny.org, ücretsiz)", "Micro USB kablo (veri destekli)"],
      [A("MicroPython'u yükle",
         "Pico'nun beyaz BOOTSEL tuşuna basılı tut, USB kablosunu bilgisayara tak, tuşu bırak. Bilgisayarda RPI-RP2 adlı bir disk açılır.",
         "micropython.org/download/RPI_PICO adresinden en son .uf2 dosyasını indir (W olmayan Raspberry Pi Pico için).",
         "Dosyayı RPI-RP2 diskine sürükle. Disk kendiliğinden kapanır; Pico hazır.",
         "Aşağıda önce Raspberry Pi'nin resmi pin şeması, sonra aracın kullandığı pinler (renkli) var.",
         sema="pico", resim=("site/foto/pico-pinout.svg", "Resmi Pico pin şeması. Raspberry Pi Ltd, CC BY-SA 4.0")),
       A("main.py'yi aç ve ayarla",
         "Siteden İndir → Kodları indir (ZIP). Klasöre çıkar.",
         "Thonny'yi aç. Sağ alttaki yazıya tıkla → 'MicroPython (Raspberry Pi Pico)'. Alttaki Shell'de >>> görünmeli.",
         "Dosya → Aç → Bu bilgisayar → kod/pico/main.py.",
         "En üstteki ayar satırını araca göre değiştir:",
         tablo=[["Araç", "Yazılacak satır"], ["1. araç (Pololu)", "SURUCU = \"VNH5019\""], ["2. araç (BTS7960)", "SURUCU = \"BTS7960\""]]),
       A("Pico'ya kaydet ve dene",
         "Dosya → Farklı kaydet → Raspberry Pi Pico → adı tam olarak main.py → Tamam.",
         "Yeşil Çalıştır düğmesine (F5) bas. Shell'e ? yaz, Enter.",
         "DURUM surucu=VNH5019 ... (ya da BTS7960) satırı gelmeli. Kumanda takılı değilse kumanda=yok yazar; bu normal.",
         "Thonny'yi kapat, kabloyu çıkar. Pico'yu etiketle: '1. araç' ya da '2. araç'.",
         uyari="Pico'yu araca takmadan önce bu testi yap. Sorun burada çıkarsa kablolama sorunu değildir.")],
      ["Thonny'de ? komutu DURUM satırı veriyor.", "Pico'daki SURUCU araçtaki karta uygun.", "Pico etiketlendi."])

bolum(6, "Şasi: motorları değiştir", "Şasiyi aç, ölç, enkoderli motorları çıkar, enkodersiz JGB37'leri tak.", "1–2 saat",
      ["sasi", "motor"],
      ALET_TEMEL + ["Havya ve lehim"],
      [A("Ölç",
         "Teker dış yüzleri arasındaki genişliği, uzunluğu ve yüksekliği ölç, not al.",
         "Kural: araç 20 × 30 cm kutuya sığmalı, yükseklik en fazla 25 cm, teker çapı en fazla 10 cm.",
         uyari="Genişlik 20 cm'yi aşıyorsa durma noktası: montaja geçmeden önce çözüm bul (dar teker ya da kısa motor braketi)."),
       A("Üst plakayı sök",
         "Üst plakayı tutan vidaları sök, plakayı kaldır. Vidaları ayrı bir kaba koy."),
       A("Enkoderli motorları çıkar",
         "Arka tekerin vidasını gevşet, tekeri milden çek.",
         "Motoru brakete tutan vidaları sök, motoru çıkar.",
         "Kural: kameradan başka sensör yok. Enkoder de sensördür; bu motorlar kullanılmaz."),
       A("JGB37 motorları tak",
         "Motorun etiketinde 12 V ve 320 RPM (ya da sipariş ettiğin değer) yazdığını kontrol et.",
         "Motor uçlarına ≈25 cm kırmızı ve siyah kablo lehimle. Motorun gövdesinde + işareti varsa kırmızıyı oraya; yoksa önemli değil, yön yazılımdan düzeltilir.",
         "Motoru eski motorun yerine aynı vidalarla tak, tekeri D kesitli mile oturt, vidasını sık.",
         "Kabloların ucuna maskeleme bandıyla 'SOL' ve 'SAĞ' yaz (araca arkadan bakarken sol/sağ)."),
       A("Tekerleri dene",
         "Elinle çevir: teker sürtmeden dönmeli. Ön tekerleri sağa sola çevir: servo kolu takılmadan rahat hareket etmeli.")],
      ["Ölçüler not edildi, 20 × 30 × 25 cm içinde.", "İki JGB37 takılı, tekerler sağlam.", "Motor kabloları SOL / SAĞ etiketli."])

bolum(7, "Güç hattını şasiye yerleştir", "Bataryayı, ana kabloyu ve XT60 Y'leri yerleştir; her kolun voltajını ölç.", "1 saat",
      ["batarya", "guvenlik", "kablolar"],
      ["Multimetre", "Cırt cırt bant", "Kablo bağı"],
      [A("Bataryayı yerleştir",
         "Bataryayı alt katın ortasına koy, cırt cırt bantla sabitle. XT60 fişi kolay sökülecek yöne baksın.",
         "2200 ve 4200 mAh'ı ayrı ayrı yerleştirip dene: hangisi rahat sığıyor, not al.",
         "Şimdilik bataryayı takma."),
       A("Ana kabloyu ve Y'leri yerleştir",
         "Ana kabloyu bataryanın yanına koy. Şalteri şimdilik geçici olarak bantla; kontrol paneli 11. bölümde.",
         "Ana kablonun çıkışına 1. XT60 Y'yi tak. Y'nin bir çıkışına 2. XT60 Y'yi tak. Böylece 3 boş çıkış olur: motor, Jetson, UBEC.",
         sema="guc"),
       A("Voltajı ölç (cihazlar takılı değilken)",
         "Ana şalter kapalı. Bataryayı tak.",
         "Ana şalteri aç. Multimetreyle her boş Y çıkışını ölç: 11,1–12,6 V görmelisin. − işareti görürsen probları ters tutmuşsundur.",
         "Ana şalteri kapat: hiçbir çıkışta voltaj olmamalı.",
         "Bataryayı çıkar.",
         uyari="Voltaj yoksa sigortayı kontrol et. Sigorta yandıysa (ortasındaki tel kopuk) bir yerde kısa devre vardır: yenisini takmadan önce bul.")],
      ["Batarya sabit.", "Üç kolda da 11–12,6 V var, şalter kapalıyken 0 V.", "Batarya çıkarıldı."])

bolum(8, "Motor sürücüyü bağla", "1. araçta Pololu, 2. araçta iki BTS7960: güç, motor ve sinyal kabloları.", "1–2 saat",
      ["pololu", "bts", "seviye", "pico"],
      ["Küçük düz tornavida (klemens vidası)", "Dişi-dişi jumper kablolar", "Aralayıcı (M3) ve vida"],
      [A("1. araç: Pololu'yu yerleştir ve güç bağla",
         "Pololu'yu alt kata, motorlara yakın, aralayıcılarla sabitle. Karta metal değmesin.",
         "Motor kolu kablosu: kırmızı → VIN, siyah → GND klemensi. Vidayı sık, kabloyu çekip dene.",
         "Sol motor → M1A ve M1B. Sağ motor → M2A ve M2B."),
       A("1. araç: Pico → Pololu sinyal kabloları",
         "Dişi-dişi jumper ile şemadaki sırayla bağla. Numaralar şemadaki kablolarla aynı.",
         "EN/DIAG ve CS pinleri boş kalır: EN hatları kartın içinde VDD'ye çekilidir, bu yüzden VDD mutlaka 3V3'e bağlanır. Seviye dönüştürücü yok: kart 2,1 V üstünü 'yüksek' sayar, Pico'nun 3,3 V'u yeter.",
         sema="pololu",
         tablo=[["No", "Pico pini", "Pololu pini", "Görev"], ["1", "GP2 (4)", "M1INA", "Sol motor yönü"], ["2", "GP3 (5)", "M1INB", "Sol motor yönü"],
                ["3", "GP4 (6)", "M1PWM", "Sol motor hızı"], ["4", "GP6 (9)", "M2INA", "Sağ motor yönü"], ["5", "GP7 (10)", "M2INB", "Sağ motor yönü"],
                ["6", "GP8 (11)", "M2PWM", "Sağ motor hızı"], ["7", "3V3(OUT) (36)", "VDD", "Mantık beslemesi"], ["8", "GND (38)", "GND", "Ortak toprak"]]),
       A("2. araç: BTS7960'ları yerleştir ve güç bağla",
         "İki BTS7960'ı yan yana sabitle; soğutucuların üstü açık kalsın. Kartları 'SOL' ve 'SAĞ' diye etiketle.",
         "Motor kolundaki üçüncü XT60 Y'nin iki çıkışından: + → B+, − → B− (her iki kart).",
         "Sol motor → sol kartın M+ ve M−. Sağ motor → sağ kartın M+ ve M−.",
         sema="bts_guc"),
       A("2. araç: Pico → seviye dönüştürücü → BTS7960 sinyal kabloları",
         "Önce besleme: Pico 3V3(OUT) (36) → iki dönüştürücünün LV pini. Pico VBUS (40) → iki dönüştürücünün HV pini ve iki BTS kartının VCC pini. Pico GND → bütün GND pinleri.",
         "Sonra sinyaller: şemadaki sırayla.",
         "R_IS ve L_IS boş kalır.",
         sema="bts",
         tablo=[["Pico pini", "Dönüştürücü", "BTS7960 pini"], ["GP2 (4)", "1: LV1 → HV1", "Sol RPWM"], ["GP3 (5)", "1: LV2 → HV2", "Sol LPWM"],
                ["GP4 (6)", "1: LV3 → HV3", "Sol R_EN + L_EN"], ["GP6 (9)", "2: LV1 → HV1", "Sağ RPWM"], ["GP7 (10)", "2: LV2 → HV2", "Sağ LPWM"],
                ["GP8 (11)", "2: LV3 → HV3", "Sağ R_EN + L_EN"], ["3V3(OUT) (36)", "1 ve 2: LV", "—"], ["VBUS (40)", "1 ve 2: HV", "İki kartın VCC"],
                ["GND", "1 ve 2: her iki GND", "İki kartın GND"]],
         uyari="VBUS 5 V'tur. Pico'nun GP pinlerine asla doğrudan 5 V gelmemeli; 5 V yalnızca dönüştürücünün HV tarafına ve kartların VCC'sine gider.")],
      ["Motor kabloları sürücüye sıkı bağlı.", "Sinyal kabloları tabloyla tek tek karşılaştırıldı.", "Pico'daki SURUCU ayarı karta uygun."])

bolum(9, "Servo ve UBEC", "UBEC'i 6,0 V'a ayarla, ölç, sonra servoyu bağla.", "30 dk",
      ["ubec", "servo", "pico"],
      ["Multimetre", "Erkek-dişi jumper kablolar"],
      [A("UBEC'i ayarla ve ölç",
         "UBEC'in üzerindeki ya da kutusundaki voltaj seçimini 6,0 V yap.",
         "UBEC'in XT60 fişini Y'nin boş çıkışına tak. Bataryayı tak, ana şalteri aç.",
         "UBEC çıkış fişinde + ile − arasını ölç: 5,9–6,1 V olmalı.",
         "Ana şalteri kapat, bataryayı çıkar.",
         uyari="7 V'tan yüksek görürsen servoyu bağlama; ayarı düzelt. Servo bataryaya doğrudan asla bağlanmaz."),
       A("Servoyu bağla",
         "Servo fişinin 3 kablosu: açık renk (turuncu/sarı/beyaz) sinyal, ortadaki kırmızı +, koyu renk (kahve/siyah) −.",
         "Erkek-dişi jumper'larla: sinyal → Pico GP15 (20). + → UBEC +. − → UBEC −.",
         "Pico GND (18) → UBEC − (ortak toprak).",
         sema="servo")],
      ["UBEC çıkışı 6,0 V ölçüldü.", "Servo sinyali GP15'te.", "Pico GND ile UBEC − birleşik."])

bolum(10, "Jetson, Pico ve kamerayı yerleştir", "Üst katı kapat, Jetson'u, Pico'yu ve kamerayı sabitle, USB'leri tak.", "1–2 saat",
      ["jetson", "pico", "kamera", "kablolar"],
      ["Aralayıcı seti", "Çift taraflı köpük bant", "Kablo bağı", "3B yazıcı (kamera direği)"],
      [A("Üst katı kapat",
         "Bütün kabloları üst kattaki deliklerden geçir. Üst plakayı ara direklere vidala.",
         "Kabloları kablo bağıyla topla: tekere ve direksiyon koluna değmesin."),
       A("Jetson'u sabitle",
         "Jetson'u üst katın ortasına, aralayıcılarla vidala. Fanın üstü açık kalsın.",
         "M3 aralayıcı Jetson'un deliklerine girmezse M2.5 aralayıcı kullan; zorlama.",
         "Jetson kolundaki DC fişi Jetson'un DC IN girişine tak (araçta 19 V adaptör kullanılmaz).",
         sema="jetson"),
       A("Pico'yu sabitle",
         "Pico'yu Jetson'un yanına çift taraflı köpük bantla yapıştır (alttaki lehimler plakaya değmesin).",
         "Micro USB kablosuyla Jetson'un bir USB-A portuna bağla. Pico'nun gücü bu kablodan gelir."),
       A("Kamerayı tak",
         "3B baskı kamera direğini üst katın önüne vidala. Kamerayı öne ve biraz yere bakacak şekilde vidala.",
         "USB kablosunu Jetson'un bir USB-A portuna tak, kabloyu direğe kablo bağıyla tuttur.",
         "QR kodu gövdede görünür yere yapıştır.",
         uyari="Kamera açısı kalibrasyondan sonra değişirse kalibrasyon yeniden yapılır. Vidaları iyi sık.")],
      ["Jetson, Pico ve kamera sabit.", "Kablolar tekere değmiyor.", "Araç 20 × 30 × 25 cm içinde."])

bolum(11, "Kontrol paneli: şalterler, buton, LED", "İki şalteri, başlat butonunu ve LED'i kolay ulaşılan panele tak.", "1 saat",
      ["guvenlik", "baslat", "pico"],
      ["3B baskı kontrol paneli", "Dişi jumper kablolar"],
      [A("Paneli hazırla",
         "Paneli 3B yazıcıda bas: iki şalter için şalterin satıcı sayfasındaki delik ölçüsüne göre dikdörtgen delik, buton için 16 mm yuvarlak delik, LED için 5 mm delik.",
         "Şalterlerin üstüne etiket yapıştır: 'ANA' ve 'MOTOR'."),
       A("Şalterleri yerleştir",
         "Ana şalteri ve motor kesme şalterini panele bastırarak oturt.",
         "Kabloların gerilmediğinden emin ol."),
       A("Buton ve LED'i bağla",
         "Butonun bir ayağı → Pico GP16 (21). Diğer ayağı → GND.",
         "LED: GP17 (22) → 330 Ω → uzun bacak. Kısa bacak → GND.",
         sema="buton",
         uyari="Başlat butonu 50 puan değerinde. Hakemin kolayca basabileceği yerde olmalı.")],
      ["İki şalter etiketli ve yerinde.", "Buton GP16'da, LED GP17'de."])

bolum(12, "İlk enerji ve donanım testi", "Kısa devre yok mu bak, sırayla enerji ver, her parçayı programla dene.", "1 saat",
      ["batarya", "jetson", "pico"],
      ["Multimetre", "Aracı tekerleri havada tutacak bir kutu"],
      [A("Enerji vermeden önce",
         "Aracı bir kutunun üstüne koy: tekerler havada olsun.",
         "Batarya takılı değilken: ana kablonun giriş fişinde + ile − arasını bip modunda ölç. Ötmemeli."),
       A("Sırayla enerji ver",
         "İki şalter kapalı. Bataryayı tak.",
         "Ana şalteri aç. Jetson açılmalı, fan dönmeli. Pico'nun üzerindeki küçük LED bir kez yanıp sönebilir.",
         "Motor kesme şalteri şimdilik kapalı kalsın."),
       A("Donanım testini çalıştır",
         "Dizüstünden ssh ile bağlan (4. bölüm) ya da Jetson'a ekran-klavye tak.",
         "Testin motor kısmına gelince motor kesme şalterini aç.",
         kod="""cd ~/otonomclaude/kod/jetson
python3 test_donanim.py""",
         uyari="Test kamera, LED, buton, direksiyon, motorlar ve güvenlik durdurmasını sırayla dener. Bir parça ters çalışırsa aşağıdaki tabloya bak."),
       A("Ters çalışanı düzelt",
         "Düzeltmeler Pico'daki main.py'nin en üstündeki satırlarda yapılır (Thonny ya da mpremote ile, 4. ve 5. bölüm).",
         tablo=[["Belirti", "Düzeltme (main.py)"], ["Sol teker geri dönüyor", "SOL_MOTOR_TERS = True"], ["Sağ teker geri dönüyor", "SAG_MOTOR_TERS = True"],
                ["Direksiyon ters", "SERVO_TERS = True"], ["Tekerler düz değil", "Thonny Shell'de P 1450, P 1550 dene; düz olan sayıyı SERVO_ORTA_US'e yaz"],
                ["Motor hiç dönmüyor", "SURUCU doğru mu? Shell'de ? yaz. Motor kesme şalteri açık mı?"],
                ["Jetson yeniden başlıyor", "Batarya zayıf olabilir (10,5 V altı). Şarj et; yine olursa bize yaz."]]),
       A("Bataryaları karşılaştır",
         "Aynı testleri 2200 ve 4200 mAh ile yap. Hangisinin daha rahat sığdığını, aracın ağırlığını ve bir şarjla kaç dakika çalıştığını not al.",
         "Yarışta hangi bataryanın kullanılacağına bu ölçülere göre karar ver.")],
      ["Kısa devre yok.", "Jetson bataryayla açılıyor.", "test_donanim.py bütün adımları geçti.", "Tekerler düz, yönler doğru."])

bolum(13, "Kumanda ile sürüş (yalnız geliştirme)", "FlySky alıcıyı eşle, Pico'ya bağla, aracı elle sür.", "1 saat",
      ["flysky", "seviye", "pico"],
      ["4 kalem pil (AA, kumanda için)", "Dişi-dişi jumper", "Alıcıyla gelen bind kablosu"],
      [A("Kumandayı hazırla",
         "Kumandaya 4 kalem pil tak, aç.",
         "Menüye girmek için OK tuşuna basılı tut. Menü adları kumandanın yazılım sürümüne göre biraz farklı olabilir.",
         "System setup → RX setup → Output mode: Serial kısmını i-BUS yap. Kaydetmek için CANCEL tuşuna basılı tut.",
         "Functions setup → Aux. channels: Channel 5 kaynağını SwA anahtarı yap. CANCEL'e basılı tutarak kaydet."),
       A("Alıcıyı eşle (bind)",
         "Bind kablosunu alıcının B/VCC pinine tak.",
         "Alıcıya güç ver (bir sonraki adımdaki bağlantıyla, Pico USB'den beslenirken). Alıcının ışığı hızlı yanıp söner.",
         "Kumanda kapalıyken BIND KEY tuşuna basılı tut ve kumandayı aç. Alıcının ışığı sürekli yanınca eşleşme tamam.",
         "Bind kablosunu çıkar, alıcının ve kumandanın gücünü kapatıp aç."),
       A("Alıcıyı Pico'ya bağla",
         "Alıcının iBUS SERVO çıkışından 3 kablo: − (GND), + (5 V), S (sinyal).",
         "Sinyal seviye dönüştürücüden geçer: S → HV1, LV1 → Pico GP1 (2). 2. araçta dönüştürücü 1'in boş 4. kanalını kullan.",
         sema="flysky",
         uyari="Alıcının sinyalini doğrudan Pico'ya bağlama; dönüştürücü Pico'yu korur."),
       A("Arıza güvenliğini (failsafe) ayarla",
         "Functions setup → Failsafe: Channel 5'i aç, SwA anahtarını yukarı (kapalı) konuma getir, CANCEL'e basılı tutarak kaydet.",
         "Böylece kumanda sinyali kesilirse alıcı 'kumanda kapalı' gönderir. Pico ayrıca 0,1 sn sinyal gelmezse aracı durdurur."),
       A("Tekerler havadayken dene",
         "Thonny Shell'de ? yaz: kumanda=var ve CH1, CH2, CH5 sayıları görünmeli. Cubukları oynat: sayılar 1000–2000 arası değişmeli.",
         "SwA anahtarını aşağı indir: kumanda modu açılır (mod=1). Sağ çubuk ileri-geri: hız; sağa-sola: direksiyon.",
         "Kumandayı kapat: tekerler 0,1 sn içinde durmalı. Durmuyorsa aracı yere indirme; failsafe ayarını tekrar yap.",
         "Hız sınırı main.py'de KUMANDA_MAKS_HIZ (başta 50). Yerde ilk sürüşü düşük hızla yap.",
         uyari="Kural: yarışta araçta kablosuz alıcı olmayacak. Yarıştan önce alıcıyı ve kablolarını sök. Kod alıcı yokken normal çalışır.")],
      ["? komutunda kumanda=var.", "SwA aşağıdayken araç kumandayla sürülüyor.", "Kumanda kapanınca araç duruyor."])

bolum(14, "Pist ve yazılım: aracı otonom çalıştır", "Kamerayı kalibre et, renkleri ve tabelaları öğret, pistte dene, yarışmaya hazırla.", "Yarışmaya kadar",
      ["kamera", "jetson", "baslat"],
      ["Bant ve metre (kalibrasyon için)", "Yerel test pisti", "Ekran (pencereleri görmek için)"],
      [A("Kamerayı kalibre et",
         "Kameranın tam altındaki noktayı yere işaretle.",
         "Dört noktaya bant yapıştır: 20 cm sol + 30 cm ileri, 20 cm sağ + 30 cm ileri, 20 cm sağ + 80 cm ileri, 20 cm sol + 80 cm ileri.",
         "Dört noktaya sırayla tıkla, s tuşuna bas. Kuşbakışı pencerede şeritler paralel görünmeli.",
         kod="cd ~/otonomclaude/kod/jetson\npython3 kalibrasyon.py"),
       A("Renkleri ve tabelaları öğret (yarışma salonunda tekrarla)",
         "Renk ayarında çıkan sayıları ayarlar.py'deki ilgili satıra yaz (VS Code ile).",
         "Her tabeladan 2–3 şablon kaydet.",
         kod="""python3 renk_ayar.py turuncu     # sari, kirmizi, yesil, mavi, beyaz
python3 sablon_kaydet.py yaya    # hemzemin, tumsek, sollama_serbest, cikmaz_yol, park"""),
       A("Pistte dene",
         "Butona bas: araç yeşil ışığı bekler, sonra gider. Ekran açıkken q tuşu programı kapatır.",
         "Hızları ve mesafeleri ayarlar.py'de küçük adımlarla değiştir, her değişiklikten sonra dene.",
         kod="""python3 ana.py --goster           # ne gördüğünü ve kararını ekranda gösterir
python3 ana.py --goster --kayit   # ayrıca kayit/ klasörüne yazar"""),
       A("Yarışma modu (Jetson açılınca kendiliğinden başlasın)",
         kod="""sudo cp otonom.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable otonom.service""",
         uyari="Kapatmak için: sudo systemctl disable --now otonom.service"),
       A("Yarış öncesi kontrol listesi",
         "Wi-Fi kartı takılı değil (zarfta, hakeme gösterilebilir).",
         "Ethernet kablosu, USB-C kablosu ve FlySky alıcısı sökülü.",
         "Batarya dolu (12,4 V üstü). Yedek batarya çantada dolu.",
         "Araç 20 × 30 × 25 cm kutuya sığıyor, teker çapı 10 cm'den küçük.",
         "Ana şalter açılınca program kendiliğinden başlıyor, LED yanıyor; butona basınca araç ışığı bekliyor.")],
      ["Kalibrasyonda şeritler paralel.", "Renk ve tabela şablonları kaydedildi.", "Yerel pistte bir tur tamamlandı.", "Servis açılışta başlıyor.",
       "Yarış öncesi kontrol listesi tamam."])


# ---------------------------------------------------------------------
def kart_parca(k, R):
    ad, img, etiket, link, tani = PARCA[k]
    return ('<div class="pk"><img src="{R}{img}" alt="{ad}" loading="lazy"><div><b>{ad}</b><span class="et">{et}</span><p>{tani}</p>'
            '<a href="{link}" target="_blank" rel="noopener">Gerçek fotoğraf (satıcı / üretici sayfası) ↗</a></div></div>').format(
        R=R, img=img, ad=e(ad), et=e(etiket), tani=e(tani), link=e(link))


def tablo_html(t):
    bas = "".join("<th>%s</th>" % e(c) for c in t[0])
    sat = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % e(c) for c in r) for r in t[1:])
    return '<div class="scroll"><table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (bas, sat)


def yap(sayfa, hero, docs):
    semalar = sema.hepsi()
    R = "../"
    for i, b in enumerate(B):
        adim = []
        for j, a in enumerate(b["adimlar"]):
            ic = "<ol class='steps'>%s</ol>" % "".join("<li>%s</li>" % e(m) for m in a["m"]) if a["m"] else ""
            if a["resim"]:
                ic += '<figure class="foto"><img src="%s%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % (R, a["resim"][0], e(a["resim"][1]), e(a["resim"][1]))
            if a["sema"]:
                ic += ('<figure class="semakap">%s<figcaption><button type="button" class="btn ghost tekrar">▶ Kabloları yeniden çiz</button> '
                       'Şema ölçekli değildir; pin adlarını kartın üzerindeki yazıdan oku.</figcaption></figure>') % semalar[a["sema"]]
            if a["tablo"]:
                ic += tablo_html(a["tablo"])
            if a["kod"]:
                ic += '<div class="term"><pre>%s</pre></div>' % e(a["kod"])
            if a["uyari"]:
                ic += '<div class="box warn"><h3><span class="ic">!</span>Dikkat</h3><p>%s</p></div>' % e(a["uyari"])
            adim.append('<section class="ka-adim" id="a%d"><h2><span class="an">%d.%d</span>%s</h2>%s</section>' % (j + 1, b["no"], j + 1, e(a["b"]), ic))
        kontrol = "".join('<li><label><input type="checkbox" data-k="k%d-%d"> %s</label></li>' % (b["no"], k, e(x)) for k, x in enumerate(b["kontrol"]))
        parca = "".join(kart_parca(k, R) for k in b["parcalar"])
        alet = "".join("<li>%s</li>" % e(x) for x in b["aletler"])
        once = ('<a href="%02d.html"><small>← Bölüm %d</small>%s</a>' % (b["no"] - 1, b["no"] - 1, e(B[i - 1]["baslik"]))) if i else '<a href="../kilavuz.html"><small>← Kılavuz</small>Bütün bölümler</a>'
        sonra = ('<a class="next" href="%02d.html"><small>Bölüm %d →</small>%s</a>' % (b["no"] + 1, b["no"] + 1, e(B[i + 1]["baslik"]))) if i + 1 < len(B) else '<a class="next" href="../kilavuz.html"><small>Bitti →</small>Kılavuza dön</a>'
        icindekiler = "".join('<a href="#a%d">%d.%d %s</a>' % (j + 1, b["no"], j + 1, e(a["b"])) for j, a in enumerate(b["adimlar"]))
        govde = hero(b["baslik"], e(b["kisa"]) + " <b>Süre: %s</b>" % e(b["sure"]), "Bölüm %d / %d" % (b["no"], len(B)),
                     '<div class="crumb"><a href="../kilavuz.html">← Kılavuz</a></div>')
        govde += """<section class="band"><div class="wrap ka">
<aside class="ka-yan"><div class="box"><h3><span class="ic">≡</span>Bu bölümde</h3><nav class="ka-ic">{ic}</nav></div>
<div class="box"><h3><span class="ic">🔧</span>Aletler</h3><ul class="ka-alet">{alet}</ul></div></aside>
<div class="ka-ana">
<div class="box"><h3><span class="ic">▣</span>Bu bölümde gerekenler</h3><div class="pkler">{parca}</div></div>
{adim}
<div class="box ok"><h3><span class="ic">✓</span>Bölüm bitti mi? Kontrol listesi</h3><ul class="ka-kontrol">{kontrol}</ul>
<p class="small">İşaretler bu tarayıcıda saklanır. Hepsi işaretli değilse sonraki bölüme geçme.</p></div>
<nav class="pager">{once}{sonra}</nav>
</div></div></section>""".format(ic=icindekiler, alet=alet, parca=parca, adim="".join(adim), kontrol=kontrol, once=once, sonra=sonra)
        sayfa("kilavuz/%02d.html" % b["no"], "Kılavuz %d: %s" % (b["no"], b["baslik"]), b["kisa"], govde, "kilavuz.html", BETIK)

    kart = "".join('<a class="card ka-kart" href="kilavuz/%02d.html" data-no="%d"><div class="in"><span class="badge">Bölüm %d · %s</span><h3>%s</h3><p>%s</p>'
                   '<span class="ilerleme" data-b="%d" data-n="%d"></span><span class="more">Başla →</span></div></a>'
                   % (b["no"], b["no"], b["no"], e(b["sure"]), e(b["baslik"]), e(b["kisa"]), b["no"], len(b["kontrol"])) for b in B)
    govde = hero("Adım adım kurulum kılavuzu", "Kutudan çıkan parçadan pistte giden araca: 14 bölüm, <b>bu sırayla</b>. Her bölümde parçanın resmi, gerçek fotoğrafının bağlantısı, "
                 "bağlantı noktaları, hareketli kablo şeması ve kontrol listesi var. Bir bölümün kontrol listesi bitmeden sonrakine geçme.", "Kılavuz")
    govde += """<section class="band"><div class="wrap">
<div class="box warn"><h3><span class="ic">!</span>Başlamadan önce</h3><p>Montaj boyunca batarya takılı olmasın; yalnızca ölçüm ve testte tak. İki araç aynı sırayla kurulur; tek fark motor sürücüdür
(1. araç Pololu VNH5019, 2. araç iki BTS7960). Şemalar ölçekli değildir: her zaman kartın üzerindeki yazıyla karşılaştır.</p></div>
<div class="grid g3">{k}</div>
<p class="small" style="margin-top:18px">Resimler: Pico fotoğrafı Raspberry Pi Ltd (CC BY-SA 4.0). Diğerleri 3B çizimdir; gerçek fotoğraflar için her parçanın altındaki satıcı/üretici bağlantısına bas.</p>
</div></section>""".format(k=kart)
    sayfa("kilavuz.html", "Kurulum kılavuzu", "Otonom aracın adım adım kurulum kılavuzu: lehim, Jetson, Pico, kablolama, kumanda, pist.", govde, "kilavuz.html", BETIK)
    return len(B)


BETIK = """<script>
(function(){
 document.querySelectorAll('input[data-k]').forEach(function(c){var k='kv-'+c.dataset.k;try{c.checked=localStorage.getItem(k)==='1'}catch(e){}
  c.addEventListener('change',function(){try{localStorage.setItem(k,c.checked?'1':'0')}catch(e){}});});
 document.querySelectorAll('.ilerleme').forEach(function(s){var b=s.dataset.b,n=+s.dataset.n,t=0;for(var i=0;i<n;i++){try{if(localStorage.getItem('kv-k'+b+'-'+i)==='1')t++}catch(e){}}
  s.textContent=t===n?'✓ Tamamlandı':(t+' / '+n+' kontrol');if(t===n)s.classList.add('tam');});
 document.querySelectorAll('.tekrar').forEach(function(b){b.addEventListener('click',function(){var f=b.closest('figure'),s=f.querySelector('svg'),y=s.cloneNode(true);s.replaceWith(y);});});
})();
</script>"""

CSS = sema.CSS + """
.ka{display:grid;grid-template-columns:270px minmax(0,1fr);gap:28px;align-items:start}
.ka-yan{position:sticky;top:84px}.ka-ic a{display:block;padding:6px 0;border-bottom:1px dashed var(--line);font-size:14.5px;text-decoration:none}
.ka-alet{margin:0;padding-left:18px;font-size:14.5px}.ka-alet li{margin:4px 0}
.ka-adim{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:22px 24px;margin-bottom:18px;box-shadow:var(--sh);scroll-margin-top:84px}
.ka-adim li,.ka-adim p,.pk p{overflow-wrap:anywhere}
.ka-adim h2{font-size:21px;display:flex;gap:12px;align-items:center;margin:0 0 10px}
.ka-adim .an{background:var(--navy);color:#fff;border-radius:10px;padding:3px 10px;font-size:15px}
.ka-adim .scroll,.ka-adim .term,.ka-adim .semakap,.ka-adim .box{margin-top:14px}
.semakap{margin:14px 0 0}.semakap figcaption,.foto figcaption{font-size:13.5px;color:var(--muted);margin-top:8px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.foto{margin:14px 0 0}.foto img{max-width:640px;width:100%;border-radius:14px;background:#000}
.pkler{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(260px,100%),1fr));gap:12px}
.ka-ana,.ka-yan{min-width:0}.ka-adim .term{max-width:100%;overflow-x:auto}.ka-adim .term pre{overflow-x:auto;white-space:pre}
.pk{display:flex;gap:12px;border:1px solid var(--line);border-radius:14px;padding:10px;background:#fbfcfe}
.pk img{width:92px;height:92px;object-fit:cover;border-radius:10px;flex:none;background:#e2e8f0}
.pk b{display:block;font-size:15px}.pk .et{display:inline-block;font-size:11.5px;color:#64748b;background:#eef2f7;border-radius:6px;padding:1px 6px;margin:3px 0}
.pk p{font-size:13.5px;margin:2px 0 4px;color:#334155}.pk a{font-size:13px;font-weight:600}
.ka-kontrol{list-style:none;padding:0;margin:0}.ka-kontrol li{padding:7px 0;border-bottom:1px dashed var(--line)}
.ka-kontrol input{width:20px;height:20px;vertical-align:-4px;margin-right:6px}
.box.ok{background:#f0fdf4;border-color:#bbf7d0}
.ilerleme{display:inline-block;font-size:13px;font-weight:700;color:#64748b;margin:6px 0}.ilerleme.tam{color:#15803d}
@media (max-width:900px){.ka{grid-template-columns:1fr}.ka-yan{position:static}.ka-ic{display:none}.ka-adim{padding:16px}.pk img{width:72px;height:72px}}"""


def kb_yaz(yol):
    """Kilavuzu asistanin bilgi bankasi icin duz metne yazar (tools/kb/06-kilavuz.md)."""
    o = ["# Adım adım kurulum kılavuzu (14 bölüm)\n", "Sitede: kilavuz.html. Bölümler bu sırayla yapılır.\n"]
    for b in B:
        o.append("\n## Bölüm %d: %s\n\n%s Süre: %s.\n" % (b["no"], b["baslik"], b["kisa"], b["sure"]))
        o.append("\nAletler: %s.\n" % ", ".join(b["aletler"]))
        for j, a in enumerate(b["adimlar"]):
            o.append("\n### %d.%d %s\n" % (b["no"], j + 1, a["b"]))
            for m in a["m"]:
                o.append("- %s\n" % m)
            if a["tablo"]:
                t = a["tablo"]
                o.append("\n| %s |\n|%s|\n" % (" | ".join(t[0]), "---|" * len(t[0])))
                for r in t[1:]:
                    o.append("| %s |\n" % " | ".join(r))
            if a["kod"]:
                o.append("\n```bash\n%s\n```\n" % a["kod"])
            if a["uyari"]:
                o.append("\nDikkat: %s\n" % a["uyari"])
        o.append("\nKontrol listesi: %s\n" % " · ".join(b["kontrol"]))
    with open(yol, "w", encoding="utf-8") as f:
        f.write("".join(o))
