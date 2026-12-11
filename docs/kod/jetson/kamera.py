"""USB kamera (Arducam B0200, UVC). Pozlama kilitlenir ki salon isigi renkleri bozmasin."""
import subprocess
import time

import cv2

import ayarlar as A


def _v4l2(*ayar):
    """v4l2-ctl ile kamera ayari yapar; ayar adi surucuye gore farkli olabilir, hata olursa sessiz gecer."""
    try:
        subprocess.run(["v4l2-ctl", "-d", f"/dev/video{A.KAMERA_NO}", "-c", ",".join(ayar)],
                       check=False, capture_output=True, timeout=3)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass


class Kamera:
    def __init__(self):
        self.cap = cv2.VideoCapture(A.KAMERA_NO, cv2.CAP_V4L2)
        if not self.cap.isOpened():
            raise RuntimeError("Kamera acilamadi. USB kablosunu ve 'ls /dev/video*' ciktisini kontrol edin.")
        self.cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, A.GENISLIK)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, A.YUKSEKLIK)
        self.cap.set(cv2.CAP_PROP_FPS, A.FPS)
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)   # hep en yeni kareyi al (gecikme olmasin)
        if A.POZLAMA_KILIT:
            # Yeni surucu adlari ve eski adlar ikisi de denenir. Liste: v4l2-ctl -d /dev/video0 -l
            _v4l2("auto_exposure=1", f"exposure_time_absolute={A.POZLAMA_DEGERI}")
            _v4l2("exposure_auto=1", f"exposure_absolute={A.POZLAMA_DEGERI}")
            _v4l2("white_balance_automatic=0")
            _v4l2("white_balance_temperature_auto=0")
        time.sleep(0.3)

    def oku(self):
        ok, kare = self.cap.read()
        if not ok:
            return None
        if kare.shape[1] != A.GENISLIK:
            kare = cv2.resize(kare, (A.GENISLIK, A.YUKSEKLIK))
        return kare

    def kapat(self):
        self.cap.release()
