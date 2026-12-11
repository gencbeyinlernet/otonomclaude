"""Gorev yoneticisi (durum makinesi). Kameranin buldugu seylere bakip hiz ve direksiyon karari verir.

Durumlar:
  BEKLE_BUTON  -> butona basilmasini bekle
  BEKLE_ISIK   -> trafik isigi yesil olana kadar bekle
  SERIT        -> seridi takip et, gorevleri kolla
  DUR_GECIT    -> yaya/hemzemin gecidin onunde dur, 5.8 sn bekle
  TUMSEK       -> yavasla, tumsegi duz gec
  SOLLAMA      -> turuncu araci soldan gec, seride don
  KAVSAK_SAG   -> cikmaz yol kavsaginda saga don
  PARK         -> kirmizi park alanina gir, dur
  KAYIP        -> serit kayboldu: dur, tekrar gorunce devam
  BITTI        -> park tamam

Bu dosya kamera ya da motor bilmez: sadece 'algi' sozlugunu alir, (hiz, direksiyon) dondurur.
Boylece bilgisayarda kayitli videoyla ya da simulasyonla da denenebilir.
"""
import ayarlar as A
from serit import pure_pursuit, viraj_hizi


class Gorev:
    def __init__(self):
        self.durum = "BEKLE_BUTON"
        self.giris = 0.0            # bu duruma girilen an
        self.alt = ""               # durumun alt adimi (sollama: sola/yaninda/saga)
        self.yesil_sayac = 0
        self.gecit_yoksay = 0.0     # bu zamana kadar gecit arama (gectigimiz gecit tekrar gorunmesin)
        self.tumsek_yoksay = 0.0
        self.kavsak_bekle = False   # cikmaz yol tabelasi goruldu
        self.park_bekle = False     # park tabelasi goruldu
        self.sollama_yapildi = False
        self.sollama_izin = False   # "sollama serbest" tabelasi goruldu
        self.son_serit = 0.0        # seridi en son gordugumuz an
        self.son_direksiyon = 0.0
        self.park_kalan_cm = None
        self.olaylar = []           # (zaman, metin) - kayit ve ekran icin

    # ------------------------------------------------------------------
    def _gec(self, yeni, t, alt=""):
        self.olaylar.append((t, "%s -> %s%s" % (self.durum, yeni, (" (" + alt + ")") if alt else "")))
        self.durum, self.giris, self.alt = yeni, t, alt

    def _serit_surus(self, algi, hiz_ust=None):
        s = algi.get("serit")
        if s and s["merkez_x"] is not None:
            d = pure_pursuit(s["merkez_x"], s["hedef_y"])
            self.son_direksiyon = d
            hiz = viraj_hizi(d)
            return (min(hiz, hiz_ust) if hiz_ust else hiz), d
        return (hiz_ust or A.HIZ_YAVAS), self.son_direksiyon

    # ------------------------------------------------------------------
    def adim(self, algi, t):
        """algi: {'buton', 'isik', 'serit', 'gecit', 'tumsek', 'turuncu', 'park', 'tabela', 'sag_bosluk'}
        t: saniye (time.monotonic). Donus: (hiz -100..100, direksiyon -100..100)."""
        s = algi.get("serit")
        if s and s["merkez_x"] is not None:
            self.son_serit = t

        tabela = algi.get("tabela")
        if tabela == "cikmaz_yol" and not self.kavsak_bekle:
            self.kavsak_bekle = True
            self.olaylar.append((t, "tabela: cikmaz yol -> ilk sag acilista don"))
        if tabela == "sollama_serbest" and not self.sollama_izin:
            self.sollama_izin = True
            self.olaylar.append((t, "tabela: sollama serbest"))
        if tabela == "park" and not self.park_bekle:
            self.park_bekle = True
            self.olaylar.append((t, "tabela: park"))

        d = self.durum
        if d == "BEKLE_BUTON":
            if algi.get("buton"):
                self._gec("BEKLE_ISIK", t)
            return 0, 0

        if d == "BEKLE_ISIK":
            self.yesil_sayac = self.yesil_sayac + 1 if algi.get("isik") == "yesil" else 0
            if self.yesil_sayac >= A.YESIL_ONAY_KARE:
                self._gec("SERIT", t)
            return 0, 0

        if d == "BITTI":
            return 0, 0

        if d == "KAYIP":
            if t - self.son_serit < 0.1:
                self._gec("SERIT", t)
            return 0, self.son_direksiyon

        if d == "DUR_GECIT":
            if t - self.giris >= A.GECIT_BEKLEME_S:
                self.gecit_yoksay = t + A.GECIT_GECIS_S
                self._gec("SERIT", t)
            return 0, 0

        if d == "TUMSEK":
            hiz, yon = self._serit_surus(algi, A.HIZ_YAVAS)
            if self.alt == "yaklas":
                if algi.get("tumsek") is None:        # tumsek tamponun altina girdi
                    self.alt, self.giris = "ustunde", t
                return hiz, yon
            if t - self.giris >= A.TUMSEK_GECIS_S:  # ustunde: direksiyonu oynatma
                self.tumsek_yoksay = t + 1.0
                self._gec("SERIT", t)
            return A.HIZ_YAVAS, 0

        if d == "SOLLAMA":
            gecen = t - self.giris
            if self.alt == "sola":
                if gecen >= A.SOLLAMA_SOLA_S:
                    self.alt, self.giris = "yaninda", t
                    self.olaylar.append((t, "sollama: sol seritteyim"))
                return A.HIZ_YAVAS + 10, -A.SOLLAMA_DIREKSIYON
            if self.alt == "yaninda":
                if gecen >= A.SOLLAMA_YANINDA_S:
                    self.alt, self.giris = "saga", t
                    self.olaylar.append((t, "sollama: saga donuyorum"))
                return self._serit_surus(algi, A.HIZ_YAVAS + 10)
            if gecen >= A.SOLLAMA_SAGA_S:
                self.sollama_yapildi = True
                self._gec("SERIT", t)
            return A.HIZ_YAVAS + 10, A.SOLLAMA_DIREKSIYON

        if d == "KAVSAK_SAG":
            if t - self.giris >= A.KAVSAK_SAG_S:
                self.kavsak_bekle = False
                self._gec("SERIT", t)
                return self._serit_surus(algi, A.HIZ_YAVAS)
            return A.HIZ_YAVAS, A.KAVSAK_DIREKSIYON

        if d == "PARK":
            return self._park(algi, t)

        # ------------------------- SERIT -------------------------
        if t - self.son_serit > A.SERIT_KAYIP_S:
            self._gec("KAYIP", t)
            return 0, self.son_direksiyon

        hiz, yon = self._serit_surus(algi)

        gecit = algi.get("gecit")
        if gecit and t > self.gecit_yoksay:
            tur, mesafe = gecit
            if mesafe <= A.GECIT_DURMA_CM:
                self._gec("DUR_GECIT", t, tur)
                return 0, 0
            if mesafe <= A.GECIT_YAVASLA_CM:
                hiz = min(hiz, A.HIZ_YAVAS)

        tumsek = algi.get("tumsek")
        if tumsek is not None and t > self.tumsek_yoksay and tumsek <= A.TUMSEK_YAVASLA_CM:
            self._gec("TUMSEK", t, "yaklas")
            return A.HIZ_YAVAS, yon

        tur = algi.get("turuncu")
        if tur and not self.sollama_yapildi:
            x, mesafe = tur
            # Izin: tabela goruldu. Tabela okunamadiysa arac cok yaklasinca yine de sollar
            # (turuncu arac kurala gore zaten sollama serbest bolgededir; takilip kalmayalim).
            sinir = A.SOLLAMA_BASLA_CM if self.sollama_izin else A.SOLLAMA_TABELASIZ_CM
            if abs(x) < A.SERIT_GENISLIGI_CM / 2 and mesafe <= sinir:
                self._gec("SOLLAMA", t, "sola")
                return A.HIZ_YAVAS + 10, -A.SOLLAMA_DIREKSIYON
            if mesafe <= A.SOLLAMA_BASLA_CM + 40:
                hiz = min(hiz, A.HIZ_YAVAS + 10)

        if self.kavsak_bekle:
            hiz = min(hiz, A.HIZ_YAVAS + 10)
            if algi.get("sag_bosluk"):
                self._gec("KAVSAK_SAG", t)
                return A.HIZ_YAVAS, A.KAVSAK_DIREKSIYON

        park = algi.get("park")
        if park is not None and (self.park_bekle or park["yakin"] < 60):
            self._gec("PARK", t, "yaklas")
            return self._park(algi, t)

        return hiz, yon

    # ------------------------------------------------------------------
    def _park(self, algi, t):
        p = algi.get("park")
        hiz_cm_s = A.HIZ_YAVAS * A.HIZ_CM_S_YUZDE
        if p is not None:
            # kirmizi alanin ortasina dogru sur
            hedef_y = max(p["yakin"] + A.KAMERA_TAMPON_CM + 10, 25)
            yon = pure_pursuit(p["x"], hedef_y)
            self.son_direksiyon = yon
            if p["uzak_gorunur"]:
                self.park_kalan_cm = p["uzak"]
                self.park_son_t = t
                if p["uzak"] <= A.PARK_DURMA_PAYI_CM:
                    self._gec("BITTI", t)
                    return 0, 0
            return A.HIZ_YAVAS, yon
        # Kirmizi alan artik gorunmuyor (kameranin kor bolgesi): son mesafeyi zamana cevirip ilerle
        if self.park_kalan_cm is not None:
            kalan = self.park_kalan_cm - (t - self.park_son_t) * hiz_cm_s
            if kalan <= A.PARK_DURMA_PAYI_CM:
                self._gec("BITTI", t)
                return 0, 0
            return A.HIZ_YAVAS, 0
        return self._serit_surus(algi, A.HIZ_YAVAS)
