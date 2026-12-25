# Raspberry Pi Pico (MicroPython) - motor, direksiyon, buton ve LED kontrolu
# Bu dosya Pico'ya "main.py" adiyla kopyalanir; Pico her acilista bunu calistirir.
#
# Jetson'dan USB ile satir satir komut gelir:
#   S <hiz> <direksiyon>   hiz: -100..100 (%), direksiyon: -100 (tam sol) .. 100 (tam sag)
#   L 1 / L 0              hazir LED'ini yak / sondur
#   P <mikrosaniye>        servoya ham darbe gonder (kalibrasyon icin, ornek: P 1500)
#   ?                      durum yaz
# Pico, butona basilinca Jetson'a "BUTON" satiri yollar.
# Guvenlik: 200 ms boyunca S komutu gelmezse motorlar durur.
#
# Motor surucu secimi: asagidaki SURUCU ayari.
#   "VNH5019" -> Pololu Dual VNH5019 (tek kart, iki motor)
#   "BTS7960" -> iki adet BTS7960B / IBT-2 karti (her motora bir kart)
#
# Pin plani - VNH5019 (sitedeki pin tablosuyla ayni):
#   GP2, GP3 -> M1INA, M1INB (sol motor yonu)   GP4 -> M1PWM (sol motor hizi)
#   GP6, GP7 -> M2INA, M2INB (sag motor yonu)   GP8 -> M2PWM (sag motor hizi)
# Pin plani - BTS7960 (ayni pinler; sinyaller seviye donusturucuden 5 V'a cikar):
#   GP2 -> sol kart RPWM   GP3 -> sol kart LPWM   GP4 -> sol kart R_EN + L_EN (ikisi birlestirilir)
#   GP6 -> sag kart RPWM   GP7 -> sag kart LPWM   GP8 -> sag kart R_EN + L_EN
#   Kartlarin VCC'si 5 V (Pico VBUS, pin 40), GND'si Pico GND. R_IS / L_IS bos kalir.
# Ortak:
#   GP15 -> servo sinyal   GP16 -> baslat butonu (diger ucu GND)   GP17 -> 330 ohm -> LED -> GND

import sys
import time
import select
from machine import Pin, PWM

# ---- Ayarlar (ilk testte kalibre edin) ----
SURUCU = "VNH5019"        # bu aracta hangi kart var: "VNH5019" veya "BTS7960"
SERVO_ORTA_US = 1500      # tekerler duz iken servo darbesi (P komutuyla bulun)
SERVO_ARALIK_US = 350     # orta noktadan saga/sola en fazla sapma (mekanik siniri asmayin)
SERVO_TERS = False        # direksiyon ters calisiyorsa True yapin
SOL_MOTOR_TERS = False    # sol teker geri donuyorsa True yapin
SAG_MOTOR_TERS = False    # sag teker geri donuyorsa True yapin
DIFERANSIYEL = 0.25       # viraj icindeki tekeri yavaslatma orani (0 = kapali)
ZAMAN_ASIMI_MS = 200      # bu kadar sure komut gelmezse motorlar durur
PWM_FREKANS = 20000       # 20 kHz: iki kart da destekler, motordan ses gelmez

TAM = 65535


class VNH5019Kanal:
    """Bir motor: INA, INB yon pinleri + PWM hiz pini."""

    def __init__(self, pin_a, pin_b, pin_pwm):
        self.a, self.b = Pin(pin_a, Pin.OUT), Pin(pin_b, Pin.OUT)
        self.pwm = PWM(Pin(pin_pwm))
        self.pwm.freq(PWM_FREKANS)

    def ayarla(self, deger):
        """deger -100..100. INA=1,INB=0 ileri; INA=0,INB=1 geri; ikisi 0 + PWM tam = fren."""
        if deger > 0:
            self.a.value(1); self.b.value(0)
        elif deger < 0:
            self.a.value(0); self.b.value(1)
        else:
            self.a.value(0); self.b.value(0)
        self.pwm.duty_u16(TAM if deger == 0 else int(abs(deger) * TAM / 100))


class BTS7960Kanal:
    """Bir motor = bir BTS7960 karti: RPWM, LPWM ve birlestirilmis R_EN/L_EN."""

    def __init__(self, pin_r, pin_l, pin_en):
        self.r, self.l = PWM(Pin(pin_r)), PWM(Pin(pin_l))
        self.r.freq(PWM_FREKANS)
        self.l.freq(PWM_FREKANS)
        self.en = Pin(pin_en, Pin.OUT)
        self.en.value(1)

    def ayarla(self, deger):
        """deger -100..100. RPWM ileri, LPWM geri; ikisi 0 = fren (iki uc da GND'de)."""
        duty = int(abs(deger) * TAM / 100)
        if deger > 0:
            self.l.duty_u16(0); self.r.duty_u16(duty)
        elif deger < 0:
            self.r.duty_u16(0); self.l.duty_u16(duty)
        else:
            self.r.duty_u16(0); self.l.duty_u16(0)


# ---- Pinler ----
if SURUCU == "BTS7960":
    sol_motor, sag_motor = BTS7960Kanal(2, 3, 4), BTS7960Kanal(6, 7, 8)
else:
    sol_motor, sag_motor = VNH5019Kanal(2, 3, 4), VNH5019Kanal(6, 7, 8)
servo = PWM(Pin(15))
servo.freq(50)
buton = Pin(16, Pin.IN, Pin.PULL_UP)
led = Pin(17, Pin.OUT)
dahili_led = Pin(25, Pin.OUT)  # Pico uzerindeki LED: komut geldikce yanip soner


def servo_us(us):
    """Servoya mikrosaniye cinsinden darbe gonder (50 Hz, periyot 20000 us)."""
    us = max(500, min(2500, int(us)))
    servo.duty_u16(int(us * 65535 / 20000))


def motor(kanal, deger, ters):
    """deger: -100..100 (0 = fren). Secilen surucu karti icin dogru sinyali uretir."""
    if ters:
        deger = -deger
    kanal.ayarla(max(-100, min(100, deger)))


def dur():
    motor(sol_motor, 0, SOL_MOTOR_TERS)
    motor(sag_motor, 0, SAG_MOTOR_TERS)


def sur(hiz, direksiyon):
    """hiz ve direksiyon -100..100. Virajda ic tekeri biraz yavaslatir."""
    hiz = max(-100, min(100, hiz))
    direksiyon = max(-100, min(100, direksiyon))
    d = direksiyon / 100
    sol = hiz * (1 + DIFERANSIYEL * d)   # saga donuste sol (dis) teker hizlanir
    sag = hiz * (1 - DIFERANSIYEL * d)   # saga donuste sag (ic) teker yavaslar
    motor(sol_motor, sol, SOL_MOTOR_TERS)
    motor(sag_motor, sag, SAG_MOTOR_TERS)
    if SERVO_TERS:
        d = -d
    servo_us(SERVO_ORTA_US + d * SERVO_ARALIK_US)


# ---- Baslangic: her sey guvenli konumda ----
dur()
servo_us(SERVO_ORTA_US)
led.value(0)

poll = select.poll()
poll.register(sys.stdin, select.POLLIN)
satir = ""
son_komut = time.ticks_ms()
buton_onceki = 1
buton_zaman = 0
son_hiz, son_dir = 0, 0

while True:
    # 1) Gelen karakterleri oku (beklemeden)
    while poll.poll(0):
        c = sys.stdin.read(1)
        if c in "\r\n":
            parca = satir.strip().split()
            satir = ""
            if not parca:
                continue
            try:
                if parca[0] == "S" and len(parca) == 3:
                    son_hiz, son_dir = int(float(parca[1])), int(float(parca[2]))
                    sur(son_hiz, son_dir)
                    son_komut = time.ticks_ms()
                    dahili_led.toggle()
                elif parca[0] == "L" and len(parca) == 2:
                    led.value(1 if parca[1] == "1" else 0)
                elif parca[0] == "P" and len(parca) == 2:
                    servo_us(int(parca[1]))
                    print("SERVO", parca[1])
                elif parca[0] == "?":
                    print("DURUM surucu=%s hiz=%d dir=%d buton=%d" % (SURUCU, son_hiz, son_dir, 1 - buton.value()))
            except ValueError:
                print("HATA", parca)
        else:
            satir += c
            if len(satir) > 40:  # bozuk veri: satiri at
                satir = ""

    # 2) Zaman asimi: Jetson susarsa dur
    if time.ticks_diff(time.ticks_ms(), son_komut) > ZAMAN_ASIMI_MS:
        if son_hiz != 0:
            son_hiz = 0
            dur()

    # 3) Buton (basinca 0 olur; 50 ms titresim filtresi)
    b = buton.value()
    if b == 0 and buton_onceki == 1 and time.ticks_diff(time.ticks_ms(), buton_zaman) > 50:
        print("BUTON")
        buton_zaman = time.ticks_ms()
    buton_onceki = b

    time.sleep_ms(2)
