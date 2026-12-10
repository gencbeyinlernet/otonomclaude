"""Donanim testi: sirayla kamera, Pico baglantisi, buton, LED, direksiyon ve motorlar.

ONCE TEKERLERI HAVAYA KALDIRIN (arabayi bir kutunun ustune koyun)!
Kullanim: python3 test_donanim.py
"""
import time

import cv2

import ayarlar as A


def soru(m):
    return input(m + " [Enter = devam, h = hayir] ").strip().lower() != "h"


def main():
    print("1) KAMERA")
    from kamera import Kamera
    kam = Kamera()
    t0, n = time.time(), 0
    while time.time() - t0 < 3:
        if kam.oku() is not None:
            n += 1
    print("   %d kare / 3 sn  (~%.0f FPS)  %s" % (n, n / 3.0, "TAMAM" if n > 45 else "YAVAS!"))
    kare = kam.oku()
    cv2.imwrite("test_kare.jpg", kare)
    print("   test_kare.jpg kaydedildi (acip bakin).")
    kam.kapat()

    print("2) PICO")
    from pico_baglanti import Pico
    pico = Pico()
    print("   Baglandi:", A.PICO_PORT)

    print("3) LED yanip sonecek")
    for _ in range(3):
        pico.led(True); time.sleep(0.3); pico.led(False); time.sleep(0.3)
    pico.led(True)

    print("4) BUTON: 10 sn icinde butona basin")
    t0 = time.time()
    while time.time() - t0 < 10:
        pico.gonder(0, 0)
        if pico.buton_basildi():
            print("   BUTON TAMAM")
            break
        time.sleep(0.05)
    else:
        print("   Buton gelmedi! GP16 ve GND kablosunu kontrol edin.")

    print("5) DIREKSIYON: sola, ortaya, saga")
    for d, ad in ((-100, "SOL"), (0, "ORTA"), (100, "SAG"), (0, "ORTA")):
        print("   ", ad)
        t0 = time.time()
        while time.time() - t0 < 1.2:
            pico.gonder(0, d); time.sleep(0.05)
    if not soru("   Tekerler dogru yone dondu mu?"):
        print("   pico/main.py icinde SERVO_TERS = True yapin.")

    print("6) MOTORLAR: %30 ileri 2 sn, sonra %30 geri 2 sn")
    for h in (30, -30):
        t0 = time.time()
        while time.time() - t0 < 2:
            pico.gonder(h, 0); time.sleep(0.05)
        pico.dur(); time.sleep(0.5)
    if not soru("   Iki teker de once ileri, sonra geri dondu mu?"):
        print("   Ters donen teker icin pico/main.py: SOL_MOTOR_TERS / SAG_MOTOR_TERS = True")

    print("7) GUVENLIK: komut kesilince motor durmali")
    t0 = time.time()
    while time.time() - t0 < 1:
        pico.gonder(30, 0); time.sleep(0.05)
    print("   Komut kesildi, 0.2 sn icinde durmasi gerekir.")
    time.sleep(1)
    pico.kapat()
    print("TEST BITTI.")


if __name__ == "__main__":
    main()
