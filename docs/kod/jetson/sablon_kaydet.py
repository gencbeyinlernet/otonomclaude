"""Tabela sablonu kaydetme. Tabelayi kameranin 40-80 cm onune koyun.

Kullanim: python3 sablon_kaydet.py yaya
  (adlar: yaya, hemzemin, tumsek, sollama_serbest, cikmaz_yol, park)
Pencerede fareyle tabelanin etrafina kutu cizin, ENTER'a basin. Ayni tabela icin birkac kez
(farkli uzaklik/aci) kaydedin: yaya-1.png, yaya-2.png ... hepsi 'yaya' sayilir.
"""
import glob
import os
import sys

import cv2

from kamera import Kamera
from tabela import KLASOR


def main():
    ad = sys.argv[1]
    os.makedirs(KLASOR, exist_ok=True)
    kam = Kamera()
    print("Tabela ekranda iken SPACE'e basin.")
    while True:
        kare = kam.oku()
        cv2.imshow("kamera", kare)
        tus = cv2.waitKey(30) & 0xFF
        if tus == ord(" "):
            break
        if tus == ord("q"):
            return
    x, y, w, h = cv2.selectROI("kamera", kare, showCrosshair=False)
    if w and h:
        n = len(glob.glob(os.path.join(KLASOR, ad + "-*.png"))) + 1
        yol = os.path.join(KLASOR, "%s-%d.png" % (ad, n))
        cv2.imwrite(yol, kare[y:y + h, x:x + w])
        print("Kaydedildi:", yol)
    kam.kapat()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
