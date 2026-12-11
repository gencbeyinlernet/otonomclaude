"""Tum ayarlar tek yerde. Deneme turunda salonun isigina gore buradaki sayilari degistirin.

Birimler: mesafe cm, aci derece, hiz % (motor gucu), sure saniye.
HSV renk araliklari OpenCV olceginde: H 0-179, S 0-255, V 0-255.
"""

# ---------------- Kamera ----------------
KAMERA_NO = 0                 # /dev/video0
GENISLIK, YUKSEKLIK = 640, 480
FPS = 30
POZLAMA_KILIT = True          # otomatik pozlamayi kapat (isik degisince renkler kaymasin)
POZLAMA_DEGERI = 40           # 100 us birimi: 40 = 4 ms (hareket bulanikligini azaltir)

# ---------------- Kusbakisi (IPM) ----------------
# Yerdeki 4 noktanin (cm) kameradaki piksel karsiligi. kalibrasyon.py bunlari olcup
# kalibrasyon.json dosyasina yazar; dosya varsa asagidaki varsayilanlarin yerine o kullanilir.
# x: aracin ortasindan saga (+) / sola (-), y: kameranin altindan ileri.
YER_NOKTALARI_CM = [(-20, 30), (20, 30), (20, 80), (-20, 80)]
# Varsayilan pikseller: 21 cm yukseklikte, 30 derece asagi bakan, ~100 derece acili kamera modeli.
GORUNTU_NOKTALARI_PX = [(172.8, 263.5), (467.2, 263.5), (387.3, 166.6), (252.7, 166.6)]
IPM_X_MIN, IPM_X_MAX = -50, 50     # kusbakisi goruntunun kapsadigi yanal alan (cm)
IPM_Y_MIN, IPM_Y_MAX = 8, 108      # kusbakisi goruntunun kapsadigi ileri alan (cm)
IPM_PX_CM = 4                      # 1 cm = 4 piksel -> 400 x 400 goruntu
KAMERA_TAMPON_CM = 5               # kameranin altindan on tampona mesafe

# ---------------- Pist olculeri ----------------
SERIT_GENISLIGI_CM = 50
CIZGI_GENISLIGI_CM = 5

# ---------------- Renkler (HSV) ----------------
BEYAZ_S_MAX, BEYAZ_V_MIN = 60, 170           # beyaz serit: dusuk doygunluk, yuksek parlaklik
KIRMIZI_1 = ((0, 120, 90), (8, 255, 255))   # kirmizi iki aralikta (H 0-8 ve 170-179)
KIRMIZI_2 = ((170, 120, 90), (179, 255, 255))
TURUNCU = ((9, 140, 120), (22, 255, 255))     # sollanacak arac
SARI = ((23, 110, 120), (35, 255, 255))       # tumsek ve sari araclar
YESIL = ((45, 90, 90), (90, 255, 255))
MAVI = ((95, 120, 70), (130, 255, 255))       # tabelalar ve bolge isaretleri

# ---------------- Trafik isigi ----------------
ISIK_BOLGESI = (0.45, 0.0, 1.0, 0.55)  # goruntunun sag-ust kismi (x1, y1, x2, y2 oranlari)
ISIK_LAMBA_V_MIN = 200                 # yanan lamba cok parlaktir
ISIK_MIN_ALAN = 25                     # piksel
YESIL_ONAY_KARE = 3                    # yesili art arda bu kadar karede gorunce kalk

# ---------------- Surus ----------------
AKS_MESAFESI_CM = 20.5                 # on-arka teker ekseni arasi (sasi gelince olcun)
KAMERA_ARKA_AKS_CM = 22                # kameranin altindan arka aksa mesafe
MAKS_DIREKSIYON_DERECE = 28            # servo +-100 oldugunda tekerlerin acisi (olcun)
ILERI_BAKIS_CM = 45                    # Pure Pursuit: kac cm ileriye bakarak donulecek
HIZ_DUZ = 60                           # duz yolda motor gucu (%)
HIZ_VIRAJ = 40                         # keskin virajda (%)
HIZ_YAVAS = 30                         # gecit, tumsek, park yaklasmasi (%)
HIZ_CM_S_YUZDE = 1.6                   # %1 motor gucu kac cm/s eder (duz zeminde olcun)

# ---------------- Gorevler ----------------
GECIT_DURMA_CM = 15                    # gecide bu kadar kala dur (kural <= 30 cm)
GECIT_BEKLEME_S = 5.8                  # kural >= 5 sn; guvenlik payi
GECIT_YAVASLA_CM = 60                  # gecit bu kadar yakinsa yavasla
GECIT_GECIS_S = 2.0                    # bekledikten sonra bu sure gecit aranmaz
TUMSEK_YAVASLA_CM = 50
TUMSEK_GECIS_S = 1.5                   # tumsegin ustunde direksiyon sabit
SOLLAMA_BASLA_CM = 70                  # "sollama serbest" tabelasi goruldukten sonra: bu kadar yakinsa solla
SOLLAMA_TABELASIZ_CM = 45              # tabela okunamadiysa: arac bu kadar yaklasinca yine de solla
SOLLAMA_SOLA_S = 1.0                   # sola gecis suresi
SOLLAMA_YANINDA_S = 1.6                # sol seritte, aracin yanindan gecis suresi
SOLLAMA_SAGA_S = 1.0                   # saga donus suresi
SOLLAMA_DIREKSIYON = 55                # serit degistirirken direksiyon (%)
KAVSAK_SAG_S = 2.2                     # cikmaz yol kavsaginda saga donus suresi
KAVSAK_DIREKSIYON = 85
PARK_DURMA_PAYI_CM = 4                 # kirmizi alanin ucuna bu kadar kala dur
TABELA_ONAY_KARE = 3                   # tabelayi art arda bu kadar karede gorunce kabul et
TABELA_ESIK = 0.55                     # sablon benzerlik esigi (0-1)
SERIT_KAYIP_S = 0.5                    # serit bu kadar sure gorunmezse dur

# ---------------- Baglanti ----------------
PICO_PORT = "/dev/ttyACM0"
PICO_BAUD = 115200
KAYIT_KLASORU = "kayit"                # her turun goruntuleri ve kararlari
KAYIT_HER_N_KARE = 5
