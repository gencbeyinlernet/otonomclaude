"""Tabela tanima: renkli/beyaz levha adaylarini bul, kayitli sablonlarla karsilastir.

Sablonlar 'sablonlar/' klasorundedir; dosya adi tabelanin adidir:
  yaya.png, hemzemin.png, tumsek.png, sollama_serbest.png, cikmaz_yol.png, park.png
Sablonlari yarismadaki gercek tabelalarin fotografindan sablon_kaydet.py ile cikarin.
"""
import glob
import os

import cv2
import numpy as np

import ayarlar as A

BOYUT = 48
KLASOR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sablonlar")


def _hazirla(kesit):
    k = cv2.resize(kesit, (BOYUT, BOYUT), interpolation=cv2.INTER_AREA)
    return cv2.GaussianBlur(k, (3, 3), 0)


class TabelaTanima:
    def __init__(self, klasor=KLASOR):
        self.sablonlar = {}
        for yol in sorted(glob.glob(os.path.join(klasor, "*.png")) + glob.glob(os.path.join(klasor, "*.jpg"))):
            ad = os.path.splitext(os.path.basename(yol))[0].split("-")[0]  # yaya-2.png da 'yaya' sayilir
            img = cv2.imread(yol)
            if img is not None:
                self.sablonlar.setdefault(ad, []).append(_hazirla(img))

    def adaylar(self, kare_hsv):
        """Mavi, kirmizi ve beyaz levha seklindeki bolgeleri dondurur (x, y, w, h)."""
        h, w = kare_hsv.shape[:2]
        ust = kare_hsv[: int(h * 0.6)]  # tabelalar goruntunun ust kisminda
        maskeler = [
            cv2.inRange(ust, A.MAVI[0], A.MAVI[1]),
            cv2.bitwise_or(cv2.inRange(ust, A.KIRMIZI_1[0], A.KIRMIZI_1[1]),
                           cv2.inRange(ust, A.KIRMIZI_2[0], A.KIRMIZI_2[1])),
            cv2.inRange(ust, (0, 0, 190), (179, 50, 255)),
        ]
        kutular = []
        for m in maskeler:
            m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
            kont, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for c in kont:
                x, y, bw, bh = cv2.boundingRect(c)
                if bw * bh < 300 or bw * bh > 40000:
                    continue
                if not 0.6 < bw / float(bh) < 1.6:
                    continue
                kutular.append((x, y, bw, bh))
        return kutular

    def bul(self, kare_bgr, kare_hsv):
        """En iyi eslesen tabela: (ad, benzerlik, kutu) ya da None."""
        if not self.sablonlar:
            return None
        en_iyi = None
        H, W = kare_bgr.shape[:2]
        for x, y, w, h in self.adaylar(kare_hsv):
            p = int(0.08 * max(w, h))
            kesit = kare_bgr[max(0, y - p):min(H, y + h + p), max(0, x - p):min(W, x + w + p)]
            if kesit.size == 0:
                continue
            k = _hazirla(kesit)
            for ad, liste in self.sablonlar.items():
                for s in liste:
                    puan = float(cv2.matchTemplate(k, s, cv2.TM_CCOEFF_NORMED)[0, 0])
                    if puan > A.TABELA_ESIK and (en_iyi is None or puan > en_iyi[1]):
                        en_iyi = (ad, puan, (x, y, w, h))
        return en_iyi
