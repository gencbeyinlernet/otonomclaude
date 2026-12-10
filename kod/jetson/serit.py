"""Serit algilama ve direksiyon hesabi (Pure Pursuit).

Kusbakisi goruntude beyaz cizgiler dikey seritler gibi gorunur:
  - aracin solunda (~ -25 cm) orta kesik cizgi
  - aracin saginda (~ +25 cm) sag kenar cizgisi
Kayan pencere yontemiyle iki cizgi bulunur, aradaki orta nokta hedeflenir.
"""
import math

import cv2
import numpy as np

import ayarlar as A


def beyaz_maske(bgr):
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (0, 0, A.BEYAZ_V_MIN), (179, A.BEYAZ_S_MAX, 255))
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))


def renk_maske(bgr_veya_hsv, aralik, hsv_hazir=False):
    hsv = bgr_veya_hsv if hsv_hazir else cv2.cvtColor(bgr_veya_hsv, cv2.COLOR_BGR2HSV)
    return cv2.inRange(hsv, aralik[0], aralik[1])


class Serit:
    def __init__(self, kb):
        self.kb = kb                       # Kusbakisi nesnesi (cm <-> piksel)
        self.onceki_sol = -A.SERIT_GENISLIGI_CM / 2
        self.onceki_sag = A.SERIT_GENISLIGI_CM / 2

    # ---- yardimcilar ----
    def _cm_x(self, u):
        return u / A.IPM_PX_CM + A.IPM_X_MIN

    def _px_x(self, x_cm):
        return int((x_cm - A.IPM_X_MIN) * A.IPM_PX_CM)

    def _capraz_satirlar(self, maske):
        """Gecit gibi yolu enine kesen beyaz satirlari bulur (bunlar serit sanilmasin)."""
        orta = maske[:, self._px_x(-18):self._px_x(18)]
        dolu = orta.mean(axis=1) / 255.0
        return dolu > 0.25

    def _cizgi_takip(self, maske, x0_cm, capraz):
        """x0_cm'den baslayip yukari dogru kayan pencerelerle bir cizgiyi izler."""
        yuk = maske.shape[0]
        n_pencere = 10
        p_yuk = yuk // n_pencere
        yari = int(7 * A.IPM_PX_CM)
        u = self._px_x(x0_cm)
        xs, ys, dolu_pencere = [], [], 0
        for i in range(n_pencere):
            v2 = yuk - i * p_yuk
            v1 = v2 - p_yuk
            u1, u2 = max(0, u - yari), min(maske.shape[1], u + yari)
            pencere = maske[v1:v2, u1:u2].copy()
            pencere[capraz[v1:v2]] = 0
            vv, uu = np.nonzero(pencere)
            if len(uu) > 25:
                xs.append(uu + u1)
                ys.append(vv + v1)
                u = int(np.mean(uu)) + u1
                dolu_pencere += 1
        if dolu_pencere < 3:
            return None
        x = np.concatenate(xs) / A.IPM_PX_CM + A.IPM_X_MIN
        y = A.IPM_Y_MAX - np.concatenate(ys) / A.IPM_PX_CM
        derece = 2 if dolu_pencere >= 5 else 1
        return np.polyfit(y, x, derece), dolu_pencere

    def bul(self, ipm_bgr, mod="normal"):
        """mod: 'normal' iki cizgi; 'sag_cizgi' sadece sag kenar (cikmaz yol kavsagi icin)."""
        maske = beyaz_maske(ipm_bgr)
        capraz = self._capraz_satirlar(maske)
        alt = maske[int(maske.shape[0] * 0.45):].copy()
        alt[capraz[int(maske.shape[0] * 0.45):]] = 0
        hist = np.convolve(alt.sum(axis=0) / 255.0, np.ones(9) / 9, mode="same")

        def tepe(x_min, x_max, tahmin):
            u1, u2 = self._px_x(x_min), self._px_x(x_max)
            parca = hist[u1:u2]
            if parca.size == 0 or parca.max() < 12:
                return None
            # tahmine yakin ve guclu tepeyi sec
            adaylar = np.arange(u1, u2)
            puan = parca - 0.15 * np.abs(adaylar - self._px_x(tahmin))
            return self._cm_x(adaylar[int(np.argmax(puan))])

        sol0 = tepe(-48, -3, self.onceki_sol)
        sag0 = tepe(3, 48, self.onceki_sag)
        sol = self._cizgi_takip(maske, sol0, capraz) if sol0 is not None else None
        sag = self._cizgi_takip(maske, sag0, capraz) if sag0 is not None else None

        Y = A.ILERI_BAKIS_CM
        yarim = A.SERIT_GENISLIGI_CM / 2
        xl = float(np.polyval(sol[0], Y)) if sol else None
        xr = float(np.polyval(sag[0], Y)) if sag else None
        # Cizgiler birbirine cok yakinsa (ayni cizgi iki kez) birini at
        if xl is not None and xr is not None and xr - xl < yarim:
            if abs(xl - self.onceki_sol) > abs(xr - self.onceki_sag):
                xl, sol = None, None
            else:
                xr, sag = None, None

        if mod == "sag_cizgi":
            merkez = xr - yarim if xr is not None else None
        elif xl is not None and xr is not None:
            merkez = (xl + xr) / 2
        elif xr is not None:
            merkez = xr - yarim
        elif xl is not None:
            merkez = xl + yarim
        else:
            merkez = None

        if sol:
            self.onceki_sol = float(np.polyval(sol[0], A.IPM_Y_MIN + 20))
        if sag:
            self.onceki_sag = float(np.polyval(sag[0], A.IPM_Y_MIN + 20))
        return {"merkez_x": merkez, "sol_x": xl, "sag_x": xr, "hedef_y": Y,
                "sol_fit": sol[0] if sol else None, "sag_fit": sag[0] if sag else None,
                "maske": maske}


def pure_pursuit(x_cm, y_cm):
    """Hedef noktaya (aracin onunde x,y cm) gitmek icin direksiyon yuzdesi (-100 sol, +100 sag)."""
    yr = y_cm + A.KAMERA_ARKA_AKS_CM
    ld2 = x_cm * x_cm + yr * yr
    egrilik = 2.0 * x_cm / ld2
    aci = math.degrees(math.atan(A.AKS_MESAFESI_CM * egrilik))
    return max(-100.0, min(100.0, aci / A.MAKS_DIREKSIYON_DERECE * 100.0))


def viraj_hizi(direksiyon):
    """Direksiyon ne kadar kirliysa o kadar yavas git."""
    k = min(1.0, abs(direksiyon) / 70.0)
    return A.HIZ_DUZ - (A.HIZ_DUZ - A.HIZ_VIRAJ) * k
