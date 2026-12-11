"""Pistteki nesneleri bulan fonksiyonlar: trafik isigi, gecitler, tumsek, turuncu arac, park alani.

Hepsi yalnizca kamera goruntusunu kullanir (kural: kamera disinda sensor yok).
- Yerdeki seyler (gecit, tumsek, park) kusbakisi goruntude aranir: mesafe dogrudan cm cikar.
- Dik duran seyler (trafik isigi, arac, tabela) normal kamera goruntusunde aranir.
"""
import cv2
import numpy as np

import ayarlar as A
from serit import renk_maske


def _kirmizi(hsv):
    return cv2.bitwise_or(renk_maske(hsv, A.KIRMIZI_1, True), renk_maske(hsv, A.KIRMIZI_2, True))


def _px_x(x_cm):
    return int((x_cm - A.IPM_X_MIN) * A.IPM_PX_CM)


def _satir_cm(v):
    """Kusbakisi satir numarasi -> tampondan ileri mesafe (cm)."""
    return A.IPM_Y_MAX - v / A.IPM_PX_CM - A.KAMERA_TAMPON_CM


# ---------------- Trafik isigi ----------------
def trafik_isigi(kare_hsv):
    """'kirmizi', 'sari', 'yesil' ya da None. Yanan lamba = cok parlak + doygun renkli yuvarlak leke."""
    h, w = kare_hsv.shape[:2]
    x1, y1, x2, y2 = A.ISIK_BOLGESI
    roi = kare_hsv[int(y1 * h):int(y2 * h), int(x1 * w):int(x2 * w)]
    parlak = cv2.inRange(roi, (0, 80, A.ISIK_LAMBA_V_MIN), (179, 255, 255))
    renkler = {
        "kirmizi": _kirmizi(roi),
        "sari": cv2.inRange(roi, (15, 80, 0), (35, 255, 255)),
        "yesil": renk_maske(roi, A.YESIL, True),
    }
    en_iyi, en_alan = None, 0
    for ad, m in renkler.items():
        m = cv2.bitwise_and(m, parlak)
        kont, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for c in kont:
            alan = cv2.contourArea(c)
            if alan < A.ISIK_MIN_ALAN:
                continue
            (_, _), r = cv2.minEnclosingCircle(c)
            yuvarlaklik = alan / (np.pi * r * r + 1e-6)
            if yuvarlaklik > 0.5 and alan > en_alan:
                en_iyi, en_alan = ad, alan
    return en_iyi


# ---------------- Yaya gecidi ve hemzemin gecit ----------------
def gecit_bul(beyaz_ipm):
    """Kendi seridimizi enine kesen beyaz desen. Donus: (tur, tampondan mesafe cm) ya da None.

    Yaya gecidi: yan yana cubuklar (satirda cok sayida beyaz-siyah gecis).
    Hemzemin: rayi gosteren boydan boya cizgiler + traversler.
    Tek bir enine cizgi (kavsak kenari) gecit sayilmaz: desen en az 12 cm derin olmali.
    """
    bolge = beyaz_ipm[:, _px_x(-18):_px_x(18)] > 0
    dolu = bolge.mean(axis=1)
    gecis = np.abs(np.diff(bolge.astype(np.int8), axis=1)).sum(axis=1) / 2
    satir = (dolu > 0.25) & ((gecis >= 2) | (dolu > 0.85))
    # alttan (yakindan) yukari dogru ara; aradaki 6 cm'ye kadar bosluklari birlestir
    v = len(satir) - 1
    while v >= 0:
        if satir[v]:
            alt = v
            bosluk = 0
            ust = v
            while v >= 0 and bosluk <= 6 * A.IPM_PX_CM:
                if satir[v]:
                    ust, bosluk = v, 0
                else:
                    bosluk += 1
                v -= 1
            derinlik_cm = (alt - ust) / A.IPM_PX_CM
            desenli = (gecis[ust:alt + 1] >= 2).mean() > 0.2
            if derinlik_cm >= 12 and desenli:
                tam = (dolu[ust:alt + 1] > 0.85).mean() > 0.15
                return ("hemzemin" if tam else "yaya"), _satir_cm(alt)
        v -= 1
    return None


# ---------------- Hiz tumsegi ----------------
def tumsek_bul(ipm_hsv):
    """Yerde sari-siyah serit. Donus: tampondan mesafe (cm) ya da None."""
    sari = renk_maske(ipm_hsv, A.SARI, True)[:, _px_x(-18):_px_x(18)] > 0
    dolu = sari.mean(axis=1)
    satirlar = np.nonzero(dolu > 0.25)[0]
    if len(satirlar) < 8 * A.IPM_PX_CM:  # en az 8 cm derinlik (tumsek 30 cm)
        return None
    return _satir_cm(satirlar.max())


# ---------------- Sollanacak turuncu arac ----------------
def turuncu_arac(kare_hsv, kusbakisi):
    """Turuncu blok (20 x 30 x 25 cm). Donus: (x_cm, tampondan mesafe cm) ya da None."""
    m = renk_maske(kare_hsv, A.TURUNCU, True)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    kont, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not kont:
        return None
    c = max(kont, key=cv2.contourArea)
    if cv2.contourArea(c) < 600:
        return None
    x, y, w, h = cv2.boundingRect(c)
    # aracin yere degdigi alt orta nokta -> yer koordinati
    xc, yc = kusbakisi.goruntu_to_yer(x + w / 2, y + h)
    return xc, yc - A.KAMERA_TAMPON_CM


# ---------------- Park alani (kirmizi) ----------------
def park_alani(ipm_hsv):
    """Yerdeki kirmizi dikdortgen. Donus: {'x': orta (cm), 'yakin': cm, 'uzak': cm} ya da None."""
    m = _kirmizi(ipm_hsv)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    kont, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not kont:
        return None
    c = max(kont, key=cv2.contourArea)
    if cv2.contourArea(c) < (15 * A.IPM_PX_CM) ** 2:
        return None
    x, y, w, h = cv2.boundingRect(c)
    return {"x": (x + w / 2) / A.IPM_PX_CM + A.IPM_X_MIN, "yakin": _satir_cm(y + h), "uzak": _satir_cm(y),
            "uzak_gorunur": y > 2}


# ---------------- Cikmaz yol kavsagi ----------------
def sag_bosluk(beyaz_ipm):
    """Sag kenar cizgisi yakinda kesiliyorsa True (sag tarafta yol acilmis: kavsak agzi)."""
    bolge = beyaz_ipm[:, _px_x(14):_px_x(40)]
    v1 = int((A.IPM_Y_MAX - 45) * A.IPM_PX_CM)
    v2 = int((A.IPM_Y_MAX - 15) * A.IPM_PX_CM)
    satir_var = (bolge[v1:v2] > 0).any(axis=1)
    return satir_var.mean() < 0.2
