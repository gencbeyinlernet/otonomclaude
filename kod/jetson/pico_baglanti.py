"""Jetson <-> Raspberry Pi Pico baglantisi (USB kablosu, seri port).

Gonderilen satirlar:  'S <hiz> <direksiyon>'  (ikisi de -100..100)
                      'L 1' / 'L 0'           (durum LED'i)
Gelen satirlar:       'BUTON'                 (baslat butonuna basildi)
Pico 200 ms komut alamazsa motorlari kendisi durdurur (kablo cikarsa araba kacmaz).
"""
import time

import serial

import ayarlar as A


class Pico:
    def __init__(self, port=A.PICO_PORT, baud=A.PICO_BAUD):
        self.port = serial.Serial(port, baud, timeout=0, write_timeout=0.05)
        time.sleep(0.3)
        self.port.reset_input_buffer()
        self._tampon = b""

    def gonder(self, hiz, direksiyon):
        hiz = int(max(-100, min(100, round(hiz))))
        direksiyon = int(max(-100, min(100, round(direksiyon))))
        self._yaz("S %d %d\n" % (hiz, direksiyon))

    def led(self, acik):
        self._yaz("L %d\n" % (1 if acik else 0))

    def dur(self):
        self._yaz("S 0 0\n")

    def _yaz(self, metin):
        try:
            self.port.write(metin.encode())
        except serial.SerialTimeoutException:
            pass

    def buton_basildi(self):
        """Son okumadan beri 'BUTON' satiri geldiyse True."""
        self._tampon += self.port.read(256)
        basildi = False
        while b"\n" in self._tampon:
            satir, self._tampon = self._tampon.split(b"\n", 1)
            if satir.strip() == b"BUTON":
                basildi = True
        return basildi

    def kapat(self):
        self.dur()
        time.sleep(0.05)
        self.port.close()


class SahtePico:
    """Pico takili degilken (bilgisayarda deneme) ayni arayuz. Buton: klavyede 'b'."""

    def __init__(self):
        self.son = (0, 0)
        self.basildi = False

    def gonder(self, hiz, direksiyon):
        self.son = (hiz, direksiyon)

    def led(self, acik):
        pass

    def dur(self):
        self.son = (0, 0)

    def buton_basildi(self):
        b, self.basildi = self.basildi, False
        return b

    def kapat(self):
        pass
