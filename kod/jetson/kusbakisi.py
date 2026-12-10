"""Kusbakisi (IPM): kamera goruntusunu yukaridan bakiyormus gibi duzlestirir.

Boylece yerdeki her piksel sabit bir cm olcusune karsilik gelir; serit ve gecit
mesafeleri dogrudan santimetre olarak olculur.
"""
import json
import os

import cv2
import numpy as np

import ayarlar as A

KALIBRASYON_DOSYASI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kalibrasyon.json")


def _noktalar():
    if os.path.exists(KALIBRASYON_DOSYASI):
        with open(KALIBRASYON_DOSYASI, encoding="utf-8") as f:
            veri = json.load(f)
        return veri["yer_cm"], veri["goruntu_px"]
    return A.YER_NOKTALARI_CM, A.GORUNTU_NOKTALARI_PX


class Kusbakisi:
    def __init__(self):
        yer, px = _noktalar()
        self.gen = int((A.IPM_X_MAX - A.IPM_X_MIN) * A.IPM_PX_CM)
        self.yuk = int((A.IPM_Y_MAX - A.IPM_Y_MIN) * A.IPM_PX_CM)
        hedef = np.float32([self.cm_to_px(x, y) for x, y in yer])
        self.H = cv2.getPerspectiveTransform(np.float32(px), hedef)          # goruntu -> kusbakisi
        self.H_ters = np.linalg.inv(self.H)                                  # kusbakisi -> goruntu
        # Yer duzlemi (cm) -> goruntu pikseli: nesnenin yere degdigi noktadan mesafe bulmak icin
        self.H_goruntu_yer = cv2.getPerspectiveTransform(np.float32(px), np.float32(yer))

    def cm_to_px(self, x_cm, y_cm):
        """Yer koordinati (cm) -> kusbakisi goruntu pikseli. Arac ortasi goruntunun ortasi."""
        u = (x_cm - A.IPM_X_MIN) * A.IPM_PX_CM
        v = (A.IPM_Y_MAX - y_cm) * A.IPM_PX_CM
        return u, v

    def px_to_cm(self, u, v):
        return u / A.IPM_PX_CM + A.IPM_X_MIN, A.IPM_Y_MAX - v / A.IPM_PX_CM

    def donustur(self, goruntu):
        return cv2.warpPerspective(goruntu, self.H, (self.gen, self.yuk), flags=cv2.INTER_LINEAR)

    def goruntu_to_yer(self, u, v):
        """Kamera pikseli (yerde olmali) -> (x_cm, y_cm)."""
        p = self.H_goruntu_yer @ np.array([u, v, 1.0])
        return float(p[0] / p[2]), float(p[1] / p[2])
