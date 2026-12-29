# Adım adım kurulum kılavuzu (Bölüm 0–15)
Sitede: kilavuz.html. Bölümler bu sırayla yapılır.

## Bölüm 0: Önce bunu oku: araç nasıl çalışır?

Hangi parça ne işe yarar, kod nedir, hangi kod hangi karta gider. Hiç bilmiyorsan buradan başla. Süre: 20 dk okuma.

Aletler: Sadece bu sayfa.

### 0.1 Aracın 4 ana parçası
- Aracı bir insana benzet: gözü, beyni, sinir sistemi ve kasları var.

| İnsanda | Araçta | Ne yapar |
|---|---|---||
| Göz | Arducam kamera | Önündeki yolu, şeritleri, tabelaları, ışığı görür. Kurala göre araçtaki tek sensör budur. |
| Beyin | Jetson Orin Nano | Kameranın görüntüsünü saniyede 30 kez inceler ve karar verir: 'biraz sağa dön, yavaşla, dur'. |
| Omurilik | Raspberry Pi Pico | Jetson'un kararını alır, motorlara ve direksiyona elektrik sinyali olarak iletir. Butonu ve LED'i de o yönetir. |
| Kaslar | Motor sürücü + motorlar + servo | Motor sürücü bataryanın gücünü motorlara verir. Servo ön tekerleri sağa-sola çevirir. |
| Kalp | Li-Po batarya | Hepsine enerji verir. Sigorta ve şalterler bu enerjiyi güvenli hale getirir. |

Neden: Bu tabloyu kafanda tut. Bir şey çalışmazsa 'göz mü, beyin mi, omurilik mi, kas mı?' diye düşünerek sorunu hızlıca bulursun.

### 0.2 Neden iki ayrı bilgisayar var (Jetson ve Pico)?
- Jetson çok güçlüdür ama motor sürmek için gereken hızlı, kesintisiz sinyalleri üretmeye uygun değildir; ayrıca bir an takılırsa araç kontrolsüz kalabilir.
- Pico küçük ve basittir; görüntü işleyemez ama motor sinyalini hiç aksatmadan üretir.
- İkisi bir USB kablosuyla konuşur. Jetson her karede Pico'ya tek satır yazar: S 60 -20 (hız %60, direksiyon biraz sola).
- Jetson 0,2 saniye boyunca bir şey yazmazsa Pico motorları kendiliğinden durdurur. Buna güvenlik kilidi diyoruz.

Neden: Böylece Jetson donsa ya da kablo çıksa bile araç duvara gitmez; kendi kendine durur.

### 0.3 Kod nedir? Ben kod yazacak mıyım?
- Kod, bilgisayara ne yapacağını adım adım söyleyen yazıdır. Bu araçta Python dili kullanılır.
- Kodlar hazır ve test edildi (bilgisayarda 28 test geçiyor). Sen sıfırdan kod yazmayacaksın.
- Senin işin: hazır kodu doğru karta kopyalamak ve birkaç ayar satırındaki sayıyı kendi aracına göre değiştirmek.
- Ayar satırı şuna benzer: SURUCU = "VNH5019". Eşittir işaretinin sağındaki değeri değiştirirsin, solundakine dokunmazsın.

Neden: Kod çalışan bir motor gibidir; ayar satırları onun düğmeleridir. Motoru sökmeden düğmelerle aracına uydurursun.

### 0.4 Hangi kod hangi karta gider?

| Kart | Kod | Nasıl yüklenir | Hangi program | Bölüm |
|---|---|---|---|---||
| Raspberry Pi Pico | Tek dosya: main.py | Okul bilgisayarına USB ile takılır, dosya Pico'nun içine kaydedilir | Thonny | 5 |
| Jetson Orin Nano | Bir klasör: kod/jetson (ana.py ve diğerleri) | Jetson internete bağlanıp kodu GitHub'dan kendisi indirir (git clone) | Terminal, VS Code | 3, 4, 14 |

Neden: Pico'nun kodu Pico'nun içinde, Jetson'un kodu Jetson'un diskinde durur. Biri diğerinin kodunu çalıştırmaz.

### 0.5 Kodları nereden alırım?
- Kodların hepsi sitede: üst menü → Kodlar → 'Kodları indir (ZIP)'. ZIP içinde otonom-arac-kod klasörü var: pico/main.py ve jetson/ klasörü.
- Jetson'a ZIP indirmene gerek yok: Bölüm 3'teki git clone komutu kodu doğrudan indirir.
- Kod değişirse (biz düzeltme yaparsak) Jetson'da git pull yazman yeter (Bölüm 4).

### 0.6 Kılavuzun sırası ve kuralı
- Bölümleri sırayla yap. Her bölümün sonunda kontrol listesi var; hepsi işaretlenmeden sonraki bölüme geçme.
- Her adımda 'Ne yapıyorum' maddeleri, 'Neden?' kutusu (mavi) ve 'Dikkat' kutusu (turuncu) var. Turuncu kutuyu mutlaka oku.
- Bir yerde takılırsan sağ alttaki 'Soru sor' düğmesine yaz ya da parçanın fotoğrafını çekip bize gönder.

Dikkat: Montaj boyunca batarya takılı olmasın. Yalnızca 'ölç' ya da 'test et' yazan adımlarda tak, bitince çıkar.

Kontrol listesi: Aracın 4 ana parçasını ve görevini biliyorum. · Pico'ya main.py, Jetson'a kod/jetson gideceğini biliyorum. · Sıradaki: Bölüm 1.

## Bölüm 1: Hazırlık: parçaları tanı, say ve iki araca ayır

Her parçayı bul, say, eksik var mı kontrol et, iki kutuya ayır. Süre: 1 saat.

Aletler: Multimetre, Küçük yıldız ve düz tornavida, Şasi kutusundan çıkan alyen anahtarları, Yan keski, Kablo soyucu (yoksa dikkatle maket bıçağı), Maskeleme bandı + kalem (etiket için).

### 1.1 Parçaları tanı
- Bütün kutuları aç, parçaları masaya yay. Aşağıdaki 'Bu bölümde gerekenler' kartlarında her parçanın resmi ve nasıl tanınacağı yazıyor.
- Çoğu parçanın üzerinde adı yazar: NVIDIA, Raspberry Pi Pico, VNH5019, BTS7960, Hobbywing, FlySky. Önce yazıya bak.
- Tanıdığın her parçaya maskeleme bandı yapıştırıp adını yaz.
- Emin olamadığın parçanın fotoğrafını çek, bize gönder.

Neden: Montajda 'bu ne?' diye durmamak için. Yanlış parçayı yanlış yere takmak (ör. 5 V'u 3,3 V'luk pine) kartı yakar.

### 1.2 Satın alınan parçaları say: hangi araca kaç tane
- Masadaki parçaları bu tabloyla tek tek say. 'Toplam' sütunu sipariş edilen adettir. Eksik çıkan satırı bir kağıda yaz.

| Parça | Toplam | 1. araç (Pololu) | 2. araç (BTS7960) | Yedek | Ne işe yarar |
|---|---|---|---|---|---||
| Hiwonder Ackermann şasi (servolu) | 2 | 1 | 1 | — | Gövde, tekerler, ön direksiyon servosu |
| Jetson Orin Nano Super kiti (+19 V adaptör) | 2 | 1 | 1 | — | Beyin. Adaptör yalnız masada kullanılır |
| 500 GB M.2 NVMe SSD (gelen: Kingston NV3) | 2 | 1 | 1 | — | Jetson'un diski |
| Arducam B0200 USB kamera | 2 | 1 | 1 | — | Göz |
| JGB37-520 motor (enkodersiz) | 6 | 2 | 2 | 2 | Arka tekerleri döndürür |
| Raspberry Pi Pico | 3 | 1 | 1 | 1 | Motor ve servo sinyali, buton, LED |
| Pololu Dual VNH5019 | 1 | 1 | — | — | 1. aracın motor sürücüsü (iki motor tek kart) |
| BTS7960 motor sürücü | 3 | — | 2 | 1 | 2. aracın motor sürücüsü (her motora bir kart) |
| 4 kanal seviye dönüştürücü | 5 | 1 (kumanda için) | 2 (+1 kumanda kanalı) | 2 | 3,3 V ↔ 5 V sinyal çevirir |
| ProFuse 3S 2200 mAh Li-Po | 3 | 1 | 1 | 1 | Yarış bataryası |
| Tinylab 3S 4200 mAh Li-Po | 2 | 1 | 1 | — | Deneme bataryası (uzun süre) |
| Hobbywing UBEC 5 A | 2 | 1 | 1 | — | Servoya 6 V verir |
| XT60 Y kablo (1 erkek, 2 dişi) | 6 | 2 | 3 | 1 | Batarya gücünü kollara böler |
| KCD1 şalter | 6 | 2 | 2 | 2 | Ana şalter + motor kesme şalteri |
| Bıçak sigorta yuvası | 6 | 2 | 2 | 2 | Ana hat (15 A) ve Jetson hattı (4 A) |
| 15 A bıçak sigorta | 6 | 1 | 1 | 4 | Ana hat koruması |
| 4 A bıçak sigorta | 5 | 1 | 1 | 3 | Jetson hattı koruması |
| 5,5 × 2,5 mm DC fiş | 4 | 1 | 1 | 2 | Bataryadan Jetson'a güç fişi |
| 16 mm metal buton | 4 | 1 | 1 | 2 | Başlat butonu (50 puan) |
| 52'li XT60 konnektör seti | 2 | 1 | 1 | — | XT60 fişler, kablo, makaron |
| 16 AWG silikon kablo (kırmızı 4 m, siyah 2 m) | 6 m | yarısı | yarısı | — | Güç kabloları |
| M3 aralayıcı seti / M3 vida seti | 1 / 1 | ortak | ortak | — | Kartları plakaya sabitler |
| Lehim seti, lehim teli, flux, LiPo çantası | 1'er | ortak | ortak | — | Lehim ve güvenli batarya saklama |
| FlySky FS-i6X kumanda + iA6B alıcı | 1 | sırayla | sırayla | — | Yalnız antrenmanda elle sürüş |

Neden: Montajın ortasında eksik parça çıkarsa iş durur. Şimdi sayarsan eksikleri baştan alırsın.

### 1.3 Takımda olması gerekenler (satın alınmadı, okulda var sayıldı)
- Bunları bul ve masaya koy. Yoksa listeye yaz, al.

| Parça | Kaç tane | Ne için | Yoksa |
|---|---|---|---||
| Li-Po balans şarj cihazı | 1 | Bataryaları şarj etmek | Mutlaka gerekli |
| Multimetre | 1 | Voltaj ve kısa devre ölçmek | Mutlaka gerekli |
| 128 GB microSD | 1 | Yalnız Jetson'un donanım yazılımı eskiyse | Çoğu zaman gerekmez |
| DisplayPort ekran ya da DP–HDMI adaptör + ekran | 1 | Jetson kurulumu (Jetson'da HDMI yok) | Mutlaka gerekli |
| USB klavye + fare | 1'er | Jetson kurulumu | Mutlaka gerekli |
| Micro USB kablo (veri destekli, 30 cm) | 3 | Pico ↔ bilgisayar / Jetson | Mutlaka gerekli |
| 1×40 erkek pin başlığı | 3 | Pico'lara lehimlenir (her Pico 1 şerit) | Mutlaka gerekli |
| Jumper kablo: dişi-dişi 40'lı paket | 1 | Pico ↔ sürücü sinyalleri | Mutlaka gerekli |
| Jumper kablo: erkek-dişi 40'lı paket | 1 | Servo ve alıcı fişleri | Mutlaka gerekli |
| Jumper kablo: erkek-erkek 40'lı paket | 1 | Servo + ve − (UBEC'e) | Mutlaka gerekli |
| Yeşil LED (5 mm) | 2 | Hazır ışığı | Mutlaka gerekli |

### 1.4 Eksik olan ve alınması gerekenler
- Siparişlerde aşağıdakiler yok. Okulda yoksa al. Hepsi ucuz ve elektronik mağazalarında bulunur.

| Parça | Kaç tane | Ne için | Neden şart |
|---|---|---|---||
| 330 Ω direnç (1/4 W) | 10'lu paket | LED'in önüne takılır | Dirençsiz LED Pico'nun pinini zorlar, LED yanar |
| USB bellek, 16 GB veya büyük | 1 | Jetson kurulum dosyası (Bölüm 3) | NVIDIA'nın resmi kurulum yolu bununla yapılır |
| USB-C ↔ USB-A veri kablosu | 1 | Dizüstünü Jetson'a bağlamak (Bölüm 4) | Jetson kutusundan çıkmaz; şarj-only kablo çalışmaz |
| Ethernet (ağ) kablosu | 1 | Jetson'u internete bağlamak | Wi-Fi kartını sökeceğiz; internet yalnız kabloyla |
| Kablo bağı (cırt / plastik) | 1 paket | Kabloları toplamak | Gevşek kablo tekere dolanır |
| Cırt cırt bant + çift taraflı köpük bant | 1'er | Batarya ve Pico sabitleme | Batarya virajda kayarsa kablo kopar |
| Kalem pil (AA) | 4 | FlySky kumanda | Kumanda pille çalışır |
| İzopropil alkol | 1 küçük şişe | Flux temizliği | Flux kalırsa zamanla pinleri bozar |

Neden: Bu parçalar küçük ama hiçbiri olmadan araç tamamlanmaz. Montaja başlamadan hepsini tamamla.

Dikkat: Sipariş listesindeki bir parça kutudan çıkmadıysa satıcıyla hemen iletişime geç. Parçanın adını ve sipariş numarasını not al.

### 1.5 İki kutu hazırla ve parçaları ayır
- Birine "1. araç · Pololu", diğerine "2. araç · BTS7960", üçüncüsüne "YEDEK" yaz.
- Yukarıdaki saydığın tablodaki '1. araç', '2. araç' ve 'Yedek' sütunlarına göre parçaları kutulara koy.
- Ortak parçalar (lehim seti, vida seti, kablo makarası) masada kalsın.

Neden: İki araç neredeyse aynıdır; tek fark motor sürücüdür. Parçalar karışırsa 1. aracın Pico'su 2. araca gider ve yanlış ayarla çalışır.

### 1.6 Bataryaları ölç ve güvene al
- Multimetrenin düğmesini V⎓ (düz çizgili V, DC volt) 20 V kademesine çevir. Siyah prob COM deliğinde, kırmızı prob V deliğinde olsun.
- Kırmızı probu bataryanın XT60 fişinin + yazan deliğine, siyahı − deliğine hafifçe değdir. İki probu birbirine değdirme.
- Ekranda 11,1–12,6 V arası görmelisin. Not al. 9 V'un altındaysa o bataryayı kullanma.
- Bütün bataryaları LiPo çantasına koy, fermuarını kapat.

Neden: Li-Po çok enerji taşır; kısa devre olursa saniyede yanar. Voltajı bilmek de bataryanın sağlam olup olmadığını gösterir.

Dikkat: Şişmiş, ezik ya da kokan bataryayı kullanma. Li-Po'yu gözetimsiz şarj etme; şarjı çantanın içinde, yanıcı olmayan bir yüzeyde yap.

### 1.7 Multimetreyi tanı (bütün kılavuzda kullanacaksın)
- V⎓ (DC volt): batarya ve çıkış voltajını ölçer.
- Bip (süreklilik, ses dalgası simgesi): iki nokta birbirine bağlı mı? Bağlıysa öter.
- Bip modunu dene: düğmeyi ses simgesine çevir, iki probu birbirine değdir: ötmeli.

Neden: Bip modu en çok kullanacağın şeydir: lehimin tuttuğunu ve + ile −'nin birbirine değmediğini (kısa devre olmadığını) bununla anlarsın.

### 1.8 Atölye kuralları
- Çalışma sırasında batarya hiçbir kabloya takılı olmasın.
- Kurşunlu lehim (63/37) kullanıyorsun: lehimden sonra ellerini yıka, masada yemek yeme, odayı havalandır.
- Her bağlantıdan sonra makaron geçir, çıplak metal kalmasın.
- Kartları tutmadan önce metal bir yüzeye dokun (statik elektriği boşalt).

Kontrol listesi: Bütün parçalar sayıldı, eksik listesi yazıldı. · 330 Ω direnç, USB bellek, USB-C kablo, Ethernet kablosu var. · Parçalar üç kutuya ayrıldı. · Bataryaların voltajı ölçüldü, hepsi 11,1 V'un üstünde ve çantada. · Multimetrenin bip modu çalışıyor.

## Bölüm 2: Lehim işleri (masa başında)

Pinleri, klemensleri, güç kablolarını ve dağıtım (Y) kablolarını araç dışında, masada hazırla. Süre: 4–5 saat.

Aletler: Havya (lehim seti), Tassol 63/37 1 mm lehim teli, RMA-223 flux, Makaron (52'li XT60 setinde var) + çakmak ya da sıcak hava, İzopropil alkol + kulak çubuğu (flux temizliği), Breadboard (varsa, pin başlığını düz lehimlemek için), Multimetre, Yan keski, Kablo soyucu.

### 2.1 Havyayı hazırla
- Havyanın fişini tak, standına koy. Sıcaklığı 330–350 °C'ye ayarla. XT60 ve kalın kablo için 380 °C'ye çıkar.
- Ucu ısınınca (1–2 dakika) biraz lehim eritip ucu parlat. Buna kalaylama denir. Nemli süngerde sık sık sil.
- Lehim yapmanın sırrı: havyanın ucunu önce birleştireceğin iki metale 2 saniye değdir, onlar ısınsın; lehim telini havyaya değil, ısınan metale değdir. Lehim kendiliğinden akar.
- İyi lehim parlak ve koni (volkan) şeklindedir. Top gibi ya da mat görünüyorsa yeniden ısıt, biraz flux sür.

Neden: Lehim, iki metali elektriksel olarak birleştiren eriyik metaldir. Soğuk (mat) lehim zamanla kopar ve araç pistte durur.

Dikkat: Havyayı her zaman standına koy. Ucu 300 °C'nin üstündedir. Kablolar havyanın gövdesine değmesin.

### 2.2 Pico'ya pin başlıkları (her Pico için)
- 40'lık erkek pin başlığını tam ortadan (20. ile 21. pin arasından) pense ile ikiye kır.
- Breadboard varsa: iki başlığı uzun uçları aşağıda olacak şekilde breadboard'a tak, aralarında Pico genişliği kadar boşluk olsun. Pico'yu üstüne, yazıları yukarıda olacak şekilde oturt. Breadboard yoksa başlıkları Pico'ya tak, Pico'yu iki kitabın arasına köprü gibi koy.
- Önce iki köşe pini lehimle, başlık dik duruyor mu bak. Eğriyse köşe lehimini ısıtıp düzelt. Sonra kalan 38 pini lehimle.
- Komşu iki pinin lehimi birbirine değmemeli (lehim köprüsü). Şüphelendiğin iki komşu pini bip moduyla dene: ötmemeli (iki GND pini hariç).
- Yedek Pico'ya da aynısını yap.

Neden: Pico pinsiz gelir. Jumper kablolar ancak erkek pine takılabilir; pin başlığı bu yüzden lehimlenir.

### 2.3 Pololu'yu hazırla (yalnız 1. araç)
- Kartla gelen 3 adet 2'li mavi vidalı klemensi (5 mm) kartın sağ tarafında VIN · GND, M1A · M1B ve M2A · M2B yazan büyük deliklere tak. Kablo giren ağızlar kartın dışına baksın. Alttan lehimle; bol lehim kullan.
- Kartın sol kenarındaki 13 küçük delik kontrol pinleridir (M1INA, M1INB, M1PWM, M2INA, M2INB, M2PWM, VDD, GND ve diğerleri). Kartla gelen 40'lık erkek pin şeridinden 13'lük bir parça kır, kısa uçları karta girecek şekilde tak, alttan lehimle.
- Arduino'ya takılan uzun dişi başlıklara ve küçük siyah köprü parçasına (shorting block) gerek yok. Kartla gelen pin şeridinin kalan 27 pinini sakla: dağıtım kablolarında işe yarar.

Neden: Pololu aslında Arduino'nun üstüne takılmak için yapılmıştır. Biz onu Pico ile kullandığımız için yalnız sol kenardaki kontrol pinlerini kullanıyoruz (Pololu'nun kendi kılavuzu bu kullanımı anlatır).

Dikkat: Pin adlarını kartın üzerindeki yazıdan oku. Bu kılavuzdaki şemalar ölçekli değildir.

### 2.4 Seviye dönüştürücülere pin başlığı
- Dönüştürücüler genelde iki 6'lık pin başlığıyla gelir. Kısa uçları karta girecek şekilde iki kenara tak, lehimle.
- Kaç tane: 2. araç için 2, 1. araçtaki kumanda için 1. Kalan 2'si yedek; şimdilik lehimleme.

Neden: BTS7960 5 V sinyal ister, Pico 3,3 V verir. Dönüştürücü 3,3 V'u 5 V'a yükseltir. Kumanda alıcısının 5 V'luk sinyalini de 3,3 V'a indirip Pico'yu korur.

### 2.5 XT60'ı tanı (erkek / dişi)
- Erkek XT60: içinde iki metal pim (çubuk) vardır. Dişi XT60: içinde iki delik (yuva) vardır.
- Bataryanın fişi genelde dişidir. XT60 Y kablonun tek girişi erkek, iki çıkışı dişidir.
- Kural: gücü veren taraf (batarya ve her çıkış) dişi, gücü alan taraf (her giriş) erkek olur. Masadaki bataryanın fişine bak ve bu kuralı kendi parçalarında doğrula.

Neden: Dişi fişin metali içeride gizlidir; yere değse bile kısa devre yapmaz. Bu yüzden enerjili taraf hep dişidir.

### 2.6 Ana güç kablosunu yap (her araç için 1)
- Gereken: 1 erkek XT60 (giriş), 1 dişi XT60 (çıkış), 1 sigorta yuvası, 1 KCD1 şalter, ≈40 cm kırmızı ve ≈25 cm siyah 16 AWG kablo, makaron.
- XT60'ın gövdesinde + ve − yazar. Kırmızı her zaman +, siyah her zaman −.
- Kırmızı hat: giriş fişi + → sigorta yuvasının bir teli → sigorta yuvasının diğer teli → şalterin giriş ayağı → şalterin çıkış ayağı → çıkış fişi +.
- Siyah hat: giriş fişi − → doğrudan çıkış fişi −.
- Şalterin hangi ayakları kullanacağını bip moduyla bul: şalteri ON yap, ayakları ikişer ikişer dene; bip öten iki ayak giriş ve çıkıştır. Üçüncü ayak varsa ışık içindir; boş bırakabilirsin.
- Her lehimden ÖNCE makaronu kabloya geçir. Lehimden sonra makaronu bağlantının üstüne çek ve çakmakla uzaktan ısıt.
- 15 A sigortayı yuvaya tak.

Neden: Sigorta bir kısa devrede erir ve bataryayı keser; yangını önler. Şalter aracı tek hareketle kapatır. Sigorta bataryaya en yakın yerde olmalı ki bütün kabloları korusun.

Dikkat: XT60 lehiminde iki ucun lehimi birbirine değmemeli. Lehim bitince + ile − arasında bip ötmemeli.

### 2.7 Kol kablolarını yap
- Her kolun girişine erkek XT60 lehimlenir; bu fiş XT60 Y'nin dişi çıkışına takılır.
- Motor kolu, 1. araç: erkek XT60 + → KCD1 motor kesme şalteri → ≈20 cm kırmızı kablo (ucu Pololu VIN klemensine gidecek, ucunu 8 mm soy). Erkek XT60 − → ≈20 cm siyah kablo (Pololu GND klemensine).
- Motor kolu, 2. araç: erkek XT60 + → KCD1 → yeni bir dişi XT60'ın +'sı; − doğrudan aynı dişi fişin −'sine. Bu fişe üçüncü XT60 Y takılır. Y'nin iki çıkışı için iki kısa kablo yap: her biri erkek XT60 + kırmızı ve siyah ≈15 cm, uçları BTS7960'ın B+ ve B− klemensine.
- Jetson kolu: erkek XT60 + → 4 A sigorta yuvası → DC fişin iç ucu (+). Erkek XT60 − → DC fişin dış ucu (−).
- UBEC kolu: UBEC'in giriş kablosunun ucuna (kırmızı +, siyah −) erkek XT60 lehimle.

Neden: Her cihaz kendi kolundan beslenir. Motor kesme şalteri yalnız motorları keser; Jetson açık kalır. Böylece test ederken araç kaçarsa motoru keser, programı kapatmadan sorunu incelersin.

Dikkat: DC fişi bitince kontrol et: kırmızı kablo ile fişin ortasındaki delik arasında bip ötmeli. Ters lehimlersen Jetson yanar. Fişi kutudaki 19 V adaptörün fişiyle yan yana koy: aynı boyda olmalı.

### 2.8 Dağıtım kablolarını (Y jumper) yap
- Bazı Pico pinleri birden çok yere gider (ör. 5 V dört yere). Bir pine yalnız bir jumper takılır. Bu yüzden bir ucu Pico'ya, diğer uçları cihazlara giden 'Y jumper' yaparsın.
- Nasıl yapılır: gereken sayıda jumper kabloyu ortasından kes (gereken uç tipine göre, tabloya bak). Her yarının kesik ucunu 1 cm soy. Bir parça makaron geçir. Bütün çıplak uçları birbirine bük, lehimle, makaronu üstüne çekip ısıt. Uçlara bant yapıştırıp adını yaz (ör. '5V', '3V3').
- Bitince bip moduyla dene: her uç diğer bütün uçlarla ötmeli.

| Y kablo | Hangi araç | Uçlar | Pico'dan nereye |
|---|---|---|---||
| 5V-Y (5 uç) | 2. araç | 1 dişi (Pico) + 5 dişi | VBUS (40) → dönüştürücü 1 HV, dönüştürücü 2 HV, sol BTS VCC, sağ BTS VCC, alıcı + |
| 3V3-Y (2 uç) | 2. araç | 1 dişi + 2 dişi | 3V3(OUT) (36) → dönüştürücü 1 LV, dönüştürücü 2 LV |
| EN-Y (2 uç) × 2 tane | 2. araç | 1 dişi + 2 dişi | Dönüştürücü HV3 → BTS R_EN ve L_EN (her kart için bir tane) |
| 5V-Y (2 uç) | 1. araç (kumanda için) | 1 dişi + 2 dişi | VBUS (40) → dönüştürücü HV, alıcı + |
| 3V3-Y (2 uç) | 1. araç (kumanda için) | 1 dişi + 2 dişi | 3V3(OUT) (36) → Pololu VDD, dönüştürücü LV |
| Servo-GND-Y (3 uç) | İki araç | 1 erkek (servo −) + 1 erkek (UBEC −) + 1 dişi (Pico GND) | Servo, UBEC ve Pico'nun topraklarını birleştirir |

Neden: Lehimli Y kablo sarsıntıda çıkmaz. Breadboard ya da jumper ucuna ikinci jumper sıkıştırmak araç sallanınca temassızlık yapar ve en kötü anda motor durur.

### 2.9 Buton ve LED kablolarını yap
- Buton: iki ayağına birer ≈20 cm kablo lehimle. Kablolar için bir dişi-dişi jumper'ı ortadan kes; dişi uçlar Pico'ya takılacak.
- LED: uzun bacak (+) → 330 Ω direncin bir ucu (lehimle) → direncin diğer ucuna dişi uçlu jumper yarısı. Kısa bacak (−) → ayrı bir dişi uçlu jumper yarısı. Her lehimi makaronla kapat.
- Bacağı kısaltmadan önce hangisinin uzun olduğunu işaretle: LED'in gövdesinin kenarındaki düz kesik taraf kısa bacaktır (−).

Neden: Direnç LED'den geçen akımı sınırlar (yaklaşık 4 mA). Butonun iki ayağı eşittir; hangi ayağın nereye gittiği önemli değil.

### 2.10 Tinylab bataryanın fişine bak
- Fişi XT60 ise bir şey yapma.
- Değilse XT60 lehimlemen gerekir. Kabloları tek tek kes: önce kırmızıyı kes, dişi XT60'a lehimle, makaronla; sonra siyahı. İki kabloyu aynı anda kesersen keski kısa devre yapar.

Dikkat: Bu iş tehlikelidir. Emin değilsen deneyimli birine yaptır.

Kontrol listesi: Pico'ların pinleri düz, köprü yok. · Pololu'nun klemensleri ve 13 pini lehimli. · Ana güç kablosu: şalter kapalıyken giriş + ile çıkış + arasında bip yok, açıkken var. · Hiçbir kabloda + ile − arasında bip yok. · DC fişin ortası +: kırmızı kabloyla bip ötüyor. · Y jumper'lar tabloya göre yapıldı ve etiketlendi. · Buton ve LED kabloları hazır, LED'de 330 Ω var. · Bütün lehimler makaronlu.

## Bölüm 3: Jetson kurulumu (masa başında)

Wi-Fi kartını çıkar, SSD'yi tak, NVIDIA'nın resmi yoluyla (JetPack 7.2.1, Jetson ISO) işletim sistemini SSD'ye kur. Süre: 2–3 saat (indirme dahil).

Aletler: Küçük yıldız tornavida, DisplayPort ekran (ya da DP–HDMI adaptör; Jetson'da HDMI yok), USB klavye ve fare, 16 GB veya büyük USB bellek (içi silinir), Ethernet kablosu (Wi-Fi kartını sökeceğiz), Windows bilgisayar (indirme için), 128 GB microSD (yalnız eski donanım yazılımı çıkarsa).

### 3.1 Wi-Fi kartını çıkar
- Jetson'un fişi takılı olmasın. Statik elektrik için önce metal bir yüzeye dokun.
- Jetson modülü (soğutuculu kart) taşıyıcı karta iki vidayla tutturulmuştur. Bu iki vidayı sök. Modül eğik şekilde hafifçe kalkar; dışarı doğru kaydırarak çıkar.
- Altındaki küçük M.2 Key E yuvasında Wi-Fi kartı vardır. Üzerindeki iki ince anten kablosunu tırnağınla dikkatle yukarı çekerek çıkar, vidasını sök, kartı çıkar.
- Anten kablolarını bantla kenara sabitle. Wi-Fi kartını zarfa koy; yarışta hakem sorarsa gösterirsin.
- Modülü aynı eğikle yuvasına sok, aşağı bastır, iki vidasını tak.

Neden: Yarışma kuralı araçta kablosuz bağlantıyı yasaklar. Kart takılıysa araç diskalifiye olabilir.

Dikkat: Kural: araçta kablosuz bağlantı olmayacak. Kartı şimdi çıkarırsan unutmazsın. İnternet için Ethernet kablosu kullan.

### 3.2 SSD'yi tak
- Taşıyıcı kartı çevir. Altta iki M.2 Key M yuvası vardır: uzun olan 2280 boy (PCIe ×4), kısa olan 2230 boy. SSD'miz 2280 boydur: uzun yuvaya tak.
- SSD'yi yaklaşık 30° eğikle yuvaya sok, düz bastır, vidayla sabitle.

Neden: Jetson'un kendi diski yoktur. İşletim sistemi ve kodlar SSD'ye kurulur; SSD microSD'den çok daha hızlıdır.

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

Neden: Hangi kablonun nereye takılacağını bilirsen kurulumda ve araçta yanlış porta takmazsın.

### 3.4 Donanım yazılımı sürümünü kontrol et
- Ekranı DisplayPort'a, klavyeyi USB'ye tak. 19 V adaptörü tak; Jetson kendiliğinden açılır.
- NVIDIA logosu görünür görünmez Esc tuşuna tekrar tekrar bas. Ayar menüsü açılır; üst satırda sürüm yazar.
- Sürüm 36 veya üstü (ör. 36.4.3) ise: bir sonraki adımı ATLA, "Kurulum belleğini hazırla" adımına geç.
- Sürüm 36'dan küçük (ör. 35.x) ise: önce bir sonraki adımı yap.

Neden: Donanım yazılımı (firmware), işletim sistemi açılmadan önce çalışan küçük programdır. NVIDIA'ya göre yeni JetPack için sürümün 36 veya üstü olması gerekir.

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

Neden: Eski donanım yazılımı yeni JetPack'i açamaz. NVIDIA'nın resmi yolu, önce JetPack 5.1.3 ile donanım yazılımını yükseltmektir.

Dikkat: Güncelleme sırasında gücü asla kesme. Birkaç kez kendiliğinden yeniden başlayabilir; bu normaldir.

### 3.6 Kurulum belleğini hazırla (Windows bilgisayarda)
- NVIDIA'nın JetPack indirme sayfasından (developer.nvidia.com/embedded/jetpack) en güncel "Jetson ISO" dosyasını indir. Bu kılavuz yazılırken sürüm JetPack 7.2.1 (r39.2.1).
- Balena Etcher'ı kur (etcher.balena.io). Etcher'da ISO dosyasını seç, hedef olarak USB belleği seç, "Flash" de.

Neden: Jetson ISO, Jetson'u USB bellekten açıp sistemi SSD'ye kuran resmi kurulum dosyasıdır. Etcher dosyayı belleğe 'açılabilir' şekilde yazar.

Dikkat: ISO dosyasını belleğe kopyalayıp yapıştırmak işe yaramaz; mutlaka Etcher ile yaz. ISO'yu microSD'ye yazma: JetPack 7.2'den itibaren SD kart imajı yok.

### 3.7 JetPack'i SSD'ye kur
- Jetson kapalıyken: SSD takılı, ekran, klavye, fare ve USB bellek takılı olsun. 19 V adaptörü tak.
- NVIDIA logosu görününce Esc'e bas → ok tuşlarıyla Boot Manager → Enter → USB belleği seç → Enter.
- Donanım yazılımı güncellemesi sorulursa 30 saniye içinde Y tuşuna bas. Güncelleme iki tur sürer, arada yeniden başlayabilir; bekle.
- Menüde "Install Jetson ISO r39.2.1" seç. Hedef disk olarak NVMe SSD'yi seç (microSD'yi değil), onayla.
- Kurulum bitince yeniden başlat; isterse USB belleği çıkar.

Neden: JetPack, Jetson'un işletim sistemidir (Ubuntu + NVIDIA sürücüleri). Kamera ve hızlı görüntü işleme için gerekir.

Dikkat: En sık yapılan hata: Y sorusunu kaçırmak. Kaçırırsan kurulum sonra hata verir; baştan başla ve Y'ye bas. Seçtiğin diskin içi tamamen silinir.

### 3.8 İlk açılış
- Lisansı kabul et. Dil, klavye (Türkçe Q), saat dilimi (İstanbul) seç.
- Ethernet kablosunu okulun ağına tak. Kullanıcı adı: otonom. Bilgisayar adı: arac1 (2. araçta arac2). Şifreyi bir yere yaz.
- Masaüstü gelince kurulum bitti.

Neden: Kullanıcı adını otonom yapıyoruz çünkü bütün komutlar ve yarışma servisi bu adı kullanır. Farklı bir ad verirsen komutlar çalışmaz.

### 3.9 Gerekli programları kur (tek komutla, hata kontrollü)
- Terminali aç: Ctrl + Alt + T. Aşağıdaki üç satırı sırayla yaz, her birinden sonra Enter'a bas. Şifre sorarsa yaz (yazarken görünmez). 2. satır 'already exists' derse kodlar zaten inmiş; 3. satıra geç.
- Betik her adımı kontrol ederek yapar: internet var mı, sistem güncellemesi (7.2.1 → 7.2.2), paketler, Python kütüphaneleri, USB ve kamera izni, ModemManager, kodların indirilmesi, mpremote, güç modu ve kamera. Her adımın sonunda TAMAM, UYARI ya da HATA yazar.
- Bu adımın yazdırılabilir hali: depoda docs/Jetson_Yazilim_Kurulumu.pdf (Word: .docx); İndir sayfasından da açılır.
- Sonunda 'KURULUM BİTTİ, HATA YOK' yazınca sudo reboot ile yeniden başlat. HATA varsa ekrandaki HATA satırının fotoğrafını gönder. Yazılanların hepsi ~/kurulum_kaydi.txt dosyasına da kaydedilir.

| Betiğin yaptığı | Neden |
|---|---||
| apt update + dist-upgrade | Sistemi JetPack 7.2.2'ye yükseltir (NVIDIA'nın önerdiği yol) |
| python3-serial, python3-numpy, python3-opencv, v4l-utils, git, pipx | Kodun kullandığı kütüphaneler ve araçlar. OpenCV zaten kuruluysa atlar |
| python3 -c "import cv2, serial, numpy" | Kütüphanelerin çalıştığını dener |
| usermod -aG dialout,video | Kullanıcına Pico'nun seri portuna ve kameraya izin |
| ModemManager kapatılır | Pico'yu modem sanıp ona karışmasın |
| git clone (varsa git pull) | Kodları ~/otonomclaude klasörüne indirir |
| pipx install mpremote | Pico'yu Jetson'dan güncelleme aracı |
| nvpmodel -q, v4l2-ctl | Güç modunu ve kamerayı kontrol eder |

```bash
sudo apt update && sudo apt install -y git
git clone https://github.com/gencbeyinlernet/otonomclaude.git ~/otonomclaude
bash ~/otonomclaude/kod/jetson/kurulum.sh
```

Neden: Komutları tek tek yazınca yazım hatası yapmak ve bir adımı atlamak kolaydır. Betik her adımı denetler, kurulu olanı atlar; ikinci kez çalıştırmak zararsızdır.

Dikkat: Betiği sudo ile değil, düz bash ile çalıştır. Kodun kullandığı kütüphaneler yalnız bunlardır: PyTorch, YOLO, TensorRT gibi büyük paketleri kurma; gerekmez.

### 3.10 Hızı en yükseğe al
- Ekranın üst çubuğundaki güç modu yazısına tıkla → Power Mode → MAXN SUPER.
- Terminalden kontrol: aşağıdaki komut seçili modu yazar.

```bash
sudo /usr/sbin/nvpmodel -q
```

Neden: MAXN SUPER, Jetson'un en hızlı modudur. Görüntü ne kadar hızlı işlenirse araç o kadar erken tepki verir.

Dikkat: Varsayılan mod genelde 25 W'tır. MAXN SUPER'de fan daha çok çalışır; fanın önünü kapatma.

Kontrol listesi: Wi-Fi kartı çıkarıldı, zarfta. · SSD uzun (2280) yuvada ve vidalı. · Donanım yazılımı sürümü 36 veya üstü. · Jetson SSD'den açılıyor, masaüstü geliyor. · python3 -c "import cv2, serial, numpy" hata vermiyor. · ~/otonomclaude/kod/jetson klasörü var. · nvpmodel -q MAXN SUPER yazıyor.

## Bölüm 4: Dizüstünden Jetson'a bağlan, kodu aç ve güncelle

USB-C kablo ile bağlan (kablosuz değil), VS Code ile kodu düzenle, komut çalıştır, kodu güncelle. Süre: 45 dk.

Aletler: Windows dizüstü, USB-C ↔ USB-A veri kablosu, Visual Studio Code (ücretsiz), Ethernet kablosu (Jetson'a internet).

### 4.1 Terminal nedir?
- Terminal, bilgisayara fareyle tıklamak yerine yazıyla komut verdiğin penceredir. Bir satır yazarsın, Enter'a basarsın, bilgisayar yapar.
- Bu kılavuzdaki gri-siyah kutulardaki satırlar terminal komutlarıdır. Kopyala, terminale yapıştır, Enter'a bas. Birden çok satır varsa satır satır yap.
- Jetson terminalinde yapıştırmak için Ctrl + Shift + V (yalnız Ctrl + V değil). VS Code ve PowerShell'de sağ tık ya da Ctrl + V çalışır.
- sudo ile başlayan komut 'yönetici olarak yap' demektir; şifre sorar. Şifreyi yazarken ekranda hiçbir şey görünmez; bu normaldir, yaz ve Enter'a bas.

Neden: Jetson'u araçtayken ekran-klavyesiz yöneteceksin. Bunun en kolay yolu dizüstünden terminal açmaktır.

### 4.2 USB-C kablo ile bağlan (kablosuz değil)
- Jetson açık olsun (masada 19 V adaptörle ya da araçta bataryayla). Yeşil ışığın yandığını ve açılışın bittiğini bekle (≈1 dakika).
- USB-C kablonun USB-C ucunu Jetson'un USB-C portuna, diğer ucunu dizüstüne tak.
- Dizüstünde Başlat menüsüne tıkla, PowerShell yaz, çıkan 'Windows PowerShell'e tıkla. Mavi bir pencere açılır.
- Şu satırı yaz ve Enter'a bas:

```bash
ssh otonom@192.168.55.1
```

Neden: Jetson'un USB-C portu dizüstüne takılınca küçük bir kablolu ağ kurar; Jetson bu ağda hep 192.168.55.1 adresindedir (NVIDIA'nın resmi rehberinde yazar). ssh, o bilgisayarın terminalini senin ekranına getirir.

Dikkat: İlk bağlantıda 'Are you sure you want to continue connecting?' sorar: yes yaz, Enter. Sonra Jetson şifreni gir (görünmez). Satırın başında otonom@arac1 yazınca bağlandın. Çıkmak için exit yaz.

### 4.3 Visual Studio Code'u kur
- Dizüstünde tarayıcıyı aç, code.visualstudio.com adresine git, büyük mavi 'Download for Windows' düğmesine bas.
- İnen VSCodeUserSetup dosyasını çalıştır: 'Sözleşmeyi kabul ediyorum' → İleri → İleri → İleri → 'PATH'e ekle' kutusu işaretli kalsın → İleri → Yükle → Son.
- VS Code açılınca soldaki dikey çubukta dört kareli simgeye (Extensions, Ctrl + Shift + X) tıkla.
- Arama kutusuna Remote - SSH yaz. Yayımcısı Microsoft olanı seç, Install'a bas.

Neden: VS Code, Jetson'daki dosyaları dizüstünde açıp Word gibi düzenlemeni sağlar. Remote - SSH eklentisi bunu USB-C kablosu üzerinden yapar.

### 4.4 VS Code ile Jetson'a bağlan ve kod klasörünü aç
- Jetson'a Ethernet kablosu takılı olsun (ilk bağlantıda VS Code, Jetson'a küçük bir yardımcı program indirir).
- VS Code'da F1 tuşuna bas. Üstte bir kutu açılır. Remote-SSH: Connect to Host yaz, seç.
- otonom@192.168.55.1 yaz, Enter. Yeni bir pencere açılır. 'Linux' seçeneğini sor­arsa Linux seç. Şifre sorunca Jetson şifreni yaz.
- Sol alt köşede yeşil/mavi kutuda SSH: 192.168.55.1 yazınca bağlandın.
- Üst menüden File → Open Folder... seç. Kutuya /home/otonom/otonomclaude/kod/jetson yaz, OK. Şifre sorarsa yine yaz. 'Do you trust the authors?' sorarsa Yes, I trust the authors.
- Solda dosyalar görünür: ana.py, ayarlar.py, test_donanim.py ve diğerleri.

Neden: Artık Jetson'un içindeki dosyaları dizüstünden açıp değiştirebilirsin. Kaydettiğin her şey doğrudan Jetson'a yazılır.

### 4.5 Hangi dosya ne işe yarar?

| Dosya | Ne yapar | Değiştirecek misin? |
|---|---|---||
| ayarlar.py | Bütün sayılar: hızlar, mesafeler, renkler, kamera ayarları | Evet, tek değiştireceğin dosya |
| ana.py | Aracı çalıştıran ana program | Hayır, yalnız çalıştırırsın |
| test_donanim.py | Kamera, buton, LED, direksiyon, motorları sırayla dener | Hayır, çalıştırırsın |
| kalibrasyon.py | Kameranın yere bakış açısını ölçer | Hayır, çalıştırırsın |
| renk_ayar.py / sablon_kaydet.py | Renkleri ve tabelaları öğretir | Hayır, çalıştırırsın |
| serit.py, gorev.py, nesneler.py, tabela.py, kusbakisi.py, kamera.py, pico_baglanti.py | Şerit, görev, tabela vb. hesapları | Hayır |
| otonom.service | Jetson açılınca aracın kendiliğinden çalışmasını sağlar | Hayır, Bölüm 14'te kurulur |

Neden: Hatayı önlemek için yalnız ayarlar.py'ye dokun. Diğer dosyalar test edildi; bir harf bile değişirse program çalışmayabilir.

### 4.6 Bir ayarı değiştir ve kaydet (alıştırma)
- Soldan ayarlar.py'ye tıkla. HIZ_DUZ = 60 satırını bul (Ctrl + F ile ara).
- 60'ı sil, 55 yaz. Ctrl + S ile kaydet. Sekmedeki beyaz nokta kaybolursa kaydedildi.
- Geri al: 55'i yine 60 yap, Ctrl + S.
- Kural: yalnız eşittir (=) işaretinin sağındaki sayıyı değiştir. # işaretinden sonraki yazılar açıklamadır, programı etkilemez. Satır başındaki boşlukları silme.

Neden: Pistte en çok yapacağın iş bu: bir sayıyı biraz değiştir, kaydet, dene.

### 4.7 Komut çalıştır (VS Code terminali)
- Üst menüden Terminal → New Terminal. Alt tarafta bir terminal açılır; bu terminal Jetson'da çalışır.
- Klasörde olduğunu kontrol etmek için yaz:

```bash
cd ~/otonomclaude/kod/jetson
ls
```

Neden: ls klasördeki dosyaları listeler. ana.py görünüyorsa doğru yerdesin. Bütün python3 ... komutları bu klasörde çalıştırılır.

### 4.8 Kodu güncelle (sitede yeni sürüm olunca)
- Jetson'a Ethernet takılıyken terminale yaz:

```bash
cd ~/otonomclaude && git pull
```

Neden: git pull, GitHub'daki en yeni kodu indirir ve eskisinin üstüne yazar. Biz bir hatayı düzeltirsek sen tek satırla alırsın.

Dikkat: ayarlar.py'de kendi değiştirdiğin sayılar varsa git hata verebilir. Önce yedek al: cp kod/jetson/ayarlar.py ~/ayarlar_yedek.py. Hata verirse bize yaz; ayarları elle geri yazarız.

### 4.9 Pico'yu Jetson'dan güncelle (isteğe bağlı, Thonny'siz)
- Bir kez kur, sonra her güncellemede son iki satırı çalıştır:

```bash
pipx install mpremote
cd ~/otonomclaude/kod/pico
~/.local/bin/mpremote connect /dev/ttyACM0 cp main.py :main.py + reset
```

Neden: Pico araçta Jetson'a takılıyken onu söküp okul bilgisayarına götürmeden kodunu yenileyebilirsin.

Dikkat: Önce main.py'nin SURUCU satırını araca göre düzenle (VS Code ile kod/pico/main.py). Bu sırada araç programı kapalı olmalı.

### 4.10 Pencereleri görmek
- ana.py --goster ve kalibrasyon.py pencere açar. Pencereler ssh'ta görünmez; bunlar için Jetson'a ekran tak, programı Jetson'un kendi terminalinde (Ctrl + Alt + T) çalıştır.
- Ekransız denemede --kayit kullan: görüntüler kayit/ klasörüne yazılır; sonra VS Code'da kayit klasöründeki resimlere tıklayıp bakarsın.
- Ekran takmadan Jetson'un masaüstünü görmek istersen bir sonraki adımdaki NoMachine'i kur.

### 4.11 Uzak masaüstü: NoMachine ile Jetson'u kendi bilgisayarından kullan
- NoMachine ücretsiz bir uzak masaüstü programıdır: Jetson'un ekranını bilgisayarında bir pencerede görürsün, fare ve klavyeyle kullanırsın. İki tarafa da kurulur: Windows bilgisayara ve Jetson'a.
- 1) Windows bilgisayara: tarayıcıda nomachine.com → Download → Windows sürümünü indir, kur (Next → kabul et → Install), bilgisayarı yeniden başlat.
- 2) Jetson için dosyayı indir: aynı sitede 'NoMachine for ARM' bölümüne gir, 'NoMachine for Linux ARMv8 DEB' (arm64, .deb uzantılı) dosyasını indir. Jetson'un işlemcisi ARM'dır; normal Linux (x86_64) dosyası Jetson'da çalışmaz.
- 3) Dosyayı Jetson'a gönder: Windows'ta İndirilenler klasöründe adres çubuğuna powershell yaz, Enter. Açılan pencereye aşağıdaki ilk satırı yaz (Jetson USB-C kabloyla bağlı olmalı), şifreni sorarsa yaz.
- 4) Jetson'a bağlan ve kur: ikinci ve üçüncü satırları yaz. Kurulum bitince NoMachine Jetson'da kendiliğinden çalışır ve her açılışta başlar.
- 5) Windows'ta NoMachine'i aç → Add (ya da + simgesi) → Host: 192.168.55.1, Port: 4000, Protocol: NX → Connect. Kullanıcı adı otonom ve şifreni yaz. Jetson'un masaüstü açılır.

```bash
scp nomachine_*_arm64.deb otonom@192.168.55.1:~
ssh otonom@192.168.55.1
sudo dpkg -i ~/nomachine_*_arm64.deb
```

Neden: Kalibrasyon, renk ayarı ve şablon kaydı pencere açar. NoMachine ile bunları ekran, klavye ve fare taşımadan dizüstünden yaparsın. USB-C kablo üzerinden bağlandığın için kablosuz bağlantı kullanılmaz.

Dikkat: Yarışta NoMachine'le araca bağlanma: aracı yalnız başlat butonu çalıştırır. Bağlantı açılmazsa ya da siyah ekran gelirse önce Jetson'a ekran takılıyken kullanıcı adıyla giriş yapılmış mı bak; olmuyorsa ekranın fotoğrafını bize gönder.

Kontrol listesi: PowerShell'den ssh otonom@192.168.55.1 bağlanıyor. · VS Code sol altta SSH: 192.168.55.1 yazıyor. · ayarlar.py açılıp kaydedilebiliyor. · VS Code terminalinde ls ana.py'yi gösteriyor. · git pull çalışıyor (Ethernet ile).

## Bölüm 5: Pico'yu programla (okul bilgisayarında, Thonny ile)

Thonny'yi kur, Pico'ya MicroPython yükle, main.py'yi araca göre ayarla, Pico'ya kaydet ve dene. Süre: 45 dk.

Aletler: Windows bilgisayar, Thonny (thonny.org, ücretsiz), Micro USB kablo (veri destekli), Kodlar (siteden ZIP).

### 5.1 Thonny'yi kur
- Tarayıcıda thonny.org adresine git. Sağ üstte 'Download version ... for Windows · Mac · Linux' yazar. Windows'un üstüne gel, 'Installer with 64-bit Python' seçeneğine tıkla.
- İnen thonny-...exe dosyasını çalıştır. 'Install for me only (recommended)' seç → Next → 'I accept the agreement' → Next → Next → Next → Install → Finish.
- Thonny ilk açılışta dil sorar: Türkçe ya da English seç, 'Initial settings: Standard' kalsın, 'Let's go!' düğmesine bas.

Neden: Thonny, Pico'ya kod yüklemek için yapılmış en basit programdır. Pico'nun içini bir USB bellek gibi gösterir ve kodu tek tıkla oraya kaydeder.

### 5.2 Kodları indir
- Sitenin üst menüsünden Kodlar → 'Kodları indir (ZIP)' düğmesine bas. kod.zip İndirilenler klasörüne iner.
- İndirilenler klasöründe kod.zip'e sağ tıkla → 'Tümünü ayıkla...' → Ayıkla. otonom-arac-kod adlı bir klasör çıkar.
- İçinde pico klasöründe main.py var. Bu dosya Pico'ya gidecek tek dosyadır.

Neden: ZIP sıkıştırılmış dosyadır; içindekiler ayıklanmadan Thonny onları açamaz.

### 5.3 Pico'ya MicroPython yükle (her Pico için bir kez)
- Pico'nun üzerindeki beyaz BOOTSEL tuşuna basılı tut. Tuşa basılıyken micro USB kablosunu Pico'ya, diğer ucunu bilgisayara tak. 1 saniye sonra tuşu bırak.
- Bilgisayarda RPI-RP2 adlı yeni bir disk görünür (USB bellek takılmış gibi).
- Thonny'de sağ alt köşedeki yazıya (ör. 'Local Python 3') tıkla → 'Configure interpreter...' (Yorumlayıcıyı yapılandır).
- Açılan pencerede üstteki kutudan MicroPython (Raspberry Pi Pico) seç. Pencerenin sağ altındaki 'Install or update MicroPython' bağlantısına tıkla.
- Yeni pencerede: Target volume = RPI-RP2, MicroPython family = RP2, variant = Raspberry Pi • Pico / Pico H. Install'a bas. 'Done!' yazınca Close, sonra OK.

Neden: Pico kutudan boş gelir. MicroPython, Pico'nun Python kodunu anlamasını sağlayan küçük işletim sistemidir. Bir kez yüklenir, silinmez.

Dikkat: Pico W değil, düz Pico seç. RPI-RP2 diski görünmüyorsa kablo yalnız şarj kablosudur: başka kablo dene.

### 5.4 Pico'ya bağlan
- Pico'yu çıkarıp tekrar tak (bu sefer BOOTSEL'e basma).
- Thonny'nin altındaki Shell (Kabuk) bölmesinde MicroPython v1.xx ... Raspberry Pi Pico ve >>> yazmalı.
- Görünmüyorsa üstteki kırmızı STOP düğmesine (Ctrl + F2) bas.
- Deneme: Shell'de >>> yanına print(1 + 1) yaz, Enter: 2 yazmalı.

Neden: >>> işareti Pico'nun komut beklediğini gösterir. Artık Thonny Pico ile konuşuyor.

### 5.5 main.py'yi aç
- Üst menüden File → Open... (Dosya → Aç). 'Where to open from?' (Nereden açılsın?) sorusunda This computer (Bu bilgisayar) seç.
- İndirilenler → otonom-arac-kod → pico → main.py seç, Aç.
- Kod ekranda açılır. En üstte # ile başlayan açıklamalar, sonra '---- Ayarlar ----' bölümü var.

Neden: Önce bilgisayardaki kopyayı açıyoruz, ayar satırını değiştirip Pico'ya kaydedeceğiz.

### 5.6 Ayar satırını araca göre değiştir
- '---- Ayarlar ----' altındaki ilk satır SURUCU satırıdır. Araca göre şöyle olmalı:
- Diğer satırlara (SERVO_ORTA_US, ..._TERS) şimdi dokunma; onları Bölüm 12'deki testte gerekirse değiştireceksin.

| Araç | Satır tam olarak böyle olmalı | Neden |
|---|---|---||
| 1. araç (Pololu) | SURUCU = "VNH5019" | Pololu kartının yongası VNH5019'dur |
| 2. araç (BTS7960) | SURUCU = "BTS7960" | İki BTS7960 kartı farklı sinyal ister |

Neden: İki sürücü kartı motorları farklı sinyallerle sürer. Kod ikisini de bilir; hangisini kullanacağını bu satırdan anlar. Yanlış yazarsan motorlar dönmez.

Dikkat: Tırnak işaretleri (") ve büyük harfler aynen kalmalı. "bts7960" yazarsan çalışmaz.

### 5.7 Pico'ya kaydet
- File → Save as... (Dosya → Farklı kaydet). 'Where to save to?' sorusunda Raspberry Pi Pico seç.
- Açılan pencerede en alttaki 'File name' kutusuna tam olarak main.py yaz → OK. 'Üzerine yazılsın mı?' sorarsa Yes.
- Thonny sekmesinde artık [main.py] (köşeli parantezli) görünür: bu, dosyanın Pico'nun içinde olduğunu gösterir.

Neden: Pico açıldığında main.py adlı dosyayı kendiliğinden çalıştırır. Başka bir ad verirsen (ör. Main.py, main (1).py) araçta hiçbir şey olmaz.

### 5.8 Dene
- Yeşil Run (Çalıştır, F5) düğmesine bas. Shell bir şey yazmaz; program Jetson’dan komut bekliyor.
- Shell'e ? yaz, Enter. DURUM surucu=VNH5019 hiz=0 dir=0 buton=0 kumanda=yok ... gibi bir satır gelmeli (2. araçta surucu=BTS7960).
- kumanda=yok normaldir (alıcı takılı değil). buton=0 normaldir (buton bağlı değil).
- Kırmızı STOP'a bas. Thonny'yi kapat, kabloyu çıkar. Pico'ya bant yapıştırıp '1. araç' ya da '2. araç' yaz.

Neden: ? komutu Pico'ya 'durumunu söyle' der. Cevap geliyorsa kod doğru yüklendi ve doğru sürücü seçili.

Dikkat: Araçta Pico, Jetson'a takılıyken Thonny ona bağlanamaz; aynı anda yalnız bir program Pico ile konuşabilir. Thonny ile çalışacağın zaman Pico'yu Jetson'dan çıkarıp bilgisayara tak.

### 5.9 Yedek Pico
- Yedek Pico'ya da MicroPython yükle ve main.py'yi 1. araç ayarıyla kaydet. YEDEK kutusuna koy.

Neden: Yarışta bir Pico bozulursa yedeği takıp SURUCU satırını değiştirmen 2 dakika sürer.

Kontrol listesi: Thonny kurulu. · Shell'de >>> ve MicroPython yazıyor. · Pico'da [main.py] var, SURUCU araca uygun. · ? komutu DURUM satırı veriyor. · Pico'lar etiketlendi.

## Bölüm 6: Şasi: motorları değiştir

Şasiyi ölç, enkoderli motorları çıkar, enkodersiz JGB37'leri tak. Süre: 1–2 saat.

Aletler: Multimetre, Küçük yıldız ve düz tornavida, Şasi kutusundan çıkan alyen anahtarları, Yan keski, Kablo soyucu (yoksa dikkatle maket bıçağı), Maskeleme bandı + kalem (etiket için), Havya ve lehim.

### 6.1 Ölç
- Bilinen: plaka 270 mm boy, 120,5 mm en (Hiwonder ölçüsü). Tekerler plakanın dışına taştığı için aracın toplam eni bundan büyüktür; bunu sen ölçeceksin.
- Şeritle ya da cetvelle ölç ve not al: genişlik (iki arka tekerin dış yüzleri arası), uzunluk (en ön ile en arka), yükseklik (yerden en üst noktaya).
- Kural: araç 20 cm (en) × 30 cm (boy) kutuya sığmalı, yükseklik en fazla 25 cm, teker çapı en fazla 10 cm.

Neden: Kurala uymayan araç yarışa alınmaz. Şimdi ölçersen sonra kamera direği ve paneli bu ölçülere göre yaparsın.

Dikkat: Genişlik 20 cm'yi aşıyorsa dur: montaja geçmeden önce bize yaz, çözüm bulalım.

### 6.2 Üst plakayı sök
- Üst plakayı ara direklere tutan vidaları alyen anahtarıyla sök, plakayı kaldır. Vidaları bir kaba koy, kaba 'üst plaka' yaz.

### 6.3 Enkoderli motorları çıkar
- Arka tekerin göbeğindeki küçük vidayı gevşet, tekeri milden çek.
- Motorun kablosunu fişinden çıkar. Motoru brakete tutan vidaları sök, motoru çıkar. Enkoderli motorları kutusuna geri koy.

Neden: Şasinin motorlarının arkasında enkoder (dönüş sayan sensör) var. Kural: kameradan başka sensör yasak. Bu yüzden enkodersiz aynı boy motorlarla değiştiriyoruz.

### 6.4 JGB37 motorları tak
- Motorun etiketinde 12 V ve 320 RPM (ya da sipariş ettiğin değer) yazdığını kontrol et. Her araçta 2 motor var; ikisi de aynı model olmalı.
- Motorun kablosu yoksa iki lehim ucuna ≈25 cm kırmızı ve siyah kablo lehimle. Gövdede + işareti varsa kırmızıyı oraya; yoksa önemli değil, yön yazılımdan düzeltilir.
- Motoru eski motorun yerine aynı vidalarla tak. Tekeri D kesitli mile, düz tarafı vidaya bakacak şekilde oturt, vidasını sık.
- Kabloların ucuna maskeleme bandıyla 'SOL' ve 'SAĞ' yaz (araca ARKADAN bakarken sol/sağ).

Neden: Kodda sol motor M1'e, sağ motor M2'ye gider. Etiket yanlış olursa araç virajda ters tarafa döner.

### 6.5 Tekerleri dene
- Elinle çevir: teker sürtmeden dönmeli, yalpalamamalı.
- Ön tekerleri elinle sağa sola çevir: servo ile birlikte ağır ama düzgün hareket etmeli.

Kontrol listesi: Ölçüler not edildi, 20 × 30 × 25 cm içinde. · İki JGB37 takılı, tekerler sağlam. · Motor kabloları SOL / SAĞ etiketli.

## Bölüm 7: Güç hattını şasiye yerleştir

Bataryayı, ana kabloyu ve XT60 Y'leri yerleştir; her kolun voltajını ölç. Süre: 1 saat.

Aletler: Multimetre, Cırt cırt bant, Kablo bağı.

### 7.1 Yerleşim planına bak
- Bölüm 15'teki yerleşim planını ve kendi aracının tam kablo listesini yazdır, yanında tut. Bu bölümden Bölüm 11'e kadar her kabloyu takınca listede işaretle.

Neden: Bütün kabloları tek listede görmek, hangi parçanın nereye konduğunu ve hangi kablonun nereden geçtiğini baştan planlamanı sağlar.

### 7.2 Bataryayı yerleştir
- Bataryayı alt katın ortasına koy, cırt cırt bantla sabitle. XT60 fişi kolay sökülecek yöne baksın.
- 2200 ve 4200 mAh'ı ayrı ayrı yerleştirip dene: hangisi rahat sığıyor, not al.
- Şimdilik bataryayı takma.

Neden: Batarya en ağır parçadır. Ortada ve altta olursa araç virajda devrilmez.

### 7.3 Ana kabloyu ve Y'leri yerleştir
- Ana kabloyu bataryanın yanına koy. Şalteri şimdilik bantla sabitle; panel Bölüm 11'de.
- Ana kablonun dişi çıkışına 1. XT60 Y'nin erkek girişini tak. Y'nin bir dişi çıkışına 2. XT60 Y'yi tak. Böylece 3 boş dişi çıkış olur: motor kolu, Jetson kolu, UBEC kolu.

Neden: Tek bataryadan üç ayrı cihaz beslenir. Y kablolar gücü lehimsiz böler; bir kol sorun çıkarırsa onu söküp diğerlerini çalıştırabilirsin.

### 7.4 Voltajı ölç (cihazlar takılı değilken)
- Ana şalter kapalı. Bataryayı ana kablonun girişine tak.
- Ana şalteri aç. Multimetreyle (V⎓ 20 V) her boş Y çıkışını ölç: 11,1–12,6 V görmelisin. Başında − işareti görürsen probları ters tutmuşsundur.
- Ana şalteri kapat: hiçbir çıkışta voltaj olmamalı.
- Bataryayı çıkar.

Neden: Cihazları takmadan önce hattın doğru olduğunu görürsün. Ters kutuplu ya da şaltersiz bir hat cihazı anında yakar.

Dikkat: Voltaj yoksa sigortayı kontrol et. Sigorta yandıysa (ortasındaki tel kopuk) bir yerde kısa devre vardır: yenisini takmadan önce bul.

Kontrol listesi: Batarya sabit. · Üç kolda da 11–12,6 V var, şalter kapalıyken 0 V. · Batarya çıkarıldı.

## Bölüm 8: Motor sürücüyü bağla

1. araçta Pololu, 2. araçta iki BTS7960: güç, motor ve sinyal kabloları. Süre: 1–2 saat.

Aletler: Küçük düz tornavida (klemens vidası), Dişi-dişi jumper kablolar, Bölüm 2'de yaptığın Y jumper'lar, Aralayıcı (M3) ve vida.

### 8.1 Pico pin numaralarını okumayı öğren
- Pico'yu USB girişi yukarıda olacak şekilde önüne koy (yazılı yüzü sana baksın). Sol üst köşedeki pin 1'dir; sol kenar boyunca aşağı 1'den 20'ye sayılır.
- Sağ kenarda sayma alttan başlar: sağ alt köşe 21, sağ üst köşe 40'tır.
- Kılavuzda 'GP2 (4)' yazar: GP2 pinin adı, (4) fiziksel sırası. Takarken parantezdeki sayıyı say, sonra kartın altındaki yazıdan (GP2) kontrol et.
- GND (toprak) pinleri: 3, 8, 13, 18, 23, 28, 38. Hepsi içeride birbirine bağlıdır; hangisini kullansan olur.

Neden: Bir pin kaydırırsan motor ters döner ya da hiç dönmez. En sık hata budur; bu yüzden her kabloyu iki kez kontrol edeceksin.

### 8.2 1. araç: Pololu'yu yerleştir ve güç bağla
- Pololu'yu alt kata, motorlara yakın, aralayıcılarla sabitle. Kartın altı metale değmesin.
- Motor kolunun kırmızı ucu → VIN klemensi, siyah ucu → GND klemensi. Klemensin vidasını gevşet, kabloyu sok, vidayı sık, kabloyu hafifçe çekip dene.
- Sol motorun iki kablosu → M1A ve M1B. Sağ motorun iki kablosu → M2A ve M2B.

Neden: VIN/GND batarya gücünü karta getirir. M1 ve M2 kartın iki çıkışıdır; kart bunlara verdiği gücün yönünü değiştirerek motoru ileri-geri döndürür.

### 8.3 1. araç: Pico → Pololu sinyal kabloları
- Dişi-dişi jumper ile tablodaki sırayla bağla. Numaralar şemadaki kablolarla aynı. Her kablodan sonra tabloda o satırı işaretle.
- EN/DIAG ve CS pinleri boş kalır.

| No | Pico pini (fiziksel sıra) | Pololu pini | Görev |
|---|---|---|---||
| 1 | GP2 (4) | M1INA | Sol motor yönü |
| 2 | GP3 (5) | M1INB | Sol motor yönü |
| 3 | GP4 (6) | M1PWM | Sol motor hızı |
| 4 | GP6 (9) | M2INA | Sağ motor yönü |
| 5 | GP7 (10) | M2INB | Sağ motor yönü |
| 6 | GP8 (11) | M2PWM | Sağ motor hızı |
| 7 | 3V3(OUT) (36) | VDD | Kartın mantık beslemesi |
| 8 | GND (38) | GND | Ortak toprak |

Neden: INA/INB motorun yönünü, PWM hızını belirler (PWM: çok hızlı açıp kapama; ne kadar uzun açık kalırsa motor o kadar hızlı). Pololu'nun kendi belgesine göre kart 2,1 V üstünü 'açık' sayar, bu yüzden Pico'nun 3,3 V'u yeterlidir; seviye dönüştürücü gerekmez. EN pinleri kartın içinde VDD'ye bağlıdır, bu yüzden VDD mutlaka 3V3'e bağlanır.

Dikkat: Kumandayı da kullanacaksan VDD'ye 3V3 doğrudan değil, Bölüm 2'deki '3V3-Y (2 uç)' kablosuyla gelir; ikinci ucu kumanda dönüştürücüsüne gider.

### 8.4 2. araç: BTS7960'ları yerleştir ve güç bağla
- İki BTS7960'ı yan yana sabitle; soğutucuların üstü açık kalsın. Kartlara 'SOL' ve 'SAĞ' yaz.
- Motor kolundaki üçüncü XT60 Y'nin iki çıkışına Bölüm 2'deki kısa kabloları tak: kırmızı → B+, siyah → B− (her iki kart).
- Sol motor → sol kartın M+ ve M−. Sağ motor → sağ kartın M+ ve M−.

Neden: BTS7960 tek kanallıdır: bir kart bir motoru sürer. Bu yüzden iki kart kullanıyoruz ve batarya gücünü ikisine Y ile bölüyoruz.

### 8.5 2. araç: Pico → seviye dönüştürücü → BTS7960 sinyal kabloları
- Dönüştürücüleri '1' (sol kart) ve '2' (sağ kart) diye etiketle. LV tarafı Pico'ya, HV tarafı BTS kartlarına bakar.
- Önce besleme: Pico 3V3(OUT) (36) → 3V3-Y → iki dönüştürücünün LV pini. Pico VBUS (40) → 5V-Y → iki dönüştürücünün HV pini ve iki BTS kartının VCC pini.
- Toprak: dönüştürücü 1 GND → Pico GND (3). Dönüştürücü 2 GND → Pico GND (8). Sol BTS GND → Pico GND (13). Sağ BTS GND → Pico GND (38).
- Sonra sinyaller: tablodaki sırayla. R_EN + L_EN için Bölüm 2'deki EN-Y kablolarını kullan.
- R_IS ve L_IS boş kalır.

| Pico pini | Dönüştürücü | BTS7960 pini | Görev |
|---|---|---|---||
| GP2 (4) | 1: LV1 → HV1 | Sol RPWM | Sol motor ileri |
| GP3 (5) | 1: LV2 → HV2 | Sol LPWM | Sol motor geri |
| GP4 (6) | 1: LV3 → HV3 | Sol R_EN + L_EN (EN-Y) | Sol kartı aç |
| GP6 (9) | 2: LV1 → HV1 | Sağ RPWM | Sağ motor ileri |
| GP7 (10) | 2: LV2 → HV2 | Sağ LPWM | Sağ motor geri |
| GP8 (11) | 2: LV3 → HV3 | Sağ R_EN + L_EN (EN-Y) | Sağ kartı aç |
| 3V3(OUT) (36) | 1 ve 2: LV (3V3-Y) | — | Düşük taraf beslemesi |
| VBUS (40) | 1 ve 2: HV (5V-Y) | İki kartın VCC (5V-Y) | 5 V besleme |
| GND (3, 8, 13, 38) | 1 GND, 2 GND | Sol GND, sağ GND | Ortak toprak |

Neden: BTS7960 'açık' sinyali için 5 V ister, Pico 3,3 V verir. Dönüştürücü her kanalda 3,3 V'u 5 V'a çevirir. VBUS, Jetson'dan USB ile gelen 5 V'tur.

Dikkat: VBUS 5 V'tur. Pico'nun GP pinlerine asla doğrudan 5 V gelmemeli; 5 V yalnızca dönüştürücünün HV tarafına ve kartların VCC'sine gider.

Kontrol listesi: Motor kabloları sürücüye sıkı bağlı. · Sinyal kabloları tabloyla tek tek karşılaştırıldı. · Hiçbir GP pinine 5 V gelmiyor. · Pico'daki SURUCU ayarı karta uygun.

## Bölüm 9: Servo ve UBEC

UBEC'i 6,0 V'a ayarla, ölç, sonra servoyu bağla. Süre: 30 dk.

Aletler: Multimetre, Erkek-dişi ve erkek-erkek jumper, Bölüm 2'deki Servo-GND-Y.

### 9.1 UBEC'i ayarla ve ölç
- UBEC'in üzerindeki ya da kutusundaki voltaj seçimini (jumper ya da anahtar) 6,0 V yap. Kutusundaki tabloya bak.
- UBEC'in XT60 fişini Y'nin boş çıkışına tak. Bataryayı tak, ana şalteri aç.
- UBEC'in çıkış fişinde ortadaki kırmızı (+) ile kahverengi/siyah (−) delik arasını ölç: 5,9–6,1 V olmalı.
- Ana şalteri kapat, bataryayı çıkar.

Neden: Servo 12 V'a dayanamaz. UBEC bataryanın 12 V'unu servo için 6 V'a düşürür. Servo çok akım çektiği için Pico ya da Jetson'dan beslenmez.

Dikkat: 7 V'tan yüksek görürsen servoyu bağlama; ayarı düzelt. Servo bataryaya doğrudan asla bağlanmaz.

### 9.2 Servoyu bağla
- Servo fişinin 3 kablosu: açık renk (turuncu/sarı/beyaz) sinyal, ortadaki kırmızı +, koyu renk (kahve/siyah) −.
- Sinyal: erkek-dişi jumper'ın erkek ucunu servo fişinin sinyal deliğine, dişi ucunu Pico GP15 (20)'ye tak.
- +: erkek-erkek jumper ile servo fişinin + deliği → UBEC fişinin + deliği.
- −: Servo-GND-Y'nin bir erkek ucu servo fişinin − deliğine, diğer erkek ucu UBEC fişinin − deliğine, dişi ucu Pico GND (18)'e.
- Jumper uçlarını fişlere sokunca bir parça bantla sar, çıkmasın.

Neden: Servo gücünü UBEC'ten alır, komutu (hangi açıya döneceğini) Pico'dan alır. Sinyalin anlaşılması için ikisinin toprağı (−) birleşik olmalı; Y kablo bunu yapar.

Kontrol listesi: UBEC çıkışı 6,0 V ölçüldü. · Servo sinyali GP15'te. · Servo −, UBEC − ve Pico GND birleşik.

## Bölüm 10: Jetson, Pico ve kamerayı yerleştir

Üst katı kapat, Jetson'u, Pico'yu ve kamerayı sabitle, USB'leri tak. Süre: 1–2 saat.

Aletler: Aralayıcı seti, Çift taraflı köpük bant, Kablo bağı, 3B yazıcı (kamera direği).

### 10.1 Üst katı kapat
- Bütün kabloları üst kattaki deliklerden geçir. Üst plakayı ara direklere vidala.
- Kabloları kablo bağıyla topla: tekere ve direksiyon koluna değmesin. Ön tekerleri tam sağa ve tam sola çevirip kontrol et.

Neden: Virajda dönen teker gevşek kabloyu koparır. Kablo bağı bunu önler.

### 10.2 Jetson'u sabitle
- Jetson'u üst katın ortasına, aralayıcılarla vidala. Fanın üstü açık kalsın.
- M3 aralayıcı Jetson'un deliklerine girmezse M2.5 aralayıcı kullan; zorlama.
- Jetson kolundaki DC fişi Jetson'un DC girişine (yuvarlak siyah giriş) tak. Araçta 19 V adaptör kullanılmaz.

Neden: Jetson'un fanı kartı soğutur. Önü kapanırsa Jetson ısınır ve yavaşlar; araç görüntüyü geç işler.

### 10.3 Pico'yu sabitle
- Pico'yu Jetson'un yanına çift taraflı köpük bantla yapıştır (alttaki lehimler plakaya değmesin).
- Micro USB kablosuyla Jetson'un bir USB-A portuna bağla.

Neden: Bu kablo hem Pico'nun gücünü hem Jetson ile konuşmasını sağlar. Ayrıca VBUS pinindeki 5 V buradan gelir.

### 10.4 Kamerayı tak
- 3B baskı kamera direğini üst katın önüne vidala. Kamerayı öne ve biraz yere bakacak şekilde vidala.
- USB kablosunu Jetson'un bir USB-A portuna tak, kabloyu direğe kablo bağıyla tuttur.
- QR kodu gövdede görünür yere yapıştır.

Neden: Kamera yüksekte ve öne eğik olursa şeritleri uzaktan görür. Kod, kameranın açısını Bölüm 14'teki kalibrasyonla öğrenir.

Dikkat: Kamera açısı kalibrasyondan sonra değişirse kalibrasyon yeniden yapılır. Vidaları iyi sık.

Kontrol listesi: Jetson, Pico ve kamera sabit. · Kablolar tekere değmiyor. · Araç 20 × 30 × 25 cm içinde.

## Bölüm 11: Kontrol paneli: şalterler, buton, LED

İki şalteri, başlat butonunu ve LED'i kolay ulaşılan panele tak. Süre: 1 saat.

Aletler: 3B baskı kontrol paneli, Bölüm 2'deki buton ve LED kabloları.

### 11.1 Paneli hazırla
- Paneli 3B yazıcıda bas: iki şalter için şalterin satıcı sayfasındaki delik ölçüsüne göre dikdörtgen delik, buton için 16 mm yuvarlak delik, LED için 5 mm delik.
- Şalterlerin üstüne etiket yapıştır: 'ANA' ve 'MOTOR'.

Neden: Hakem ve sen aracı tek bakışta açıp kapatabilmelisin. Etiket, acil durumda yanlış şaltere basmanı önler.

### 11.2 Şalterleri yerleştir
- Ana şalteri ve motor kesme şalterini panele bastırarak oturt.
- Kabloların gerilmediğinden emin ol.

### 11.3 Buton ve LED'i bağla
- Butonun bir kablosu → Pico GP16 (21). Diğer kablosu → Pico GND (23).
- LED: dirençli (+) kablo → Pico GP17 (22). Diğer (−) kablo → Pico GND (28).

Neden: Pico, GP16'nın GND'ye değdiğini (butona basıldığını) anlar ve Jetson'a 'BUTON' yazar. Jetson hazır olunca GP17 üzerinden LED'i yakar.

Dikkat: Başlat butonu 50 puan değerinde. Hakemin kolayca basabileceği yerde olmalı.

Kontrol listesi: İki şalter etiketli ve yerinde. · Buton GP16'da, LED GP17'de.

## Bölüm 12: İlk enerji ve donanım testi

Kısa devre yok mu bak, sırayla enerji ver, her parçayı programla dene. Süre: 1 saat.

Aletler: Multimetre, Aracı tekerleri havada tutacak bir kutu, Dizüstü (Bölüm 4).

### 12.1 Enerji vermeden önce
- Aracı bir kutunun üstüne koy: tekerler havada olsun.
- Batarya takılı değilken: ana kablonun giriş fişinde + ile − arasını bip modunda ölç. Ötmemeli. Ötüyorsa bir yerde kısa devre var; bulmadan devam etme.

Neden: Kısa devreyi bataryasızken bulmak güvenlidir. Bataryayla bulursan sigorta yanar ya da kablo erir.

### 12.2 Sırayla enerji ver
- İki şalter kapalı. Bataryayı tak.
- Ana şalteri aç. Jetson'un yeşil ışığı yanmalı, fan dönmeli. Açılış ≈1 dakika sürer.
- Motor kesme şalteri şimdilik kapalı kalsın.

Neden: Önce beyin açılır, motorlar kapalı kalır. Böylece bir ayar yanlışsa araç birden hareket etmez.

### 12.3 Donanım testini çalıştır
- Dizüstünden bağlan (Bölüm 4: PowerShell'de ssh otonom@192.168.55.1 ya da VS Code terminali).
- Aşağıdaki iki satırı çalıştır. Program sırayla kamera, Pico, LED, buton, direksiyon ve motorları dener; her adımda ne yapacağını ekrana yazar.
- Buton adımında 10 saniye içinde butona bas. Direksiyon ve motor adımlarında 'doğru yöne döndü mü?' diye sorar: evetse Enter, hayırsa h yaz ve Enter.
- Motor adımına gelince motor kesme şalterini aç.

```bash
cd ~/otonomclaude/kod/jetson
python3 test_donanim.py
```

Neden: Parçaları tek tek denemek, sorun çıkarsa hangisi olduğunu hemen gösterir. Pistte deneseydin 'neden çalışmıyor?' sorusunun yüz cevabı olurdu.

Dikkat: '2) PICO' adımında hata verirse: Pico'nun USB kablosu takılı mı? Pico'da main.py var mı (Bölüm 5)? Yarışma servisi (Bölüm 14) çalışıyorsa önce durdur. Bölüm 3'teki usermod satırından sonra oturumu kapatıp açtın mı?

### 12.4 Ters çalışanı düzelt
- Düzeltmeler Pico'daki main.py'nin en üstündeki satırlarda yapılır.
- Nasıl: Pico'nun USB kablosunu Jetson'dan çıkar, okul bilgisayarına tak, Thonny'yi aç, STOP'a bas, File → Open → Raspberry Pi Pico → main.py. Satırı değiştir, Ctrl + S (doğrudan Pico'ya kaydeder). Kabloyu Jetson'a geri tak.

| Belirti | Düzeltme (main.py) |
|---|---||
| Sol teker geri dönüyor | SOL_MOTOR_TERS = True |
| Sağ teker geri dönüyor | SAG_MOTOR_TERS = True |
| Direksiyon ters | SERVO_TERS = True |
| Tekerler düz değil | Thonny'de Run'a bas, Shell'e P 1450 yaz, sonra P 1550; tekerleri düz yapan sayıyı SERVO_ORTA_US'e yaz |
| Motor hiç dönmüyor | SURUCU doğru mu? Shell'de ? yaz. Motor kesme şalteri açık mı? Sigorta sağlam mı? |
| Jetson yeniden başlıyor | Batarya zayıf olabilir (10,5 V altı). Şarj et; yine olursa bize yaz. |

Neden: Motor kablolarını ve servoyu söküp ters takmak yerine kodda tek kelimeyi değiştirmek daha hızlı ve hatasızdır.

### 12.5 Bataryaları karşılaştır
- Aynı testleri 2200 ve 4200 mAh ile yap. Hangisinin daha rahat sığdığını, aracın ağırlığını ve bir şarjla kaç dakika çalıştığını not al.
- Yarışta hangi bataryanın kullanılacağına bu ölçülere göre karar ver.

Kontrol listesi: Kısa devre yok. · Jetson bataryayla açılıyor. · test_donanim.py bütün adımları geçti. · Tekerler düz, yönler doğru.

## Bölüm 13: Kumanda ile sürüş (yalnız antrenman)

FlySky alıcıyı eşle, Pico'ya bağla, aracı elle sür. Süre: 1 saat.

Aletler: 4 kalem pil (AA, kumanda için), Dişi-dişi jumper, Alıcıyla gelen bind kablosu, Bölüm 2'deki 5V-Y ve 3V3-Y (1. araç).

### 13.1 Kumandayı hazırla
- Kumandaya 4 kalem pil tak, aç.
- Menüye girmek için OK tuşuna basılı tut. Menü adları kumandanın yazılım sürümüne göre biraz farklı olabilir.
- System setup → RX setup → Output mode: Serial kısmını i-BUS yap. Kaydetmek için CANCEL tuşuna basılı tut.
- Functions setup → Aux. channels: Channel 5 kaynağını SwA anahtarı yap. CANCEL'e basılı tutarak kaydet.

Neden: i-BUS, alıcının bütün kanalları tek kabloda göndermesidir; Pico'da tek pin (GP1) yeter. SwA anahtarı 'kumanda modu aç/kapat' düğmesi olur.

### 13.2 Alıcıyı eşle (bind)
- Bind kablosunu alıcının B/VCC pinine tak.
- Alıcıya güç ver (bir sonraki adımdaki bağlantıyla, Pico USB'den beslenirken). Alıcının ışığı hızlı yanıp söner.
- Kumanda kapalıyken BIND KEY tuşuna basılı tut ve kumandayı aç. Alıcının ışığı sürekli yanınca eşleşme tamam.
- Bind kablosunu çıkar, alıcının ve kumandanın gücünü kapatıp aç.

Neden: Eşleme, alıcının yalnız senin kumandanı dinlemesini sağlar.

### 13.3 Alıcıyı Pico'ya bağla
- Alıcının iBUS SERVO çıkışından 3 kablo: − (GND), + (5 V), S (sinyal).
- 1. araç: alıcı + → 5V-Y; 5V-Y'nin diğer ucu → dönüştürücü HV; 5V-Y'nin Pico ucu → VBUS (40). 3V3-Y: Pico 3V3(OUT) (36) → Pololu VDD ve dönüştürücü LV. Dönüştürücü GND → Pico GND (3). Alıcı − → Pico GND (8).
- Sinyal: alıcı S → dönüştürücü HV1, dönüştürücü LV1 → Pico GP1 (2).
- 2. araç: dönüştürücü 1'in boş 4. kanalını kullan: alıcı S → HV4, LV4 → Pico GP1 (2). Alıcı + → 5V-Y'nin 5. ucu. Alıcı − → dönüştürücü 1'in boştaki GND pini.

Neden: Alıcı 5 V ile çalışır; sinyali Pico'ya gelmeden dönüştürücüden geçer, böylece Pico'nun 3,3 V'luk pini korunur.

Dikkat: Alıcının sinyalini doğrudan Pico'ya bağlama; dönüştürücü Pico'yu korur.

### 13.4 Arıza güvenliğini (failsafe) ayarla
- Functions setup → Failsafe: Channel 5'i aç, SwA anahtarını yukarı (kapalı) konuma getir, CANCEL'e basılı tutarak kaydet.
- Böylece kumanda sinyali kesilirse alıcı 'kumanda kapalı' gönderir. Pico ayrıca 0,1 sn sinyal gelmezse aracı durdurur.

Neden: Kumandanın pili biterse ya da menzil dışına çıkarsan araç kendi kendine durur.

### 13.5 Tekerler havadayken dene
- Pico'yu okul bilgisayarına bağla, Thonny'de Run, Shell'e ? yaz: kumanda=var ve CH1, CH2, CH5 sayıları görünmeli. Çubukları oynat, ? yaz: sayılar 1000–2000 arası değişmeli.
- Pico'yu Jetson'a geri tak. SwA anahtarını aşağı indir: kumanda modu açılır. Sağ çubuk ileri-geri: hız; sağa-sola: direksiyon.
- Kumandayı kapat: tekerler 0,1 sn içinde durmalı. Durmuyorsa aracı yere indirme; failsafe ayarını tekrar yap.
- Hız sınırı main.py'de KUMANDA_MAKS_HIZ (başta 50). Yerde ilk sürüşü düşük hızla yap.

Dikkat: Kural: yarışta araçta kablosuz alıcı olmayacak. Yarıştan önce alıcıyı ve kablolarını sök. Kod alıcı yokken normal çalışır.

Kontrol listesi: ? komutunda kumanda=var. · SwA aşağıdayken araç kumandayla sürülüyor. · Kumanda kapanınca araç duruyor.

## Bölüm 14: Pist ve yazılım: aracı otonom çalıştır

Kamerayı kalibre et, renkleri ve tabelaları öğret, pistte dene, yarışmaya hazırla. Süre: Yarışmaya kadar.

Aletler: Bant ve metre (kalibrasyon için), Yerel test pisti, Ekran, klavye, fare (pencereleri görmek için).

### 14.1 Pencere açan programlar için Jetson'a ekran tak
- Kalibrasyon, renk ayarı ve şablon kaydı pencere açar. Jetson'a DisplayPort ekran, klavye ve fare tak ya da dizüstünden NoMachine ile bağlan (Bölüm 4). Jetson'da Ctrl + Alt + T ile terminal aç, komutları orada çalıştır.
- Her komuttan önce klasöre gir:

```bash
cd ~/otonomclaude/kod/jetson
```

Neden: ssh ile bağlıyken pencereler dizüstünde görünmez. Ekransız çalışmak gerekiyorsa --kayit ile resim kaydedip sonra bakarsın.

### 14.2 Kamerayı kalibre et
- Aracı düz zemine koy. Kameranın tam altındaki noktayı yere işaretle.
- Dört noktaya bant yapıştır: 20 cm sol + 30 cm ileri, 20 cm sağ + 30 cm ileri, 20 cm sağ + 80 cm ileri, 20 cm sol + 80 cm ileri.
- Programı çalıştır. Açılan pencerede dört banda aynı sırayla tıkla, s tuşuna bas. Kuşbakışı pencerede şeritler paralel görünmeli.

```bash
python3 kalibrasyon.py
```

Neden: Kod, görüntüdeki bir pikselin yerde kaç cm ötede olduğunu bu dört noktadan hesaplar. Böylece 'geçide 15 cm kala dur' gibi kuralları uygulayabilir.

### 14.3 Renkleri ve tabelaları öğret (yarışma salonunda tekrarla)
- renk_ayar.py çubuklu bir pencere açar. Nesneyi kameraya göster, maske penceresinde yalnız o nesne beyaz kalana kadar çubukları kaydır. p tuşuna bas: sayılar terminale yazılır. O sayıları ayarlar.py'deki aynı adlı satıra yaz (ör. TURUNCU = ...).
- sablon_kaydet.py ile her tabeladan 2–3 şablon kaydet: tabelayı kameranın 40–80 cm önüne koy, pencerede fareyle tabelanın etrafına kutu çiz, Enter'a bas. Farklı uzaklık ve açıdan 2–3 kez tekrarla.

```bash
python3 renk_ayar.py turuncu     # sari, kirmizi, yesil, mavi, beyaz
python3 sablon_kaydet.py yaya    # hemzemin, tumsek, sollama_serbest, cikmaz_yol, park
```

Neden: Salonun ışığı renkleri değiştirir. Yarışma salonunda yeniden öğretmek, aracın tabelaları ve engelleri doğru tanımasını sağlar.

### 14.4 Pistte dene
- Programı çalıştır. Butona bas: araç yeşil ışığı bekler, sonra gider. Ekran açıkken q tuşu programı kapatır, b tuşu buton yerine geçer.
- Hızları ve mesafeleri ayarlar.py'de küçük adımlarla değiştir (ör. HIZ_DUZ 60 → 55), kaydet, programı yeniden çalıştır, dene.

```bash
python3 ana.py --goster           # ne gördüğünü ve kararını ekranda gösterir
python3 ana.py --goster --kayit   # ayrıca kayit/ klasörüne yazar
```

Neden: Her seferinde tek sayıyı değiştirirsen neyin işe yaradığını anlarsın. Birden çok sayı değiştirirsen hangisinin sorun çıkardığını bulamazsın.

### 14.5 Yarışma modu (Jetson açılınca kendiliğinden başlasın)
- Terminalde (ssh ya da Jetson'da) sırayla:

```bash
cd ~/otonomclaude/kod/jetson
sed "s#User=otonom#User=$USER#; s#/home/otonom#$HOME#" otonom.service | sudo tee /etc/systemd/system/otonom.service > /dev/null
sudo systemctl daemon-reload
sudo systemctl enable otonom.service
```

Neden: İlk satır servis dosyasını senin kullanıcı adına ve ev klasörüne göre düzeltip yerine kopyalar; kullanıcı adın otonom olmasa da çalışır. Yarışta ekran ve klavye yok. Bu ayar sayesinde ana şalteri açınca program kendiliğinden başlar, LED yanar, butona basınca araç hazır olur.

Dikkat: Kapatmak için: sudo systemctl disable --now otonom.service. Servis açıkken test_donanim.py ya da Thonny Pico'ya bağlanamaz; önce servisi durdur: sudo systemctl stop otonom.service

### 14.6 Yarış öncesi kontrol listesi
- Wi-Fi kartı takılı değil (zarfta, hakeme gösterilebilir).
- Ethernet kablosu, USB-C kablosu ve FlySky alıcısı sökülü.
- Batarya dolu (12,4 V üstü). Yedek batarya çantada dolu.
- Araç 20 × 30 × 25 cm kutuya sığıyor, teker çapı 10 cm'den küçük.
- Ana şalter açılınca program kendiliğinden başlıyor, LED yanıyor; butona basınca araç ışığı bekliyor.

Kontrol listesi: Kalibrasyonda şeritler paralel. · Renk ve tabela şablonları kaydedildi. · Yerel pistte bir tur tamamlandı. · Servis açılışta başlıyor. · Yarış öncesi kontrol listesi tamam.

## Bölüm 15: Ek: Yerleşim planı ve tam kablo listesi

Hangi parça şasinin neresine konur, her kablo nereden nereye gider: iki araç için tek sayfada. Yazdır, takarken işaretle. Süre: Montaj boyunca.

Aletler: Bu sayfanın çıktısı, Kalem (takılan kabloyu işaretlemek için).

### 15.1 Önce yerleşimi gör
- Şasiyi önüne, ön tarafı (servo olan taraf) karşına bakacak şekilde koy. Şemada ÖN yukarıdadır.
- Alt kat: önde servo (şasiyle takılı gelir) ve UBEC; ortada batarya ve ana kablo; arkada motor sürücü ve iki motor.
- Üst kat: önde kamera direği; ortada Jetson; Jetson'un yanında Pico ve seviye dönüştürücü; arkada kontrol paneli.
- Plaka ölçüsü (Hiwonder): 270 mm boy, 120,5 mm en, 2 mm alüminyum. Arka kısım (uzun yarıklı taraf) geniş, ön kısım (servo tarafı, sivri uçlu) daha dardır.
- Jetson geliştirme kiti 100 × 79 mm'dir. Uzun kenarı aracın boyuna gelecek şekilde koy: yanda ≈40 mm boşluk kalır; Pico (21 × 51 mm) ve dönüştürücü buraya sığar.
- Parçayı plakanın en yakın vida deliğine göre yerleştir. Delik tutmazsa köpük bant ya da kablo bağı kullan; plakayı delme.

Neden: Ağır parçalar (batarya) altta ve ortada olursa araç devrilmez. Motor sürücü motorlara yakın olursa kalın motor kabloları kısa kalır. Pico Jetson'un yanında olursa USB kablosu kısa olur, sinyal kabloları tekerlere uzanmaz.

### 15.2 Kablo sırası
- Kabloları bu sırayla tak: önce güç (G), sonra motor (M), sonra Pico beslemesi (P), sonra sinyal (S), servo (V), buton (B), LED (L), en son USB (U).
- Her kabloyu taktıktan sonra tabloda o satırın No'sunu kalemle işaretle. Bütün satırlar işaretlenmeden bataryayı takma.

Neden: Güç kabloları kalın ve serttir; önce onlar yerleşir, ince jumper'lar sonra üstten geçer. İşaretlemek, bir kabloyu unutmanı ya da iki kez takmanı önler.

### 15.3 1. araç (Pololu): tam kablo listesi
- Bütün kablolar bunlar; başka kablo yok. Batarya bu sırada takılı olmasın.

| No | Nereden (parça · uç) | Nereye (parça · uç) | Kablo | Bölüm |
|---|---|---|---|---||
| G1 | Batarya · dişi XT60 | Ana kablo · erkek XT60 girişi | Bataryanın kendi kablosu | 7 |
| G2 | Ana kablo · dişi XT60 çıkışı (sigorta + ana şalter içinde) | XT60 Y-1 · erkek giriş | Fiş fişe | 7 |
| G3 | XT60 Y-1 · dişi çıkış A | XT60 Y-2 · erkek giriş | Fiş fişe | 7 |
| G4 | XT60 Y-2 · dişi çıkış A | Jetson kolu · erkek XT60 → 4 A sigorta → DC fiş → Jetson DC girişi | 16 AWG, Bölüm 2 | 10 |
| G5 | XT60 Y-2 · dişi çıkış B | UBEC · erkek XT60 girişi | UBEC'in kendi kablosu | 9 |
| G6 | XT60 Y-1 · dişi çıkış B | Motor kolu · erkek XT60 → motor şalteri → Pololu VIN (+) ve GND (−) klemensi | 16 AWG, Bölüm 2 | 8 |
| M1 | Sol motor · iki kablo | Pololu · M1A ve M1B klemensi | Motorun kablosu | 8 |
| M2 | Sağ motor · iki kablo | Pololu · M2A ve M2B klemensi | Motorun kablosu | 8 |
| S1 | Pico GP2 (pin 4) | Pololu · M1INA | Dişi-dişi jumper | 8 |
| S2 | Pico GP3 (pin 5) | Pololu · M1INB | Dişi-dişi jumper | 8 |
| S3 | Pico GP4 (pin 6) | Pololu · M1PWM | Dişi-dişi jumper | 8 |
| S4 | Pico GP6 (pin 9) | Pololu · M2INA | Dişi-dişi jumper | 8 |
| S5 | Pico GP7 (pin 10) | Pololu · M2INB | Dişi-dişi jumper | 8 |
| S6 | Pico GP8 (pin 11) | Pololu · M2PWM | Dişi-dişi jumper | 8 |
| S7 | Pico 3V3(OUT) (pin 36) | Pololu · VDD (kumanda takılıysa 3V3-Y ile) | Dişi-dişi jumper | 8 |
| S8 | Pico GND (pin 38) | Pololu · GND (sol kenardaki küçük pin) | Dişi-dişi jumper | 8 |
| V1 | Pico GP15 (pin 20) | Servo fişi · sinyal (turuncu/sarı/beyaz) | Erkek-dişi jumper | 9 |
| V2 | UBEC çıkış fişi · + (orta, kırmızı) | Servo fişi · + (orta, kırmızı) | Erkek-erkek jumper | 9 |
| V3 | Servo fişi · − + UBEC fişi · − | Pico GND (pin 18) | Servo-GND-Y | 9 |
| B1 | Buton · bir ayak | Pico GP16 (pin 21) | Bölüm 2'deki buton kablosu | 11 |
| B2 | Buton · diğer ayak | Pico GND (pin 23) | Bölüm 2'deki buton kablosu | 11 |
| L1 | LED · uzun bacak (+), 330 Ω dirençli | Pico GP17 (pin 22) | Bölüm 2'deki LED kablosu | 11 |
| L2 | LED · kısa bacak (−) | Pico GND (pin 28) | Bölüm 2'deki LED kablosu | 11 |
| U1 | Pico · micro USB | Jetson · USB-A | Micro USB veri kablosu | 10 |
| U2 | Kamera · USB | Jetson · USB-A | Kameranın kablosu | 10 |

Dikkat: Kumandayı (antrenman) kullanacaksan alıcı kabloları Bölüm 13'tedir. Yarışta alıcı sökülür.

### 15.4 2. araç (BTS7960): tam kablo listesi
- Bütün kablolar bunlar; başka kablo yok. Batarya bu sırada takılı olmasın.

| No | Nereden (parça · uç) | Nereye (parça · uç) | Kablo | Bölüm |
|---|---|---|---|---||
| G1 | Batarya · dişi XT60 | Ana kablo · erkek XT60 girişi | Bataryanın kendi kablosu | 7 |
| G2 | Ana kablo · dişi XT60 çıkışı (sigorta + ana şalter içinde) | XT60 Y-1 · erkek giriş | Fiş fişe | 7 |
| G3 | XT60 Y-1 · dişi çıkış A | XT60 Y-2 · erkek giriş | Fiş fişe | 7 |
| G4 | XT60 Y-2 · dişi çıkış A | Jetson kolu · erkek XT60 → 4 A sigorta → DC fiş → Jetson DC girişi | 16 AWG, Bölüm 2 | 10 |
| G5 | XT60 Y-2 · dişi çıkış B | UBEC · erkek XT60 girişi | UBEC'in kendi kablosu | 9 |
| G6 | XT60 Y-1 · dişi çıkış B | Motor kolu · erkek XT60 → motor şalteri → dişi XT60 | 16 AWG, Bölüm 2 | 8 |
| G7 | Motor kolu · dişi XT60 | XT60 Y-3 · erkek giriş | Fiş fişe | 8 |
| G8 | XT60 Y-3 · dişi çıkış A | Sol BTS · B+ (kırmızı) ve B− (siyah) | Kısa XT60 kablo, Bölüm 2 | 8 |
| G9 | XT60 Y-3 · dişi çıkış B | Sağ BTS · B+ (kırmızı) ve B− (siyah) | Kısa XT60 kablo, Bölüm 2 | 8 |
| M1 | Sol motor · iki kablo | Sol BTS · M+ ve M− | Motorun kablosu | 8 |
| M2 | Sağ motor · iki kablo | Sağ BTS · M+ ve M− | Motorun kablosu | 8 |
| P1 | Pico 3V3(OUT) (pin 36) | Dönüştürücü 1 LV ve dönüştürücü 2 LV | 3V3-Y (2 uç) | 8 |
| P2 | Pico VBUS (pin 40) | Dönüştürücü 1 HV, dönüştürücü 2 HV, sol BTS VCC, sağ BTS VCC (5. uç: alıcı +) | 5V-Y (5 uç) | 8 |
| P3 | Pico GND (pin 3) | Dönüştürücü 1 · GND | Dişi-dişi jumper | 8 |
| P4 | Pico GND (pin 8) | Dönüştürücü 2 · GND | Dişi-dişi jumper | 8 |
| P5 | Pico GND (pin 13) | Sol BTS · GND | Dişi-dişi jumper | 8 |
| P6 | Pico GND (pin 38) | Sağ BTS · GND | Dişi-dişi jumper | 8 |
| S1 | Pico GP2 (pin 4) → dönüştürücü 1 LV1 | Dönüştürücü 1 HV1 → sol BTS RPWM | 2 dişi-dişi jumper | 8 |
| S2 | Pico GP3 (pin 5) → dönüştürücü 1 LV2 | Dönüştürücü 1 HV2 → sol BTS LPWM | 2 dişi-dişi jumper | 8 |
| S3 | Pico GP4 (pin 6) → dönüştürücü 1 LV3 | Dönüştürücü 1 HV3 → sol BTS R_EN + L_EN | Jumper + EN-Y | 8 |
| S4 | Pico GP6 (pin 9) → dönüştürücü 2 LV1 | Dönüştürücü 2 HV1 → sağ BTS RPWM | 2 dişi-dişi jumper | 8 |
| S5 | Pico GP7 (pin 10) → dönüştürücü 2 LV2 | Dönüştürücü 2 HV2 → sağ BTS LPWM | 2 dişi-dişi jumper | 8 |
| S6 | Pico GP8 (pin 11) → dönüştürücü 2 LV3 | Dönüştürücü 2 HV3 → sağ BTS R_EN + L_EN | Jumper + EN-Y | 8 |
| V1 | Pico GP15 (pin 20) | Servo fişi · sinyal (turuncu/sarı/beyaz) | Erkek-dişi jumper | 9 |
| V2 | UBEC çıkış fişi · + (orta, kırmızı) | Servo fişi · + (orta, kırmızı) | Erkek-erkek jumper | 9 |
| V3 | Servo fişi · − + UBEC fişi · − | Pico GND (pin 18) | Servo-GND-Y | 9 |
| B1 | Buton · bir ayak | Pico GP16 (pin 21) | Bölüm 2'deki buton kablosu | 11 |
| B2 | Buton · diğer ayak | Pico GND (pin 23) | Bölüm 2'deki buton kablosu | 11 |
| L1 | LED · uzun bacak (+), 330 Ω dirençli | Pico GP17 (pin 22) | Bölüm 2'deki LED kablosu | 11 |
| L2 | LED · kısa bacak (−) | Pico GND (pin 28) | Bölüm 2'deki LED kablosu | 11 |
| U1 | Pico · micro USB | Jetson · USB-A | Micro USB veri kablosu | 10 |
| U2 | Kamera · USB | Jetson · USB-A | Kameranın kablosu | 10 |

Dikkat: VBUS 5 V'tur: yalnız dönüştürücünün HV tarafına ve BTS VCC'lerine gider. Hiçbir GP pinine 5 V değmemeli.

### 15.5 Pico'nun her pini: hangi araçta neye gider
- Kablo takarken Pico'yu USB yukarıda tut: sol kenar yukarıdan aşağı 1–20, sağ kenar aşağıdan yukarı 21–40.

| Pico pini | 1. araç (Pololu) | 2. araç (BTS7960) |
|---|---|---||
| GP1 (2) | Kumanda iBUS (yalnız antrenman) | Kumanda iBUS (yalnız antrenman) |
| GND (3) | Kumanda dönüştürücü GND (antrenman) | Dönüştürücü 1 GND |
| GP2 (4) | M1INA | Dön. 1 LV1 → sol RPWM |
| GP3 (5) | M1INB | Dön. 1 LV2 → sol LPWM |
| GP4 (6) | M1PWM | Dön. 1 LV3 → sol EN |
| GND (8) | Alıcı − (antrenman) | Dönüştürücü 2 GND |
| GP6 (9) | M2INA | Dön. 2 LV1 → sağ RPWM |
| GP7 (10) | M2INB | Dön. 2 LV2 → sağ LPWM |
| GP8 (11) | M2PWM | Dön. 2 LV3 → sağ EN |
| GND (13) | — | Sol BTS GND |
| GND (18) | Servo-GND-Y | Servo-GND-Y |
| GP15 (20) | Servo sinyali | Servo sinyali |
| GP16 (21) | Buton | Buton |
| GP17 (22) | LED + | LED + |
| GND (23) | Buton | Buton |
| GND (28) | LED − | LED − |
| 3V3(OUT) (36) | Pololu VDD | 3V3-Y → iki dönüştürücü LV |
| GND (38) | Pololu GND | Sağ BTS GND |
| VBUS (40) | 5V-Y → kumanda (antrenman) | 5V-Y → iki dönüştürücü HV, iki BTS VCC |
| Diğer pinler | Boş | Boş |

Neden: Bir pine yalnız bir kablo takılır. Bir pinden birden çok yere gidiyorsa Bölüm 2'deki Y jumper kullanılır.

Kontrol listesi: Parçalar yerleşim planındaki yerinde. · Tablodaki bütün satırlar işaretlendi. · Hiçbir kablo tekere ya da direksiyon koluna değmiyor. · Pico pin tablosu ile kablolar tek tek karşılaştırıldı.
