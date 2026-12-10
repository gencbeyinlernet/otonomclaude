"""Kusbakisi kalibrasyonu: yere 4 isaret koyun, kamera goruntusunde sirayla tiklayin.

Hazirlik (araba duz zeminde, tekerler duz):
  Kameranin tam altindaki noktayi yere isaretleyin (cekul ya da gonye ile). Oradan ileri dogru olcun:
    1) sol-yakin : 20 cm sola, 30 cm ileri
    2) sag-yakin : 20 cm saga, 30 cm ileri
    3) sag-uzak  : 20 cm saga, 80 cm ileri
    4) sol-uzak  : 20 cm sola, 80 cm ileri
  Bu 4 noktaya kucuk siyah bant ya da para koyun.
Calistirin:  python3 kalibrasyon.py   -> 4 noktaya sirayla tiklayin -> 's' kaydet, 'r' yeniden, 'q' cik.
Sonuc kalibrasyon.json dosyasina yazilir; ana program bunu otomatik kullanir.
"""
import json

import cv2
import numpy as np

import ayarlar as A
from kamera import Kamera
import kusbakisi

ADLAR = ["1 sol-yakin", "2 sag-yakin", "3 sag-uzak", "4 sol-uzak"]
noktalar = []


def tikla(olay, x, y, *_):
    if olay == cv2.EVENT_LBUTTONDOWN and len(noktalar) < 4:
        noktalar.append((float(x), float(y)))
        print(ADLAR[len(noktalar) - 1], "=", (x, y))


def main():
    kam = Kamera()
    cv2.namedWindow("kamera")
    cv2.setMouseCallback("kamera", tikla)
    print("Sirayla tiklayin:", ", ".join(ADLAR))
    while True:
        kare = kam.oku()
        if kare is None:
            continue
        g = kare.copy()
        for i, p in enumerate(noktalar):
            cv2.circle(g, (int(p[0]), int(p[1])), 6, (0, 0, 255), -1)
            cv2.putText(g, str(i + 1), (int(p[0]) + 8, int(p[1]) - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        if len(noktalar) < 4:
            cv2.putText(g, "Tikla: " + ADLAR[len(noktalar)], (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
        else:
            H = cv2.getPerspectiveTransform(np.float32(noktalar), np.float32(
                [((x - A.IPM_X_MIN) * A.IPM_PX_CM, (A.IPM_Y_MAX - y) * A.IPM_PX_CM) for x, y in A.YER_NOKTALARI_CM]))
            gen = (A.IPM_X_MAX - A.IPM_X_MIN) * A.IPM_PX_CM
            yuk = (A.IPM_Y_MAX - A.IPM_Y_MIN) * A.IPM_PX_CM
            cv2.imshow("kusbakisi (cizgiler paralel olmali)", cv2.warpPerspective(kare, H, (gen, yuk)))
            cv2.putText(g, "s: kaydet  r: yeniden", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        cv2.imshow("kamera", g)
        tus = cv2.waitKey(30) & 0xFF
        if tus == ord("q"):
            break
        if tus == ord("r"):
            noktalar.clear()
        if tus == ord("s") and len(noktalar) == 4:
            with open(kusbakisi.KALIBRASYON_DOSYASI, "w", encoding="utf-8") as f:
                json.dump({"yer_cm": A.YER_NOKTALARI_CM, "goruntu_px": noktalar}, f, indent=1)
            print("Kaydedildi:", kusbakisi.KALIBRASYON_DOSYASI)
            break
    kam.kapat()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
