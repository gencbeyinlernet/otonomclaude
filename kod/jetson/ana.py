"""Arabayi calistiran ana program.

Kullanim (Jetson'da):
  python3 ana.py                 # yarisma modu (ekran yok)
  python3 ana.py --goster        # ekranda kamerayi, kusbakisini ve kararlari goster
  python3 ana.py --video tur.mp4 --sahte-pico --goster   # kayitli videoyla bilgisayarda deneme
Ekran acikken: 'b' = buton yerine gecer, 'q' = cikis.
"""
import argparse
import json
import os
import time

import cv2

import ayarlar as A
import nesneler as N
from gorev import Gorev
from kusbakisi import Kusbakisi
from serit import Serit
from tabela import TabelaTanima


class Onaylayici:
    """Bir tabelayi art arda N karede gormeden kabul etme (tek karelik hatalari eler)."""

    def __init__(self, n):
        self.n, self.ad, self.sayac = n, None, 0

    def guncelle(self, ad):
        if ad is not None and ad == self.ad:
            self.sayac += 1
        else:
            self.ad, self.sayac = ad, (1 if ad else 0)
        if self.ad and self.sayac == self.n:
            return self.ad
        return None


def ciz(kare, ipm, algi, gorev, hiz, yon):
    ekran = kare.copy()
    s = algi.get("serit")
    ipm_g = ipm.copy()
    if s:
        ipm_g[s["maske"] > 0] = (255, 255, 255)
        if s["merkez_x"] is not None:
            u = int((s["merkez_x"] - A.IPM_X_MIN) * A.IPM_PX_CM)
            v = int((A.IPM_Y_MAX - s["hedef_y"]) * A.IPM_PX_CM)
            cv2.circle(ipm_g, (u, v), 8, (0, 0, 255), -1)
    satirlar = [
        "DURUM: %s %s" % (gorev.durum, gorev.alt),
        "hiz %d  direksiyon %d" % (hiz, yon),
        "isik: %s" % algi.get("isik"),
        "gecit: %s" % (algi.get("gecit"),),
        "tumsek: %s" % (algi.get("tumsek"),),
        "turuncu: %s" % (algi.get("turuncu"),),
        "park: %s" % ("var" if algi.get("park") else None),
        "tabela: %s" % algi.get("tabela_ham"),
    ]
    for i, m in enumerate(satirlar):
        cv2.putText(ekran, m, (8, 22 + 20 * i), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 3)
        cv2.putText(ekran, m, (8, 22 + 20 * i), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 1)
    cv2.imshow("kamera", ekran)
    cv2.imshow("kusbakisi", ipm_g)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--goster", action="store_true", help="pencereleri ac")
    ap.add_argument("--video", help="kamera yerine video dosyasi")
    ap.add_argument("--sahte-pico", action="store_true", help="Pico olmadan calis")
    ap.add_argument("--isik-bekleme", action="store_true", help="trafik isigini bekleme (deneme)")
    ap.add_argument("--kayit", action="store_true", help="kayit klasorune goruntu ve karar yaz")
    args = ap.parse_args()

    if args.video:
        kaynak = cv2.VideoCapture(args.video)
        oku = lambda: kaynak.read()[1]  # noqa: E731
        kapat = kaynak.release
    else:
        from kamera import Kamera
        kam = Kamera()
        oku, kapat = kam.oku, kam.kapat

    if args.sahte_pico:
        from pico_baglanti import SahtePico
        pico = SahtePico()
    else:
        from pico_baglanti import Pico
        pico = Pico()

    kb = Kusbakisi()
    serit = Serit(kb)
    tabela = TabelaTanima()
    onay = Onaylayici(A.TABELA_ONAY_KARE)
    gorev = Gorev()
    if args.video and args.sahte_pico:
        pico.basildi = True  # videoda buton yok: hemen basilmis say

    kayit = None
    if args.kayit:
        klasor = os.path.join(A.KAYIT_KLASORU, time.strftime("%Y%m%d-%H%M%S"))
        os.makedirs(klasor, exist_ok=True)
        kayit = open(os.path.join(klasor, "kararlar.jsonl"), "w")

    print("Hazir. Butona basin.")
    pico.led(True)
    n, olay_n, baslangic = 0, 0, None
    try:
        while True:
            kare = oku()
            if kare is None:
                break
            t = time.monotonic()
            n += 1
            hsv = cv2.cvtColor(kare, cv2.COLOR_BGR2HSV)
            ipm = kb.donustur(kare)
            ipm_hsv = cv2.cvtColor(ipm, cv2.COLOR_BGR2HSV)

            algi = {"buton": pico.buton_basildi()}
            if gorev.durum in ("BEKLE_BUTON", "BEKLE_ISIK"):
                algi["isik"] = N.trafik_isigi(hsv)
            if gorev.durum not in ("BEKLE_BUTON", "BITTI"):
                mod = "sag_cizgi" if gorev.kavsak_bekle or gorev.durum == "KAVSAK_SAG" else "normal"
                s = serit.bul(ipm, mod)
                algi["serit"] = s
                algi["gecit"] = N.gecit_bul(s["maske"])
                algi["tumsek"] = N.tumsek_bul(ipm_hsv)
                algi["turuncu"] = N.turuncu_arac(hsv, kb)
                algi["park"] = N.park_alani(ipm_hsv)
                algi["sag_bosluk"] = N.sag_bosluk(s["maske"]) if gorev.kavsak_bekle else False
                if n % 2 == 0:  # tabela aramasi daha agir: iki karede bir
                    bulunan = tabela.bul(kare, hsv)
                    algi["tabela_ham"] = bulunan[0] if bulunan else None
                    algi["tabela"] = onay.guncelle(algi["tabela_ham"])
                if args.isik_bekleme and gorev.durum == "BEKLE_ISIK":
                    algi["isik"] = "yesil"

            onceki = gorev.durum
            hiz, yon = gorev.adim(algi, t)
            pico.gonder(hiz, yon)

            if onceki == "BEKLE_ISIK" and gorev.durum == "SERIT":
                baslangic = t
            while olay_n < len(gorev.olaylar):
                zt, metin = gorev.olaylar[olay_n]
                gecen = (zt - baslangic) if baslangic else 0.0
                print("[%6.1f sn] %s" % (gecen, metin))
                olay_n += 1
            if gorev.durum == "BITTI":
                pico.dur()
                print("PARK TAMAM. Sure: %.1f sn" % (t - baslangic if baslangic else 0))
                for _ in range(6):
                    pico.led(False)
                    time.sleep(0.25)
                    pico.led(True)
                    time.sleep(0.25)
                break

            if kayit and n % A.KAYIT_HER_N_KARE == 0:
                cv2.imwrite(os.path.join(os.path.dirname(kayit.name), "%06d.jpg" % n), kare,
                            [cv2.IMWRITE_JPEG_QUALITY, 80])
                kayit.write(json.dumps({"n": n, "t": round(t, 3), "durum": gorev.durum, "hiz": hiz,
                                        "yon": round(yon, 1), "isik": algi.get("isik"),
                                        "gecit": algi.get("gecit"), "tumsek": algi.get("tumsek"),
                                        "turuncu": algi.get("turuncu"),
                                        "tabela": algi.get("tabela_ham")}) + "\n")

            if args.goster:
                ciz(kare, ipm, algi, gorev, hiz, yon)
                tus = cv2.waitKey(1) & 0xFF
                if tus == ord("q"):
                    break
                if tus == ord("b") and hasattr(pico, "basildi"):
                    pico.basildi = True
    except KeyboardInterrupt:
        pass
    finally:
        pico.kapat()
        kapat()
        if kayit:
            kayit.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
