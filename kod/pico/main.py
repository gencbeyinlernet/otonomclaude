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
# Pin plani (sitedeki pin tablosuyla ayni):
#   GP2, GP3 -> VNH5019 M1INA, M1INB (sol motor yonu)   GP4 -> M1PWM (sol motor hizi)
#   GP6, GP7 -> VNH5019 M2INA, M2INB (sag motor yonu)   GP8 -> M2PWM (sag motor hizi)
#   GP15 -> servo sinyal   GP16 -> baslat butonu (diger ucu GND)   GP17 -> 330 ohm -> LED -> GND

import sys
import time
import select
from machine import Pin, PWM

# ---- Ayarlar (ilk testte kalibre edin) ----
SERVO_ORTA_US = 1500      # tekerler duz iken servo darbesi (P komutuyla bulun)
SERVO_ARALIK_US = 350     # orta noktadan saga/sola en fazla sapma (mekanik siniri asmayin)
SERVO_TERS = False        # direksiyon ters calisiyorsa True yapin
SOL_MOTOR_TERS = False    # sol teker geri donuyorsa True yapin
SAG_MOTOR_TERS = False    # sag teker geri donuyorsa True yapin
DIFERANSIYEL = 0.25       # viraj icindeki tekeri yavaslatma orani (0 = kapali)
ZAMAN_ASIMI_MS = 200      # bu kadar sure komut gelmezse motorlar durur
PWM_FREKANS = 20000       # VNH5019 icin 20 kHz (motordan ses gelmez)

# ---- Pinler ----
m1a, m1b = Pin(2, Pin.OUT), Pin(3, Pin.OUT)
m2a, m2b = Pin(6, Pin.OUT), Pin(7, Pin.OUT)
m1pwm, m2pwm = PWM(Pin(4)), PWM(Pin(8))
m1pwm.freq(PWM_FREKANS)
m2pwm.freq(PWM_FREKANS)
servo = PWM(Pin(15))
servo.freq(50)
buton = Pin(16, Pin.IN, Pin.PULL_UP)
led = Pin(17, Pin.OUT)
dahili_led = Pin(25, Pin.OUT)  # Pico uzerindeki LED: komut geldikce yanip soner


def servo_us(us):
    """Servoya mikrosaniye cinsinden darbe gonder (50 Hz, periyot 20000 us)."""
    us = max(500, min(2500, int(us)))
    servo.duty_u16(int(us * 65535 / 20000))


def motor(a, b, pwm, deger, ters):
    """deger: -100..100. VNH5019: INA=1, INB=0 ileri; INA=0, INB=1 geri; ikisi 0 = fren."""
    if ters:
        deger = -deger
    deger = max(-100, min(100, deger))
    if deger > 0:
        a.value(1); b.value(0)
    elif deger < 0:
        a.value(0); b.value(1)
    else:
        a.value(0); b.value(0)  # fren (motor uclari GND'ye kisa devre)
    if deger == 0:
        pwm.duty_u16(65535)     # tam fren
    else:
        pwm.duty_u16(int(abs(deger) * 65535 / 100))


def dur():
    motor(m1a, m1b, m1pwm, 0, SOL_MOTOR_TERS)
    motor(m2a, m2b, m2pwm, 0, SAG_MOTOR_TERS)


def sur(hiz, direksiyon):
    """hiz ve direksiyon -100..100. Virajda ic tekeri biraz yavaslatir."""
    hiz = max(-100, min(100, hiz))
    direksiyon = max(-100, min(100, direksiyon))
    d = direksiyon / 100
    sol = hiz * (1 + DIFERANSIYEL * d)   # saga donuste sol (dis) teker hizlanir
    sag = hiz * (1 - DIFERANSIYEL * d)   # saga donuste sag (ic) teker yavaslar
    motor(m1a, m1b, m1pwm, sol, SOL_MOTOR_TERS)
    motor(m2a, m2b, m2pwm, sag, SAG_MOTOR_TERS)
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
                    print("DURUM hiz=%d dir=%d buton=%d" % (son_hiz, son_dir, 1 - buton.value()))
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
