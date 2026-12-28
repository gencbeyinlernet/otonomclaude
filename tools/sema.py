"""Hareketli baglanti semalari (SVG). Kablolar sirayla cizilir; numaralar kilavuzdaki adimlarla aynidir.

Semalar olcekli degildir: kartlarin uzerindeki etiketlere (yazilara) gore baglanir.
"""
import html

e = html.escape
RENK = {"kir": "#dc2626", "sya": "#1f2937", "tur": "#f97316", "sar": "#ca8a04", "mav": "#2563eb", "yes": "#16a34a",
        "mor": "#9333ea", "v33": "#0891b2", "v5": "#db2777", "gri": "#64748b"}


class Sema:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.kutular, self.kablolar, self.notlar = [], [], []
        self.pin = {}

    def kutu(self, ad, x, y, w, h, baslik, alt="", renk="#0c1a33", pinler=()):
        """pinler: (anahtar, etiket, taraf) taraf: l / r / t / b. Ayni taraftakiler esit aralikla dizilir."""
        self.kutular.append((x, y, w, h, baslik, alt, renk, pinler))
        for t in "lrtb":
            ps = [p for p in pinler if p[2] == t]
            for i, (k, et, _) in enumerate(ps):
                f = (i + 1) / (len(ps) + 1)
                if t == "l":
                    xy = (x, y + h * f)
                elif t == "r":
                    xy = (x + w, y + h * f)
                elif t == "t":
                    xy = (x + w * f, y)
                else:
                    xy = (x + w * f, y + h)
                self.pin[ad + "." + k] = (xy[0], xy[1], t, et)

    def kablo(self, a, b, renk, no=None, orta=None, yol=None):
        x1, y1, t1, _ = self.pin[a]
        x2, y2, t2, _ = self.pin[b]
        if yol is None:
            if t1 in "lr" and t2 in "lr":
                mx = orta if orta is not None else (x1 + x2) / 2
                yol = [(x1, y1), (mx, y1), (mx, y2), (x2, y2)]
            elif t1 in "tb" and t2 in "tb":
                my = orta if orta is not None else (y1 + y2) / 2
                yol = [(x1, y1), (x1, my), (x2, my), (x2, y2)]
            elif t1 in "lr":
                yol = [(x1, y1), (x2, y1), (x2, y2)]
            else:
                yol = [(x1, y1), (x1, y2), (x2, y2)]
        else:
            yol = [(x1, y1)] + list(yol) + [(x2, y2)]
        self.kablolar.append((yol, RENK.get(renk, renk), no))

    def notu(self, x, y, metin, renk="#475569", boy=13, kalin=False, orta=False):
        self.notlar.append((x, y, metin, renk, boy, kalin, orta))

    def svg(self, baslik):
        o = ['<svg class="sema" viewBox="0 0 %d %d" role="img" aria-label="%s" xmlns="http://www.w3.org/2000/svg">' % (self.w, self.h, e(baslik)),
             '<rect width="100%" height="100%" rx="16" fill="#f8fafc"/>']
        for i, (yol, renk, no) in enumerate(self.kablolar):
            d = "M" + " L".join("%.1f %.1f" % p for p in yol)
            o.append('<path d="%s" stroke="%s" class="iz"/>' % (d, renk))
            o.append('<path d="%s" stroke="%s" class="k" pathLength="1" style="animation-delay:%.2fs"/>' % (d, renk, 0.3 + i * 0.45))
        for (x, y, w, h, bas, alt, renk, pinler) in self.kutular:
            o.append('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="#fff" stroke="%s" stroke-width="2.5"/>' % (x, y, w, h, renk))
            o.append('<rect x="%d" y="%d" width="%d" height="26" rx="10" fill="%s"/><rect x="%d" y="%d" width="%d" height="12" fill="%s"/>'
                     % (x, y, w, renk, x, y + 14, w, renk))
            o.append('<text x="%.1f" y="%d" class="kb">%s</text>' % (x + w / 2, y + 18, e(bas)))
            if alt:
                o.append('<text x="%.1f" y="%d" class="ka">%s</text>' % (x + w / 2, y + h - 8, e(alt)))
        for k, (x, y, t, et) in self.pin.items():
            o.append('<circle cx="%.1f" cy="%.1f" r="4.5" fill="#fff" stroke="#0c1a33" stroke-width="2"/>' % (x, y))
            if t == "l":
                o.append('<text x="%.1f" y="%.1f" class="pe" text-anchor="start">%s</text>' % (x + 9, y + 4, e(et)))
            elif t == "r":
                o.append('<text x="%.1f" y="%.1f" class="pe" text-anchor="end">%s</text>' % (x - 9, y + 4, e(et)))
            elif t == "t":
                o.append('<text x="%.1f" y="%.1f" class="pe" text-anchor="middle">%s</text>' % (x, y + 18, e(et)))
            else:
                o.append('<text x="%.1f" y="%.1f" class="pe" text-anchor="middle">%s</text>' % (x, y - 9, e(et)))
        for i, (yol, renk, no) in enumerate(self.kablolar):
            if no is None:
                continue
            (ax, ay), (bx, by) = max(zip(yol, yol[1:]), key=lambda s: abs(s[0][0] - s[1][0]) + abs(s[0][1] - s[1][1]))
            o.append('<g class="no" style="animation-delay:%.2fs"><circle cx="%.1f" cy="%.1f" r="11" fill="%s"/><text x="%.1f" y="%.1f">%s</text></g>'
                     % (0.3 + i * 0.45, (ax + bx) / 2, (ay + by) / 2, renk, (ax + bx) / 2, (ay + by) / 2 + 4.5, no))
        for (x, y, m, renk, boy, kalin, orta) in self.notlar:
            o.append('<text x="%d" y="%d" fill="%s" font-size="%d" font-family="Inter,sans-serif"%s%s>%s</text>' % (
                x, y, renk, boy, ' font-weight="700"' if kalin else "", ' text-anchor="middle"' if orta else "", e(m)))
        o.append("</svg>")
        return "\n".join(o)


def pico_pinleri(kullanilan):
    """Raspberry Pi Pico'nun 40 pini (ustten bakis, USB yukarida). kullanilan: {pin_no: (renk, aciklama)}"""
    sol = ["GP0", "GP1", "GND", "GP2", "GP3", "GP4", "GP5", "GND", "GP6", "GP7", "GP8", "GP9", "GND", "GP10", "GP11",
           "GP12", "GP13", "GND", "GP14", "GP15"]
    sag = ["VBUS", "VSYS", "GND", "3V3_EN", "3V3(OUT)", "ADC_VREF", "GP28", "AGND", "GP27", "GP26", "RUN", "GP22", "GND",
           "GP21", "GP20", "GP19", "GP18", "GND", "GP17", "GP16"]  # 40'tan 21'e
    W, H = 760, 640
    o = ['<svg class="sema" viewBox="0 0 %d %d" role="img" aria-label="Pico pin plani" xmlns="http://www.w3.org/2000/svg">' % (W, H),
         '<rect width="100%" height="100%" rx="16" fill="#f8fafc"/>',
         '<rect x="290" y="40" width="180" height="580" rx="14" fill="#15803d"/>',
         '<rect x="350" y="22" width="60" height="34" rx="6" fill="#cbd5e1" stroke="#64748b"/><text x="380" y="44" class="pe" text-anchor="middle">USB</text>',
         '<rect x="398" y="92" width="34" height="24" rx="4" fill="#f1f5f9"/><text x="380" y="134" font-size="11" fill="#fff" text-anchor="middle" font-family="Inter,sans-serif">BOOTSEL</text>',
         '<rect x="345" y="280" width="70" height="70" rx="6" fill="#111827"/><text x="380" y="320" font-size="12" fill="#fff" text-anchor="middle">RP2040</text>']
    for i in range(20):
        y = 72 + i * 27.5
        for taraf, liste, no in (("l", sol, i + 1), ("r", sag, 40 - i)):
            ad = liste[i]
            x = 300 if taraf == "l" else 460
            renk, acik = kullanilan.get(no, (None, ""))
            gnd = ad == "GND"
            o.append('<circle cx="%d" cy="%.1f" r="7" fill="%s" stroke="#fde68a" stroke-width="2"/>' % (x, y, renk or ("#111827" if gnd else "#a16207")))
            if taraf == "l":
                o.append('<text x="%d" y="%.1f" font-size="11" fill="#fff" text-anchor="start">%d</text>' % (x + 12, y + 4, no))
                o.append('<text x="%d" y="%.1f" class="pe" text-anchor="end"%s>%s</text>' % (x - 14, y + 4, ' font-weight="800"' if renk else "", ad))
                if acik:
                    o.append('<text x="%d" y="%.1f" font-size="12.5" fill="%s" text-anchor="end" font-weight="700">%s</text>' % (x - 74, y + 4, renk, e(acik)))
            else:
                o.append('<text x="%d" y="%.1f" font-size="11" fill="#fff" text-anchor="end">%d</text>' % (x - 12, y + 4, no))
                o.append('<text x="%d" y="%.1f" class="pe" text-anchor="start"%s>%s</text>' % (x + 14, y + 4, ' font-weight="800"' if renk else "", ad))
                if acik:
                    o.append('<text x="%d" y="%.1f" font-size="12.5" fill="%s" text-anchor="start" font-weight="700">%s</text>' % (x + 88, y + 4, renk, e(acik)))
    o.append('<text x="380" y="636" class="ka">Üstten bakış · USB yukarıda · 1. pin sol üst köşede (kartın altında kare lehim noktası)</text>')
    o.append("</svg>")
    return "\n".join(o)


# ---------------------------------------------------------------------
def guc():
    s = Sema(980, 560)
    s.kutu("bat", 20, 200, 130, 110, "Li-Po 3S", "11,1–12,6 V", "#334155", [("p", "+ kırmızı", "r"), ("n", "− siyah", "r")])
    s.kutu("sig", 210, 90, 120, 70, "15 A sigorta", "yuvalı", RENK["kir"], [("a", "", "l"), ("b", "", "r")])
    s.kutu("sal", 380, 90, 120, 70, "Ana şalter", "KCD1", RENK["kir"], [("a", "", "l"), ("b", "", "r")])
    s.kutu("y1", 560, 190, 120, 140, "XT60 Y", "", "#475569", [("pi", "+", "l"), ("ni", "−", "l"), ("p1", "+1", "r"), ("p2", "+2", "r"), ("p3", "+3", "r"), ("n", "−", "b")])
    s.kutu("mot", 790, 40, 170, 90, "Motor kesme", "KCD1 → motor sürücü", RENK["tur"], [("a", "+", "l"), ("n", "−", "b")])
    s.kutu("jet", 790, 200, 170, 90, "4 A sigorta", "→ DC fiş → Jetson", RENK["mav"], [("a", "+", "l"), ("n", "−", "b")])
    s.kutu("ube", 790, 360, 170, 90, "UBEC 6,0 V", "→ servo", RENK["mor"], [("a", "+", "l"), ("n", "−", "b")])
    s.kablo("bat.p", "sig.a", "kir", 1, orta=180)
    s.kablo("sig.b", "sal.a", "kir", 2)
    s.kablo("sal.b", "y1.pi", "kir", 3, orta=530)
    s.kablo("bat.n", "y1.ni", "sya", 4, orta=200)
    s.kablo("y1.p1", "mot.a", "kir", 5, orta=730)
    s.kablo("y1.p2", "jet.a", "kir", 6, orta=730)
    s.kablo("y1.p3", "ube.a", "kir", 7, orta=730)
    s.kablo("y1.n", "ube.n", "sya", 8, yol=[(620, 520), (875, 520)])
    s.notu(20, 470, "8: siyah (−) hat bütün kollarda ortak.", RENK["sya"], 13, True)
    s.notu(20, 490, "Motor ve Jetson kollarının − ucu da XT60 Y'den gelir.", RENK["sya"], 13)
    s.notu(20, 30, "Güç hattı · kırmızı = +, siyah = −", "#0c1a33", 17, True)
    s.notu(20, 52, "XT60 Y kabloları ile 3 kola ayrılır (iki Y kablo arka arkaya).", "#475569", 13)
    return s.svg("Güç hattı şeması")


def pololu():
    s = Sema(980, 520)
    s.kutu("pico", 20, 60, 220, 400, "Raspberry Pi Pico", "pin numarası parantezde", "#15803d",
           [("gp2", "GP2 (4)", "r"), ("gp3", "GP3 (5)", "r"), ("gp4", "GP4 (6)", "r"), ("gp6", "GP6 (9)", "r"), ("gp7", "GP7 (10)", "r"),
            ("gp8", "GP8 (11)", "r"), ("v33", "3V3(OUT) (36)", "r"), ("gnd", "GND (38)", "r")])
    s.kutu("pol", 560, 60, 230, 400, "Pololu Dual VNH5019", "kart üzerindeki yazıya bak", "#1d4ed8",
           [("ina1", "M1INA", "l"), ("inb1", "M1INB", "l"), ("pwm1", "M1PWM", "l"), ("ina2", "M2INA", "l"), ("inb2", "M2INB", "l"),
            ("pwm2", "M2PWM", "l"), ("vdd", "VDD", "l"), ("gnd", "GND", "l"), ("m1a", "M1A", "r"), ("m1b", "M1B", "r"), ("m2a", "M2A", "r"),
            ("m2b", "M2B", "r"), ("vin", "VIN +", "r"), ("vg", "GND −", "r")])
    for i, (a, b, r) in enumerate([("gp2", "ina1", "tur"), ("gp3", "inb1", "sar"), ("gp4", "pwm1", "yes"), ("gp6", "ina2", "tur"),
                                   ("gp7", "inb2", "sar"), ("gp8", "pwm2", "yes"), ("v33", "vdd", "v33"), ("gnd", "gnd", "sya")]):
        s.kablo("pico." + a, "pol." + b, r, i + 1, orta=330 + i * 22)
    s.notu(830, 150, "← sol motor", RENK["gri"], 13)
    s.notu(830, 255, "← sağ motor", RENK["gri"], 13)
    s.notu(830, 395, "← motor kesme", RENK["kir"], 13)
    s.notu(830, 413, "   şalterinden", RENK["kir"], 13)
    s.notu(20, 32, "1. araç: Pico → Pololu (seviye dönüştürücü yok)", "#0c1a33", 17, True)
    s.notu(560, 500, "EN/DIAG ve CS pinleri boş kalır.", RENK["gri"], 13)
    return s.svg("Pico ile Pololu VNH5019 bağlantısı")


def bts():
    s = Sema(1000, 600)
    s.kutu("pico", 20, 70, 190, 440, "Pico", "", "#15803d",
           [("gp2", "GP2 (4)", "r"), ("gp3", "GP3 (5)", "r"), ("gp4", "GP4 (6)", "r"), ("gp6", "GP6 (9)", "r"), ("gp7", "GP7 (10)", "r"),
            ("gp8", "GP8 (11)", "r"), ("v33", "3V3(OUT) (36)", "r"), ("vbus", "VBUS (40)", "r"), ("gnd", "GND (38)", "r")])
    s.kutu("c1", 380, 60, 170, 200, "Dönüştürücü 1", "LV ←  → HV", "#7c3aed",
           [("lv1", "LV1", "l"), ("lv2", "LV2", "l"), ("lv3", "LV3", "l"), ("hv1", "HV1", "r"), ("hv2", "HV2", "r"), ("hv3", "HV3", "r")])
    s.kutu("c2", 380, 300, 170, 200, "Dönüştürücü 2", "LV ←  → HV", "#7c3aed",
           [("lv1", "LV1", "l"), ("lv2", "LV2", "l"), ("lv3", "LV3", "l"), ("hv1", "HV1", "r"), ("hv2", "HV2", "r"), ("hv3", "HV3", "r")])
    s.kutu("b1", 760, 60, 220, 200, "Sol BTS7960", "R_EN ile L_EN birleşik", "#b91c1c",
           [("r", "RPWM (1)", "l"), ("l", "LPWM (2)", "l"), ("en", "R_EN + L_EN (3-4)", "l")])
    s.kutu("b2", 760, 300, 220, 200, "Sağ BTS7960", "R_EN ile L_EN birleşik", "#b91c1c",
           [("r", "RPWM (1)", "l"), ("l", "LPWM (2)", "l"), ("en", "R_EN + L_EN (3-4)", "l")])
    n = 1
    for c, pins in (("c1", ("gp2", "gp3", "gp4")), ("c2", ("gp6", "gp7", "gp8"))):
        for j, p in enumerate(pins):
            s.kablo("pico." + p, c + ".lv%d" % (j + 1), ["tur", "sar", "yes"][j], n, orta=(300 if c == "c1" else 345 - j * 22))
            n += 1
    for c, b in (("c1", "b1"), ("c2", "b2")):
        for j, k in enumerate(("r", "l", "en")):
            s.kablo(c + ".hv%d" % (j + 1), b + "." + k, ["tur", "sar", "yes"][j], None, orta=640 + j * 20)
    s.notu(20, 34, "2. araç: Pico → 2 seviye dönüştürücü → 2 BTS7960 (sinyal)", "#0c1a33", 17, True)
    s.notu(20, 540, "Besleme: 3V3(OUT) → iki dönüştürücünün LV pini · VBUS (5 V) → iki dönüştürücünün HV pini ve iki BTS kartının VCC (7) pini", RENK["v5"], 13.5, True)
    s.notu(20, 562, "GND: Pico GND → dönüştürücülerin iki GND'si ve BTS kartlarının GND (8) pini · R_IS (5) ve L_IS (6) boş kalır", RENK["sya"], 13.5, True)
    s.notu(20, 584, "Parantezdeki sayılar BTS7960'ın 8'li pin sırasıdır; kartın üzerindeki yazıyla karşılaştır.", RENK["gri"], 12.5)
    return s.svg("Pico, seviye dönüştürücü ve BTS7960 bağlantısı")


def bts_guc():
    s = Sema(980, 420)
    s.kutu("mot", 20, 150, 160, 90, "Motor kesme", "KCD1 çıkışı", RENK["tur"], [("p", "+", "r"), ("n", "−", "r")])
    s.kutu("y", 260, 140, 120, 110, "XT60 Y", "", "#475569", [("pi", "+", "l"), ("ni", "−", "l"), ("p1", "+1", "r"), ("n1", "−1", "r"), ("p2", "+2", "r"), ("n2", "−2", "r")])
    s.kutu("b1", 520, 30, 200, 150, "Sol BTS7960", "vidalı klemens", "#b91c1c", [("bp", "B+", "l"), ("bn", "B−", "l"), ("mp", "M+", "r"), ("mn", "M−", "r")])
    s.kutu("b2", 520, 230, 200, 150, "Sağ BTS7960", "vidalı klemens", "#b91c1c", [("bp", "B+", "l"), ("bn", "B−", "l"), ("mp", "M+", "r"), ("mn", "M−", "r")])
    s.kutu("m1", 820, 50, 140, 110, "Sol motor", "JGB37", "#334155", [("a", "uç 1", "l"), ("b", "uç 2", "l")])
    s.kutu("m2", 820, 250, 140, 110, "Sağ motor", "JGB37", "#334155", [("a", "uç 1", "l"), ("b", "uç 2", "l")])
    s.kablo("mot.p", "y.pi", "kir", 1)
    s.kablo("mot.n", "y.ni", "sya", 2)
    s.kablo("y.p1", "b1.bp", "kir", 3, orta=450)
    s.kablo("y.n1", "b1.bn", "sya", 4, orta=470)
    s.kablo("y.p2", "b2.bp", "kir", 5, orta=450)
    s.kablo("y.n2", "b2.bn", "sya", 6, orta=470)
    s.kablo("b1.mp", "m1.a", "mav", 7)
    s.kablo("b1.mn", "m1.b", "mav", 8)
    s.kablo("b2.mp", "m2.a", "mav", 9)
    s.kablo("b2.mn", "m2.b", "mav", 10)
    s.notu(20, 34, "2. araç: BTS7960 güç ve motor bağlantısı", "#0c1a33", 17, True)
    s.notu(20, 400, "Motor ters dönerse uçları değiştirme; Pico'da SOL_MOTOR_TERS / SAG_MOTOR_TERS = True yap.", RENK["gri"], 13)
    return s.svg("BTS7960 güç ve motor bağlantısı")


def servo():
    s = Sema(980, 380)
    s.kutu("ube", 20, 90, 200, 130, "UBEC çıkışı", "6,0 V'a ayarlı", RENK["mor"], [("p", "+ (kırmızı)", "r"), ("n", "− (siyah)", "r")])
    s.kutu("pico", 20, 250, 200, 100, "Pico", "", "#15803d", [("s", "GP15 (20)", "r"), ("g", "GND (18)", "r")])
    s.kutu("srv", 640, 120, 300, 180, "LD-1501MG servo", "3'lü fiş: ortadaki her zaman +", "#334155",
           [("s", "sinyal (açık renk)", "l"), ("p", "+ (kırmızı, ortada)", "l"), ("n", "− (koyu renk)", "l")])
    s.kablo("pico.s", "srv.s", "tur", 1, orta=430)
    s.kablo("ube.p", "srv.p", "kir", 2, orta=460)
    s.kablo("ube.n", "srv.n", "sya", 3, orta=490)
    s.kablo("pico.g", "ube.n", "sya", 4, yol=[(300, 325), (300, 198)])
    s.notu(20, 40, "Servo: güç UBEC'ten, sinyal Pico'dan", "#0c1a33", 17, True)
    s.notu(20, 62, "4 numaralı kablo: Pico GND ile UBEC − birleşir (ortak GND). Bu olmazsa servo titrer ya da çalışmaz.", RENK["gri"], 13)
    return s.svg("Servo bağlantısı")


def buton():
    s = Sema(980, 360)
    s.kutu("pico", 20, 70, 200, 240, "Pico", "", "#15803d", [("b", "GP16 (21)", "r"), ("l", "GP17 (22)", "r"), ("g", "GND (23)", "r")])
    s.kutu("btn", 400, 50, 200, 90, "Başlat butonu", "WD16H · 2 ayak", "#0c1a33", [("a", "ayak 1", "l"), ("b", "ayak 2", "r")])
    s.kutu("res", 340, 170, 150, 60, "330 Ω direnç", "yönü yok", "#a16207", [("a", "", "l"), ("b", "", "r")])
    s.kutu("led", 540, 160, 250, 80, "Yeşil LED", "", RENK["yes"], [("a", "uzun bacak (+)", "l"), ("k", "kısa bacak (−)", "r")])
    s.kutu("gnd", 820, 280, 140, 60, "GND", "Pico GND (23)", RENK["sya"], [("g", "", "t")])
    s.kablo("pico.b", "btn.a", "tur", 1)
    s.kablo("btn.b", "gnd.g", "sya", 2, yol=[(700, 95), (890, 95)])
    s.kablo("pico.l", "res.a", "yes", 3)
    s.kablo("res.b", "led.a", "yes", 4)
    s.kablo("led.k", "gnd.g", "sya", 5, yol=[(890, 200)])
    s.kablo("pico.g", "gnd.g", "sya", 6, yol=[(300, 250), (300, 330), (760, 330), (760, 300), (890, 300)])
    s.notu(20, 40, "Başlat butonu ve hazır LED'i", "#0c1a33", 17, True)
    s.notu(20, 345, "Buton basılınca GP16'yı GND'ye çeker (Pico iç pull-up açık). LED ters takılırsa yanmaz; bozulmaz, çevir.", RENK["gri"], 13)
    return s.svg("Buton ve LED bağlantısı")


def flysky():
    s = Sema(980, 430)
    s.kutu("rx", 20, 90, 230, 170, "FlySky iA6B", "iBUS SERVO çıkışı", "#0f766e", [("g", "− (GND)", "r"), ("p", "+ (5 V)", "r"), ("s", "S (iBUS)", "r")])
    s.kutu("c", 360, 70, 290, 220, "Seviye dönüştürücü", "boşta olan bir kanal", "#7c3aed",
           [("hv1", "HV1 (ya da HV4)", "l"), ("hv", "HV", "l"), ("hg", "GND", "l"), ("lv1", "LV1 (ya da LV4)", "r"), ("lv", "LV", "r"), ("lg", "GND", "r")])
    s.kutu("pico", 740, 60, 220, 260, "Pico", "", "#15803d",
           [("gp1", "GP1 (2)", "l"), ("v33", "3V3(OUT) (36)", "l"), ("gnd", "GND (38)", "l"), ("vbus", "VBUS (40)", "l")])
    s.kablo("rx.s", "c.hv1", "sar", 1, orta=320)
    s.kablo("c.lv1", "pico.gp1", "sar", 2, orta=700)
    s.kablo("pico.v33", "c.lv", "v33", 3, orta=715)
    s.kablo("pico.vbus", "c.hv", "v5", 4, yol=[(700, 268), (700, 370), (330, 370), (330, 180)])
    s.kablo("rx.p", "c.hv", "v5", 5, orta=300)
    s.kablo("rx.g", "c.hg", "sya", 6, orta=280)
    s.kablo("pico.gnd", "c.lg", "sya", 7, orta=730)
    s.notu(20, 36, "Kumanda alıcısı (yalnız geliştirme, yarışta sökülür)", "#0c1a33", 17, True)
    s.notu(20, 410, "Alıcı 5 V ile Pico VBUS'tan beslenir. 2. araçta dönüştürücü 1'in boş 4. kanalını kullan (HV4 → LV4 → GP1).", RENK["gri"], 13)
    return s.svg("FlySky alıcı bağlantısı")


def jetson():
    s = Sema(980, 600)
    s.kutu("j", 250, 150, 460, 300, "Jetson Orin Nano geliştirme kiti", "şematik çizim · yerleşim için kartın üzerindeki yazılara bak", "#14532d",
           [("dc", "", "t"), ("dp", "", "t"), ("usb", "", "t"), ("eth", "", "t"), ("usbc", "", "t"), ("rec", "", "b"), ("m2", "", "b")])
    portlar = [("dc", "DC IN"), ("dp", "DisplayPort"), ("usb", "USB-A ×4"), ("eth", "Ethernet"), ("usbc", "USB-C")]
    for k, ad in portlar:
        x, y = s.pin["j." + k][:2]
        s.notu(x, y + 46, ad, "#14532d", 12.5, True, True)
    for k, ad in (("rec", "Düğme başlığı"), ("m2", "Altta: SSD yuvası")):
        x, y = s.pin["j." + k][:2]
        s.notu(x, y - 36, ad, "#14532d", 12.5, True, True)
    s.notu(480, 270, "Modül + soğutucu + fan", "#64748b", 14, False, True)
    s.notu(480, 292, "Wi-Fi kartı modülün altında (M.2 Key E)", "#64748b", 12.5, False, True)
    s.notu(480, 312, "microSD yuvası modülün altında", "#64748b", 12.5, False, True)
    s.kutu("bat", 20, 20, 200, 80, "Batarya kolu", "4 A sigorta → DC fiş", RENK["mav"], [("o", "5,5 × 2,5 · iç uç +", "r")])
    s.kutu("cam", 760, 20, 200, 70, "Arducam", "USB kablo", "#334155", [("i", "USB", "l")])
    s.kutu("pico", 760, 160, 200, 70, "Pico", "micro USB kablo", "#15803d", [("i", "USB", "l")])
    s.kutu("pc", 760, 300, 200, 90, "Dizüstü (geliştirme)", "SSH · 192.168.55.1", "#475569", [("i", "USB-C kablo", "l")])
    xd, yd = s.pin["j.dc"][:2]
    s.kablo("bat.o", "j.dc", "kir", 1, yol=[(xd, 60)])
    xu = s.pin["j.usb"][0]
    s.kablo("j.usb", "cam.i", "mav", 2, yol=[(xu - 6, 55)])
    s.kablo("j.usb", "pico.i", "yes", 3, yol=[(xu + 6, 120), (730, 120), (730, 195)])
    xc = s.pin["j.usbc"][0]
    s.kablo("j.usbc", "pc.i", "gri", 4, yol=[(xc, 135), (745, 135), (745, 345)])
    s.notu(20, 500, "Masa başında: DC girişine kutudaki 19 V adaptör. Araçta: batarya kolu. İkisi aynı anda takılmaz.", RENK["kir"], 13.5, True)
    s.notu(20, 522, "Kurulumu USB bellekle (Jetson ISO) yapıyoruz; kurtarma modu ve Ubuntu bilgisayar gerekmez.", RENK["gri"], 13)
    s.notu(20, 544, "USB-C kablosu dizüstüne takılınca Jetson'a 192.168.55.1 adresiyle bağlanılır (kablosuz değil, kurallara uygun).", RENK["gri"], 13)
    s.notu(20, 566, "Ethernet yalnız internet için (güncelleme, kod indirme). Yarışta Ethernet ve Wi-Fi takılı olmaz.", RENK["gri"], 13)
    return s.svg("Jetson bağlantı noktaları")


def yerlesim():
    """Iki katin ustten gorunusu: hangi parca nereye. Olcekli degil."""
    s = Sema(1060, 800)
    s.notu(20, 30, "Yerleşim planı · üstten bakış · ÖN yukarıda", "#0c1a33", 17, True)
    s.notu(20, 52, "Plaka 270 mm boy × 120,5 mm en (Hiwonder ölçüsü, tekerler hariç). Ölçekli değil; parçayı en yakın vida deliğine göre yerleştir.", "#475569", 13)
    for x0, ad in ((50, "ALT KAT"), (600, "ÜST KAT")):
        s.kutular.append((x0, 90, 410, 600, ad, "ARKA", "#94a3b8", ()))
        s.notu(x0 + 205, 84, "ÖN", "#0c1a33", 14, True, True)
        for wx, wy in ((x0 - 32, 130), (x0 + 416, 130), (x0 - 32, 560), (x0 + 416, 560)):
            s.kutular.append((wx, wy, 26, 90, "", "", "#1f2937", ()))
    # alt kat
    s.kutu("srv", 175, 130, 160, 60, "Servo", "şasiyle takılı", RENK["tur"])
    s.kutu("ube", 70, 210, 150, 60, "UBEC", "servoya yakın", RENK["mor"])
    s.kutu("bat", 150, 290, 190, 130, "Batarya", "ortada, cırt bantla", "#334155")
    s.kutu("ana", 350, 290, 100, 130, "Ana kablo", "sigorta + Y", RENK["kir"])
    s.kutu("sur", 110, 450, 290, 80, "Motor sürücü", "1. araç: Pololu · 2. araç: iki BTS7960", "#0c1a33")
    s.kutu("ms", 65, 560, 140, 70, "Sol motor", "arkadan bakınca", RENK["gri"])
    s.kutu("mg", 305, 560, 140, 70, "Sağ motor", "arkadan bakınca", RENK["gri"])
    # ust kat
    s.kutu("kam", 740, 130, 130, 60, "Kamera", "direkte, öne bakar", RENK["mav"])
    s.kutu("jet", 620, 230, 210, 190, "Jetson", "100 × 79 mm, uzun kenar boyuna", "#16a34a")
    s.kutu("pic", 845, 230, 150, 85, "Pico", "Jetson'un yanında", "#15803d")
    s.kutu("sev", 845, 335, 150, 85, "Dönüştürücü", "Pico'nun önünde", RENK["v33"])
    s.kutu("pan", 680, 560, 250, 100, "Kontrol paneli", "ANA · MOTOR · buton · LED", RENK["kir"])
    s.notu(20, 725, "Tekerler (siyah) dönerken hiçbir kabloya değmemeli. Batarya en ağır parça: altta ve ortada olursa araç virajda devrilmez.", "#475569", 13)
    s.notu(20, 750, "Alt kattan üst kata plakanın deliklerinden geçen kablolar: Jetson DC fişi, servo sinyali ve −, sürücü sinyalleri, motor şalteri kabloları.", "#475569", 13)
    s.notu(20, 775, "Kontrol paneli arkada: hakem aracın arkasından şalterlere ve butona kolayca ulaşır.", "#475569", 13)
    return s.svg("Yerleşim planı")


def hepsi():
    kul = {4: ("#f97316", "sol motor"), 5: ("#ca8a04", "sol motor"), 6: ("#16a34a", "sol motor"), 9: ("#f97316", "sağ motor"),
           10: ("#ca8a04", "sağ motor"), 11: ("#16a34a", "sağ motor"), 20: ("#f97316", "servo"), 2: ("#0f766e", "iBUS (kumanda)"),
           21: ("#f97316", "buton"), 22: ("#16a34a", "LED"), 36: ("#0891b2", "3,3 V"), 40: ("#db2777", "5 V (USB)"),
           38: ("#1f2937", "GND"), 18: ("#1f2937", "GND"), 23: ("#1f2937", "GND")}
    return {"guc": guc(), "pololu": pololu(), "bts": bts(), "bts_guc": bts_guc(), "servo": servo(), "buton": buton(),
            "flysky": flysky(), "jetson": jetson(), "yerlesim": yerlesim(), "pico": pico_pinleri(kul)}


CSS = """.sema{width:100%;height:auto;display:block;border-radius:16px;box-shadow:var(--sh)}
.sema .iz{fill:none;stroke-width:4;stroke-linecap:round;stroke-linejoin:round;opacity:.13}
.sema .k{fill:none;stroke-width:4;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;animation:ciz .9s ease forwards}
.sema .no{opacity:0;animation:gor .3s ease forwards}.sema .no text{fill:#fff;font:700 12px Inter,sans-serif;text-anchor:middle}
.sema .kb{fill:#fff;font:700 14px Inter,sans-serif;text-anchor:middle}.sema .ka{fill:#64748b;font:500 12px Inter,sans-serif;text-anchor:middle}
.sema .pe{fill:#0f172a;font:600 12.5px Inter,sans-serif}
@keyframes ciz{to{stroke-dashoffset:0}}@keyframes gor{to{opacity:1}}
@media (prefers-reduced-motion:reduce){.sema .k{animation:none;stroke-dashoffset:0}.sema .no{animation:none;opacity:1}}"""
