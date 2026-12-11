"""Kamera olmadan, bilgisayarda yapay goruntulerle algilama ve gorev testleri.

Kullanim: python3 sentetik_test.py      (tum testler 'TAMAM' yazmali)
Yerin kusbakisi resmi cizilir, kalibrasyonun tersiyle kamera goruntusune cevrilir,
sonra arabanin gercek kodu bu goruntu uzerinde calistirilir.
"""
import cv2
import numpy as np

import ayarlar as A
import nesneler as N
from gorev import Gorev
from kusbakisi import Kusbakisi
from serit import Serit, pure_pursuit

kb = Kusbakisi()
GEN, YUK = kb.gen, kb.yuk
GRI = (90, 90, 90)
sonuc = []


def zemin():
    return np.full((YUK, GEN, 3), GRI, np.uint8)


def px(x, y):
    return int((x - A.IPM_X_MIN) * A.IPM_PX_CM), int((A.IPM_Y_MAX - y) * A.IPM_PX_CM)


def dikdortgen(img, x1, y1, x2, y2, renk):
    cv2.rectangle(img, px(x1, y2), px(x2, y1), renk, -1)


def cizgi(img, f, renk=(255, 255, 255), kesikli=False):
    """x = f(y) olan 5 cm kalinlikta cizgi."""
    for y in np.arange(A.IPM_Y_MIN - 5, A.IPM_Y_MAX + 5, 0.5):
        if kesikli and (y % 20) >= 10:
            continue
        x = f(y)
        cv2.line(img, px(x - 2.5, y), px(x + 2.5, y), renk, 2)


def kameraya(ust):
    """Kusbakisi resmini kamera goruntusune cevir (ustu bos duvar)."""
    kare = cv2.warpPerspective(ust, kb.H_ters, (A.GENISLIK, A.YUKSEKLIK), borderValue=GRI)
    gurultu = np.random.default_rng(1).normal(0, 4, kare.shape)
    return np.clip(kare + gurultu, 0, 255).astype(np.uint8)


def kontrol(ad, kosul, bilgi=""):
    sonuc.append(kosul)
    print("%-38s %s  %s" % (ad, "TAMAM" if kosul else "HATA ", bilgi))


def serit_testi(ad, sol, sag, beklenen_merkez, tolerans=4):
    ust = zemin()
    cizgi(ust, sol, kesikli=True)
    cizgi(ust, sag)
    kare = kameraya(ust)
    s = Serit(kb).bul(kb.donustur(kare))
    m = s["merkez_x"]
    ok = m is not None and abs(m - beklenen_merkez) < tolerans
    kontrol(ad, ok, "merkez=%s direksiyon=%s" % (None if m is None else round(m, 1),
                                                  None if m is None else round(pure_pursuit(m, s["hedef_y"]))))
    return s


serit_testi("Serit: duz, ortada", lambda y: -25, lambda y: 25, 0)
serit_testi("Serit: 8 cm saga kaymis", lambda y: -33, lambda y: 17, -8)
s = serit_testi("Serit: saga viraj", lambda y: -25 + 0.006 * y * y, lambda y: 25 + 0.006 * y * y,
                0.006 * 45 * 45)

# Yaya gecidi: seride paralel beyaz cubuklar, 50-80 cm ileride
ust = zemin()
cizgi(ust, lambda y: -25, kesikli=True)
cizgi(ust, lambda y: 25)
for x in range(-20, 21, 10):
    dikdortgen(ust, x - 2.5, 50, x + 2.5, 80, (255, 255, 255))
kare = kameraya(ust)
ipm = kb.donustur(kare)
g = N.gecit_bul(Serit(kb).bul(ipm)["maske"])
kontrol("Yaya gecidi bulundu", g is not None and g[0] == "yaya" and abs(g[1] - (50 - A.KAMERA_TAMPON_CM)) < 6,
        str(g))

# Tek enine cizgi gecit sayilmamali
ust = zemin()
cizgi(ust, lambda y: -25, kesikli=True)
cizgi(ust, lambda y: 25)
dikdortgen(ust, -25, 60, 25, 65, (255, 255, 255))
g = N.gecit_bul(Serit(kb).bul(kb.donustur(kameraya(ust)))["maske"])
kontrol("Tek enine cizgi gecit degil", g is None, str(g))

# Hiz tumsegi: sari-siyah, 40-70 cm
ust = zemin()
cizgi(ust, lambda y: -25, kesikli=True)
cizgi(ust, lambda y: 25)
dikdortgen(ust, -50, 40, 50, 70, (0, 0, 0))
for x in range(-50, 50, 20):
    dikdortgen(ust, x, 40, x + 10, 70, (0, 220, 255))
ipm_hsv = cv2.cvtColor(kb.donustur(kameraya(ust)), cv2.COLOR_BGR2HSV)
tm = N.tumsek_bul(ipm_hsv)
kontrol("Hiz tumsegi bulundu", tm is not None and abs(tm - (40 - A.KAMERA_TAMPON_CM)) < 6, str(tm))

# Kirmizi park alani: 28 cm genis, 40 cm derin, 45-85 cm ileride (uzak kenar gorunur)
ust = zemin()
dikdortgen(ust, -14, 45, 14, 85, (30, 30, 220))
p = N.park_alani(cv2.cvtColor(kb.donustur(kameraya(ust)), cv2.COLOR_BGR2HSV))
kontrol("Kirmizi park alani bulundu", p is not None and abs(p["x"]) < 3 and abs(p["yakin"] - 40) < 4
        and abs(p["uzak"] - 80) < 4, str(p and {k: round(v, 1) for k, v in p.items()}))

# Trafik isigi: sag ustte kutu, yesil lamba yaniyor
for renk_ad, bgr in (("yesil", (80, 255, 60)), ("kirmizi", (40, 40, 255))):
    kare = np.full((A.YUKSEKLIK, A.GENISLIK, 3), 70, np.uint8)
    cv2.rectangle(kare, (520, 40), (560, 150), (20, 20, 20), -1)
    cy = 130 if renk_ad == "yesil" else 60
    cv2.circle(kare, (540, cy), 11, bgr, -1)
    cv2.circle(kare, (540, cy), 6, tuple(min(255, c + 120) for c in bgr), -1)
    i = N.trafik_isigi(cv2.cvtColor(kare, cv2.COLOR_BGR2HSV))
    kontrol("Trafik isigi: " + renk_ad, i == renk_ad, str(i))

# Turuncu arac: alt kenari yerde (0, 60) noktasina degiyor
kare = np.full((A.YUKSEKLIK, A.GENISLIK, 3), 90, np.uint8)
u, v = cv2.perspectiveTransform(np.float32([[[0, 60]]]), np.linalg.inv(kb.H_goruntu_yer))[0, 0]
cv2.rectangle(kare, (int(u - 45), int(v - 70)), (int(u + 45), int(v)), (0, 120, 255), -1)
t = N.turuncu_arac(cv2.cvtColor(kare, cv2.COLOR_BGR2HSV), kb)
kontrol("Turuncu arac ve mesafesi", t is not None and abs(t[0]) < 3 and abs(t[1] - (60 - A.KAMERA_TAMPON_CM)) < 3,
        str(t and (round(t[0], 1), round(t[1], 1))))

# ---------------- Gorev senaryosu ----------------
duz = {"merkez_x": 0.0, "hedef_y": A.ILERI_BAKIS_CM}
g = Gorev()
zaman = 0.0
dt = 1 / 30.0


def kos(sure, **algi):
    global zaman
    son = None
    for _ in range(int(sure / dt)):
        a = {"serit": duz}
        a.update(algi)
        son = g.adim(a, zaman)
        zaman += dt
    return son


kos(0.5)
kontrol("Butonsuz hareket yok", g.durum == "BEKLE_BUTON")
kos(dt, buton=True)
kos(0.5, isik="kirmizi")
kontrol("Kirmizida bekliyor", g.durum == "BEKLE_ISIK")
kos(0.2, isik="yesil")
kontrol("Yesilde kalkti (<0.2 sn)", g.durum == "SERIT")
kos(0.1, gecit=("yaya", 14))
kontrol("Gecit onunde durdu", g.durum == "DUR_GECIT")
kos(5.0)
kontrol("5 sn dolmadan kalkmadi", g.durum == "DUR_GECIT")
kos(1.0, gecit=("yaya", 10))
kontrol("5.8 sn sonra devam, ayni gecitte tekrar durmadi", g.durum == "SERIT")
kos(1.5)
kos(0.1, tumsek=30)
kontrol("Tumsekte yavasladi", g.durum == "TUMSEK")
kos(0.5, tumsek=10)
kos(2.0)
kontrol("Tumsekten sonra seride dondu", g.durum == "SERIT")
kos(0.1, turuncu=(2.0, 65.0))
kontrol("Tabela yokken 65 cm'de sollamadi", g.durum == "SERIT")
for _ in range(A.TABELA_ONAY_KARE):
    kos(dt, tabela="sollama_serbest")
kos(0.1, turuncu=(2.0, 65.0))
kontrol("Tabeladan sonra sollamaya basladi", g.durum == "SOLLAMA")
kos(A.SOLLAMA_SOLA_S + A.SOLLAMA_YANINDA_S + A.SOLLAMA_SAGA_S + 0.2)
kontrol("Sollama bitti, kendi seridinde", g.durum == "SERIT" and g.sollama_yapildi)
for _ in range(A.TABELA_ONAY_KARE):
    kos(dt, tabela="cikmaz_yol")
kos(0.5)
kontrol("Cikmaz yol tabelasi hatirlandi", g.kavsak_bekle and g.durum == "SERIT")
kos(0.1, sag_bosluk=True)
kontrol("Kavsakta saga dondu", g.durum == "KAVSAK_SAG")
kos(A.KAVSAK_SAG_S + 0.2)
kontrol("Donus bitti", g.durum == "SERIT" and not g.kavsak_bekle)
kos(0.5, serit={"merkez_x": None, "hedef_y": 45})
kontrol("Serit kaybolunca durdu", g.durum == "KAYIP")
kos(0.2)
kontrol("Serit gorununce devam", g.durum == "SERIT")
kos(dt, tabela="park")
kos(0.1, park={"x": 0.0, "yakin": 40.0, "uzak": 80.0, "uzak_gorunur": True})
kontrol("Park alanina yoneldi", g.durum == "PARK")
for u in range(80, -1, -2):
    if g.durum == "BITTI":
        break
    kos(dt * 3, park={"x": 0.0, "yakin": u - 40.0, "uzak": float(u), "uzak_gorunur": True})
kontrol("Kirmizi alanda durdu (BITTI)", g.durum == "BITTI")

print()
print("SONUC: %d/%d test gecti" % (sum(sonuc), len(sonuc)))
raise SystemExit(0 if all(sonuc) else 1)
