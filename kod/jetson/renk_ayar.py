"""Renk ayari: kaydiricilarla HSV araligini bulun, ayarlar.py'ye yazin.

Kullanim: python3 renk_ayar.py turuncu     (beyaz, kirmizi, turuncu, sari, yesil, mavi)
Pistteki nesneyi kameraya gosterin; maske penceresinde yalnizca o nesne beyaz kalana kadar
kaydiricilari oynatin. 'p' ile sayilari ekrana yazar; o sayilari ayarlar.py'de ilgili satira koyun.
"""
import sys

import cv2

import ayarlar as A
from kamera import Kamera

BASLANGIC = {
    "beyaz": ((0, 0, A.BEYAZ_V_MIN), (179, A.BEYAZ_S_MAX, 255)),
    "kirmizi": A.KIRMIZI_1, "turuncu": A.TURUNCU, "sari": A.SARI, "yesil": A.YESIL, "mavi": A.MAVI,
}


def main():
    ad = sys.argv[1] if len(sys.argv) > 1 else "turuncu"
    alt, ust = BASLANGIC[ad]
    cv2.namedWindow("ayar")
    for i, k in enumerate("HSV"):
        mx = 179 if k == "H" else 255
        cv2.createTrackbar(k + " alt", "ayar", alt[i], mx, lambda *_: None)
        cv2.createTrackbar(k + " ust", "ayar", ust[i], mx, lambda *_: None)
    kam = Kamera()
    while True:
        kare = kam.oku()
        if kare is None:
            continue
        a = tuple(cv2.getTrackbarPos(k + " alt", "ayar") for k in "HSV")
        u = tuple(cv2.getTrackbarPos(k + " ust", "ayar") for k in "HSV")
        m = cv2.inRange(cv2.cvtColor(kare, cv2.COLOR_BGR2HSV), a, u)
        cv2.imshow("kamera", kare)
        cv2.imshow("maske", m)
        tus = cv2.waitKey(30) & 0xFF
        if tus == ord("p"):
            print("%s = (%s, %s)" % (ad.upper(), a, u))
        if tus == ord("q"):
            break
    kam.kapat()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
