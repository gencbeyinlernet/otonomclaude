#!/usr/bin/env python3
"""Siteyi uretir: docs/ altina statik, cok sayfali HTML (JavaScript olmadan da her resim ve video gorunur).

Kullanim (depo kokunden):  python3 tools/site_yap.py
Veri: tools/site_veri.json (parcalar, adimlar, pinler), docs/site/veri.js (urunler, dosyalar), kod/ (kodlar).
Gerekenler: python3-markdown, pygments.
"""
import html
import json
import os
import re
import shutil
import zipfile

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import IniLexer, PythonLexer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
D = json.load(open(os.path.join(ROOT, "tools", "site_veri.json"), encoding="utf-8"))
_v = open(os.path.join(DOCS, "site", "veri.js"), encoding="utf-8").read()
VERI = json.loads(_v[_v.index("=") + 1:].strip().rstrip(";"))
e = html.escape
REPO = "https://github.com/gencbeyinlernet/otonomclaude"
DAL = "claude/quirky-keller-atwspp"

NAV = [("kilavuz.html", "Kılavuz"), ("urunler.html", "Malzeme"), ("parcalar.html", "Parçalar"), ("montaj.html", "Montaj"), ("baglanti.html", "Kablolama"),
       ("yazilim.html", "Kurulum"), ("kod.html", "Kodlar"), ("gorevler.html", "Görevler"),
       ("simulasyon.html", "Simülasyon"), ("sunum.html", "Sunum"), ("gorseller.html", "Resimler"),
       ("videolar.html", "Videolar"), ("indir.html", "İndir"), ("asistan.html", "Asistan")]

PARCA = D["parts"]
ADIM = D["steps"]


def sayfa(yol, baslik, aciklama, govde, aktif=None, betik=""):
    R = "../" * yol.count("/")
    nav = "".join('<a href="%s%s"%s>%s</a>' % (R, h, ' aria-current="page"' if h == aktif else "", e(t)) for h, t in NAV)
    alt = "".join('<a href="%s%s">%s</a>' % (R, h, e(t)) for h, t in NAV)
    fab = "" if aktif == "asistan.html" else '<a class="btn btn-acc fab" href="%sasistan.html">Soru sor</a>' % R
    metin = """<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700&display=swap">
<script src="{R}site/giris.js"></script>
<link rel="stylesheet" href="{R}site/tasarim.css">
<link rel="stylesheet" href="{R}site/kilavuz.css">
</head><body>
<a class="skip" href="#ana">İçeriğe geç</a>
<header class="top"><div class="wrap">
<a class="logo" href="{R}index.html"><i>▲</i>Otonom Araç</a>
<nav class="nav" aria-label="Ana menü">{nav}</nav>
<details class="menu"><summary>☰ Menü</summary><nav class="nav" aria-label="Menü">{nav}</nav></details>
</div></header>
<main id="ana">
{govde}
</main>
<footer class="foot"><div class="wrap">
<div><b>Otonom Araç · MEB Robot Yarışması</b>Rize Borsa İstanbul MTAL · Bilişim Teknolojileri.<br>Görseller çoğunlukla 3B çizimdir (Pico fotoğrafı: Raspberry Pi Ltd, CC BY-SA 4.0); ölçüler şasi fotoğrafından tahmin edildi. Pist simülasyonu temsilîdir.</div>
<div><b>Sırayla</b>{alt1}</div><div><b>Diğer</b>{alt2}<a href="{repo}">GitHub deposu</a></div>
</div></footer>
{fab}
{betik}
</body></html>
""".format(t=e(baslik + (" · Otonom Araç" if yol != "index.html" else "")), d=e(aciklama), R=R, nav=nav, govde=govde,
           alt1="".join('<a href="%s%s">%s</a>' % (R, h, e(t)) for h, t in NAV[:9]),
           alt2="".join('<a href="%s%s">%s</a>' % (R, h, e(t)) for h, t in NAV[9:]), repo=REPO, fab=fab, betik=betik)
    del alt
    hedef = os.path.join(DOCS, yol)
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    open(hedef, "w", encoding="utf-8").write(metin)
    return hedef


def anim(R, ad, alt, yukle="lazy", sinif="media"):
    """Hareketli WebP (her tarayicida kendiliginden oynar). Hareket azaltma acik ise duragan resim."""
    return ('<picture><source media="(prefers-reduced-motion: reduce)" srcset="{R}site/klip/{a}.jpg">'
            '<img class="{s}" src="{R}site/anim/{a}.webp" alt="{t}" loading="{y}" width="480" height="270"></picture>'
            ).format(R=R, a=ad, t=e(alt), y=yukle, s=sinif)


def video(R, ad, baslik, poster=None):
    return ('<video controls playsinline preload="none" poster="{R}{p}"><source src="{R}{v}" type="video/mp4">'
            'Tarayıcın videoyu açamıyor: <a href="{R}{v}">videoyu indir</a>.</video>').format(
        R=R, v=ad, p=poster or ad.replace(".mp4", ".jpg"))


def hero(baslik, metin, ust="", crumb=""):
    return ('<section class="page-hero"><div class="wrap">%s%s<h1>%s</h1><p>%s</p></div></section>'
            % (crumb, ('<span class="eyebrow">%s</span>' % e(ust)) if ust else "", e(baslik), metin))


def adim_nolari(s):
    n = set()
    for a, b in re.findall(r"(\d+)\s*[–-]\s*(\d+)", s):
        n.update(range(int(a), int(b) + 1))
    n.update(int(x) for x in re.findall(r"\d+", re.sub(r"(\d+)\s*[–-]\s*(\d+)", "", s)))
    return n


def parca_klip(p):
    return "parca_" + p["f"]


# =====================================================================
# Ana sayfa
# =====================================================================
def ana_sayfa():
    R = ""
    yol = [
        ("Parçaları tanı", "14 parça: her birinin ne olduğu, ne işe yaradığı ve nereye takıldığı.", "parcalar.html",
         anim(R, "parca_02_jetson", "Jetson bilgisayarın animasyonu")),
        ("Aracı monte et", "12 adımda şasiden bitmiş araca. Her adımın hareketli anlatımı var.", "montaj.html",
         anim(R, "adim_05", "Güç dağıtımı montaj animasyonu")),
        ("Kabloları bağla, ilk test", "Güç hattı, pin planı ve ilk çalıştırma kontrol listesi.", "baglanti.html",
         anim(R, "adim_12", "Kablolama animasyonu")),
        ("Yazılımı kur", "Jetson ve Pico'ya programı yükle, kamerayı kalibre et.", "yazilim.html",
         '<img class="media" src="site/img/kod.jpg" alt="Arabanın programı" loading="lazy" width="960" height="540">'),
        ("Görevleri öğren", "Trafik ışığı, geçitler, tümsek, sollama, çıkmaz yol, park: araç ne görür, ne yapar?",
         "gorevler.html", '<img class="media" src="site/img/sim2.jpg" alt="Araç turuncu aracı solluyor" loading="lazy" width="960" height="540">'),
        ("Simülasyonda dene", "Pistte bir turu izle: durumlar, puan ve süre canlı hesaplanır.", "simulasyon.html",
         '<img class="media" src="site/img/sim.jpg" alt="Pist simülasyonu" loading="lazy" width="960" height="540">'),
    ]
    kart = "".join(
        '<a class="card" href="%s"><span class="num">%d</span>%s<div class="in"><h3>%s</h3><p>%s</p><span class="more">Aç →</span></div></a>'
        % (h, i + 1, m, e(t), e(a)) for i, (t, a, h, m) in enumerate(yol))
    bolum = "".join('<li><button data-t="%d"><time>%d:%02d</time>%s</button></li>' % (s, s // 60, s % 60, e(n)) for s, n in D["chapters"])
    kutu = [
        ("videolar.html", '<img src="site/img/poster.jpg" alt="" loading="eager">', "Videolar", "Montaj videosu, 12 adım, 14 parça", True, "#ef4444"),
        ("gorseller.html", '<img src="site/img/f_side.jpg" alt="" loading="eager">', "Resimler", "Bitmiş araç, parça kartları", False, "#3b82f6"),
        ("sunum.html", '<img src="site/slayt/01.jpg" alt="" loading="eager">', "Sunum", "29 slayt · PowerPoint · PDF", False, "#a855f7"),
        ("montaj.html", '<img src="site/anim/adim_05.webp" alt="" loading="eager">', "Montaj", "12 adım, hareketli anlatım", False, "#ff7a1a"),
        ("urunler.html", '<img src="site/img/p_jetson.jpg" alt="" loading="eager">', "Malzeme listesi", "Parçalar, adetler, fiyatlar", False, "#14b8a6"),
        ("yazilim.html", '<img src="site/img/kod.jpg" alt="" loading="eager">', "Yazılım kurulumu", "Adım adım arabayı hazırla", False, "#38bdf8"),
        ("simulasyon.html", '<img src="site/img/sim.jpg" alt="" loading="eager">', "Simülasyon", "Araba pistte tur atıyor", False, "#22c55e"),
        ("kod.html", '<img src="site/img/sim2.jpg" alt="" loading="eager">', "Kodlar", "Bütün görevlerin programı", False, "#eab308"),
    ]
    hep = "".join('<a class="tile" href="%s" style="--c:%s">%s%s<span class="lbl"><b>%s</b><span>%s</span></span></a>'
                  % (h, c, m, '<span class="play" aria-hidden="true">▶</span>' if oyna else "", e(t), e(a)) for h, m, t, a, oyna, c in kutu)
    govde = """
<section class="hero"><div class="wrap">
 <div>
  <span class="eyebrow">MEB Robot Yarışması · Otonom Araç</span>
  <h1>Sıfırdan yarışmaya: <em>kendi kendine giden</em> araç</h1>
  <p>Hiç bilmeyen biri bile bu sitedeki 6 adımı sırayla izleyerek aracı kurar, programlar ve pistte çalıştırır.</p>
  <div class="btns"><a class="btn btn-acc" href="kilavuz.html">Kurulum kılavuzuyla başla →</a><a class="btn btn-ghost" href="parcalar.html">Parçalar</a><a class="btn btn-ghost" href="simulasyon.html">Simülasyonu izle</a><a class="btn btn-ghost" href="sunum.html">Sunum</a></div>
  <div class="stats"><div class="stat"><b>600</b><span>görev puanı</span></div><div class="stat"><b>240 sn</b><span>süre sınırı</span></div><div class="stat"><b>14</b><span>parça</span></div><div class="stat"><b>12</b><span>montaj adımı</span></div></div>
 </div>
 <img class="hero-img" src="site/img/f_front.jpg" alt="Bitmiş otonom araç, önden 3B çizim" width="960" height="540">
</div></section>

<section class="band white"><div class="wrap">
 <div class="sec-head"><span class="eyebrow">Ne görmek istersin?</span><h2>Videolar, resimler, sunum, montaj, malzeme, kod: hepsi ayrı yerde</h2></div>
 <div class="tiles">{hep}</div>
</div></section>

<section class="band"><div class="wrap road">
 <div class="sec-head"><span class="eyebrow">Yol haritası</span><h2>6 adımda sıfırdan yarışmaya</h2><p class="lead">Sırayla git. Her kartın içinde resimler, hareketli anlatım ve yapılacakların listesi var.</p></div>
 <div class="grid g3">{kart}</div>
</div></section>

<section class="band dark" id="video"><div class="wrap">
 <div class="sec-head"><span class="eyebrow">Montaj videosu</span><h2>68 saniyede bütün montaj</h2><p class="lead">Oynat'a bas. Bölüm adına basınca video oraya atlar.</p></div>
 <div class="player"><video id="vid" controls playsinline preload="metadata" poster="site/img/poster.jpg"><source src="site/montaj_720p.mp4" type="video/mp4"><a href="site/montaj_720p.mp4">Videoyu indir</a></video></div>
 <ul class="chap" id="chap">{bolum}</ul>
 <p class="small" style="margin-top:14px;color:#9fb0c9">Büyük boy (1080p): <a href="gorseller/otonom_arac_montaj.mp4" style="color:#ffb27a">indir</a></p>
</div></section>

<section class="band white"><div class="wrap">
 <div class="sec-head"><span class="eyebrow">Bitmiş araç</span><h2>Böyle görünecek</h2></div>
 <div class="gal wide">
  <a href="gorseller/final_front.png"><img src="site/img/f_front2.jpg" alt="Önden" loading="lazy"><span>Önden</span></a>
  <a href="gorseller/final_side.png"><img src="site/img/f_side.jpg" alt="Yandan" loading="lazy"><span>Yandan</span></a>
  <a href="gorseller/final_rule.png"><img src="site/img/f_rule.jpg" alt="Kural kutusu içinde" loading="lazy"><span>20 × 30 × 25 cm kural kutusunda</span></a>
 </div>
</div></section>

""".format(kart=kart, bolum=bolum, hep=hep)
    betik = """<script>
document.getElementById('chap').addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;var v=document.getElementById('vid');v.currentTime=+b.dataset.t;v.play();});
</script>"""
    sayfa("index.html", "Otonom Araç · Sıfırdan yarışmaya", "Otonom araç: parçalar, montaj, kablolama, yazılım, görevler ve pist simülasyonu.", govde, None, betik)


# =====================================================================
# Parcalar
# =====================================================================
def parcalar():
    kart = "".join(
        '<a class="card" href="parca/%s.html">%s<div class="in"><span class="badge">%s</span><h3>%s</h3><p>%s</p><span class="more">Nasıl takılır →</span></div></a>'
        % (p["id"], anim("", parca_klip(p), p["t"] + " animasyonu"), e(p["adim"]), e(p["t"]), e(p["nedir"])) for p in PARCA)
    govde = hero("Parçaları tanı", "Aracın 14 parçası. Her kartta parçanın hareketli anlatımı var. Karta basınca ne işe yaradığını ve nasıl takıldığını adım adım görürsün.", "1. adım") + \
        '<section class="band"><div class="wrap"><div class="grid g3">%s</div></div></section>' % kart
    sayfa("parcalar.html", "Parçalar", "Otonom aracın 14 parçası: ne olduğu, ne işe yaradığı, nasıl takıldığı.", govde, "parcalar.html")

    for i, p in enumerate(PARCA):
        R = "../"
        onceki, sonraki = PARCA[i - 1] if i else None, PARCA[i + 1] if i + 1 < len(PARCA) else None
        adimlar = sorted(adim_nolari(p["adim"]))
        adim_link = " ".join('<a href="../adim/%02d.html">Adım %d: %s</a>' % (n, n, e(ADIM[n - 1][0])) for n in adimlar if 1 <= n <= 12)
        govde = hero(p["t"], e(p["nedir"]), "Parça %d / %d · %s" % (i + 1, len(PARCA), p["adet"]),
                     '<div class="crumb"><a href="../parcalar.html">← Bütün parçalar</a></div>')
        govde += """<section class="band"><div class="wrap detail">
<div class="stage">{anim}
 <p class="cap">Hareketli anlatım. <a href="../site/klip/{k}.mp4">Videoyu tam ekran aç</a></p>
 <a href="../gorseller/parca_{f}.png"><img src="../site/img/k_parca_{f}.jpg" alt="{t} parça kartı" loading="lazy" style="border-radius:18px;margin-top:16px;box-shadow:var(--sh)"></a>
 <p class="cap">Parça kartı (büyütmek için bas)</p>
</div>
<div>
 <div class="box"><h3><span class="ic">?</span>Nedir?</h3><p>{nedir}</p></div>
 <div class="box"><h3><span class="ic">⚙</span>Ne işe yarar?</h3><p>{isi}</p></div>
 <div class="box"><h3><span class="ic">🔧</span>Nasıl takılır?</h3><ol class="steps">{tak}</ol></div>
 <div class="box"><h3><span class="ic">⚡</span>Bağlantı</h3><p>{bag}</p></div>
 <div class="box warn"><h3><span class="ic">!</span>Dikkat</h3><p>{dikkat}</p></div>
 <div class="box"><h3><span class="ic">▶</span>Hangi montaj adımında?</h3><p>{adim}</p></div>
 <img src="../site/img/{img}.jpg" alt="{t} fotoğrafı" loading="lazy" style="border-radius:18px;background:#fff;box-shadow:var(--sh)">
</div></div>
<div class="wrap"><nav class="pager">{once}{sonra}</nav></div></section>""".format(
            anim=anim(R, parca_klip(p), p["t"] + " animasyonu", "eager", "anim"), k=parca_klip(p), f=p["f"], t=e(p["t"]),
            nedir=e(p["nedir"]), isi=e(p["isi"]), tak="".join("<li>%s</li>" % e(x) for x in p["tak"]), bag=e(p["bag"]),
            dikkat=e(p["dikkat"]), adim=adim_link or e(p["adim"]), img=p["img"],
            once=('<a href="%s.html"><small>← Önceki parça</small>%s</a>' % (onceki["id"], e(onceki["t"]))) if onceki else "<span></span>",
            sonra=('<a class="next" href="%s.html"><small>Sonraki parça →</small>%s</a>' % (sonraki["id"], e(sonraki["t"]))) if sonraki
            else '<a class="next" href="../montaj.html"><small>Sıradaki →</small>Montaja geç</a>')
        sayfa("parca/%s.html" % p["id"], p["t"], p["nedir"], govde, "parcalar.html")


# =====================================================================
# Montaj
# =====================================================================
def montaj():
    kart = "".join(
        '<a class="card" href="adim/%02d.html">%s<div class="in"><span class="badge">Adım %d / 12</span><h3>%s</h3><p>%s</p><span class="more">Adım adım →</span></div></a>'
        % (i + 1, anim("", "adim_%02d" % (i + 1), s[0] + " animasyonu"), i + 1, e(s[0]), e(s[2][0])) for i, s in enumerate(ADIM))
    bolum = "".join('<li><button data-t="%d"><time>%d:%02d</time>%s</button></li>' % (s, s // 60, s % 60, e(n)) for s, n in D["chapters"])
    govde = hero("Aracı monte et", "Önce ölç, sonra kur. Montaj boyunca batarya takılı olmasın. İkinci araç aynı adımlarla kurulur.", "2. adım")
    govde += '<section class="band"><div class="wrap"><div class="box warn"><h3><span class="ic">→</span>Parçalar geldiyse buradan başla</h3><p>Bu sayfa montajın 3B animasyonlu özetidir. Gerçek kurulumu, lehimden Jetson kurulumuna ve kumandaya kadar sırayla <a href="kilavuz.html"><b>Kurulum kılavuzu</b></a> anlatır.</p></div></div></section>'
    govde += """<section class="band dark"><div class="wrap">
<div class="sec-head"><h2>Bütün montaj tek videoda</h2><p class="lead">Bölüm adına basınca video oraya atlar.</p></div>
<div class="player"><video id="vid" controls playsinline preload="metadata" poster="site/img/poster.jpg"><source src="site/montaj_720p.mp4" type="video/mp4"></video></div>
<ul class="chap" id="chap">{b}</ul></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><h2>12 adım</h2><p class="lead">Her adımın hareketli anlatımı kartın üstünde oynar. Ayrıntı için karta bas.</p></div>
<div class="grid g3">{k}</div>
<nav class="pager"><a href="parcalar.html"><small>← Önceki</small>Parçalar</a><a class="next" href="baglanti.html"><small>Sıradaki →</small>Kablolama ve ilk test</a></nav></div></section>""".format(b=bolum, k=kart)
    betik = """<script>document.getElementById('chap').addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;var v=document.getElementById('vid');v.currentTime=+b.dataset.t;v.play();});</script>"""
    sayfa("montaj.html", "Montaj", "12 adımda otonom aracın montajı, videolu.", govde, "montaj.html", betik)

    for i, (t, img, li, notu, uyari) in enumerate(ADIM):
        n = i + 1
        parcalar_ = [p for p in PARCA if n in adim_nolari(p["adim"])]
        cip = "".join('<a href="../parca/%s.html"><img src="../site/img/%s.jpg" alt="">%s</a>' % (p["id"], p["img"], e(p["t"])) for p in parcalar_)
        govde = hero(t, "Adım %d / 12" % n, "Montaj", '<div class="crumb"><a href="../montaj.html">← Bütün adımlar</a></div>')
        govde += """<section class="band"><div class="wrap detail">
<div class="stage">{anim}<p class="cap">Hareketli anlatım. <a href="../site/klip/adim_{n:02d}.mp4">Videoyu tam ekran aç</a></p>
<img src="../site/img/{img}" alt="{t} resmi" loading="lazy" style="border-radius:18px;margin-top:16px;box-shadow:var(--sh)"></div>
<div>
 <div class="box"><h3><span class="ic">🔧</span>Yapılacaklar</h3><ol class="steps">{li}</ol></div>
 <div class="box {w}"><h3><span class="ic">!</span>{wt}</h3><p>{notu}</p></div>
 {cip}
</div></div>
<div class="wrap"><nav class="pager">{once}{sonra}</nav></div></section>""".format(
            anim=anim("../", "adim_%02d" % n, t + " animasyonu", "eager", "anim"), n=n, img=img, t=e(t),
            li="".join("<li>%s</li>" % e(x) for x in li), w="warn" if uyari else "", wt="Dikkat" if uyari else "Not", notu=e(notu),
            cip=('<div class="box"><h3><span class="ic">▣</span>Bu adımın parçaları</h3><div class="chips">%s</div></div>' % cip) if cip else "",
            once=('<a href="%02d.html"><small>← Adım %d</small>%s</a>' % (n - 1, n - 1, e(ADIM[n - 2][0]))) if n > 1 else '<a href="../parcalar.html"><small>← Önceki</small>Parçalar</a>',
            sonra=('<a class="next" href="%02d.html"><small>Adım %d →</small>%s</a>' % (n + 1, n + 1, e(ADIM[n][0]))) if n < 12
            else '<a class="next" href="../baglanti.html"><small>Sıradaki →</small>Kablolama ve ilk test</a>')
        sayfa("adim/%02d.html" % n, "Adım %d: %s" % (n, t), "Montaj adımı %d: %s" % (n, t), govde, "montaj.html")


# =====================================================================
# Kablolama, pinler, ilk test
# =====================================================================
def baglanti():
    def B(t, s, c=""):
        return '<span class="bx %s">%s<small>%s</small></span>' % (c, e(t), e(s))
    ar = '<span class="ar">→</span>'
    akis = [("Ana hat", [B("Batarya", "3S · 11,1 V"), B("15 A sigorta", "kısa devreye karşı", "red"), B("Ana şalter", "KCD1", "red"), B("XT60 Y", "3 kola ayrılır")]),
            ("Motor kolu · 1. araç", [B("Motor kesme", "KCD1", "red"), B("Pololu VNH5019", "VIN / GND"), B("2 arka motor", "M1 sol · M2 sağ")]),
            ("Motor kolu · 2. araç", [B("Motor kesme", "KCD1", "red"), B("XT60 Y", "2 karta böl"), B("BTS7960 ×2", "B+ / B−"), B("2 arka motor", "her kart 1 motor · M+ / M−")]),
            ("Jetson kolu", [B("4 A sigorta", "Jetson hattı", "red"), B("DC jak", "5,5 × 2,5 · iç uç +"), B("Jetson", "giriş 9–20 V")]),
            ("Servo kolu", [B("UBEC", "6,0 V çıkış"), B("Servo", "LD-1501MG")]),
            ("Sinyal", [B("Kamera", "USB"), B("Jetson", "görür, karar verir"), B("Pico", "USB seri"), B("Motor sürücü + servo", "PWM")])]
    akis_h = "".join('<div class="row"><b>%s</b><div class="chain">%s</div></div>' % (e(a), ar.join(b)) for a, b in akis)
    pin = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % e(c) for c in r) for r in D["pins"])
    bts_h = """<div class="grid g2" style="margin-top:28px">
<div class="box"><h3><span class="ic">1</span>1. araç: Pololu VNH5019</h3><ol class="steps">
<li>Pololu'nun alt sırasındaki pinlere başlık lehimle; VIN / GND ve M1A, M1B, M2A, M2B için klemensleri lehimle.</li>
<li>Güç: motor kesme şalterinden gelen + → VIN, − → GND.</li>
<li>Motor: sol motor → M1A / M1B, sağ motor → M2A / M2B.</li>
<li>Sinyal (doğrudan, dönüştürücü yok): GP2 → M1INA, GP3 → M1INB, GP4 → M1PWM, GP6 → M2INA, GP7 → M2INB, GP8 → M2PWM.</li>
<li>Pico 3V3(OUT) (pin 36) → VDD, Pico GND → GND. EN ve CS pinleri boş kalır.</li>
<li>Thonny'de <code>main.py</code>: <code>SURUCU = "VNH5019"</code>.</li></ol></div>
<div class="box"><h3><span class="ic">2</span>2. araç: BTS7960 ×2</h3><ol class="steps">
<li>Her motora bir kart: sol kart ve sağ kart. Kartları etiketle.</li>
<li>Güç: motor kesme şalterinden sonra XT60 Y → iki kartın B+ / B− vidalı girişi.</li>
<li>Motor: sol motor → sol kart M+ / M−, sağ motor → sağ kart M+ / M−.</li>
<li>Her kartta R_EN ile L_EN'i kısa bir kabloyla birleştir (ikisi aynı sinyali alır).</li>
<li>Seviye dönüştürücü 1: LV ← Pico 3V3(OUT), HV ← Pico VBUS (pin 40), GND ← GND. LV1 ← GP2, LV2 ← GP3, LV3 ← GP4; HV1 → sol RPWM, HV2 → sol LPWM, HV3 → sol EN.</li>
<li>Seviye dönüştürücü 2: aynı besleme. LV1 ← GP6, LV2 ← GP7, LV3 ← GP8; HV1 → sağ RPWM, HV2 → sağ LPWM, HV3 → sağ EN.</li>
<li>İki kartın VCC'si → Pico VBUS (5 V), GND → ortak GND. R_IS ve L_IS boş kalır.</li>
<li>Thonny'de <code>main.py</code>: <code>SURUCU = "BTS7960"</code>.</li></ol></div></div>
<p class="small" style="margin-top:10px">Yanlış SURUCU ayarında motorlar dönmez ya da hep frende kalır; kart bozulmaz. Pico'ya bağlanınca Thonny'de <code>?</code> yaz: <code>DURUM surucu=...</code> satırı hangi ayarın yüklü olduğunu söyler.</p>"""
    test = "".join("<li>%s</li>" % e(t) for t in D["tests"])
    govde = hero("Kabloları bağla, ilk testi yap", "Önce güç hattını kur, sonra sinyal kablolarını tak. En son tekerler havadayken ilk testi yap.", "3. adım")
    govde += """<section class="band" id="guc"><div class="wrap">
<div class="sec-head"><h2>Güç hattı</h2><p class="lead"><b>Jetson için ayrı güç kaynağı gerekmez.</b> Bataryadan 4 A sigortayla DC girişine bağlanır (giriş 9–20 V; 3S batarya 10,5–12,6 V). 19 V adaptör sadece masa başında.</p></div>
<div class="flow">{akis}</div>
<div class="grid g2" style="margin-top:24px">
 <div class="card">{a12}<div class="in"><h3>Kablolama animasyonu</h3><p>Bütün kablolar yerinde. Kablolar tekere ve servo koluna değmemeli.</p></div></div>
 <a class="card" href="gorseller/once_sonra.png"><img class="media" src="site/img/k_once_sonra.jpg" alt="Önce ve sonra" loading="lazy"><div class="in"><h3>Önce / sonra</h3><p>Şasinin ilk hali ve bitmiş araç.</p></div></a>
</div></div></section>
<section class="band white" id="pin"><div class="wrap">
<div class="sec-head"><h2>Pico pin planı</h2><p class="lead">Kamera → USB → Jetson → USB → Pico → PWM → motor sürücü ve servo. Pinler iki araçta aynı; yalnız bağlandıkları kart farklı. Kod bu pinlere göre yazıldı (<a href="kod.html#pico-main-py">pico/main.py</a>).</p></div>
<div class="scroll"><table class="tbl"><thead><tr><th>Pico pini</th><th>1. araç · Pololu VNH5019</th><th>2. araç · BTS7960 ×2</th><th>Görev</th></tr></thead><tbody>{pin}</tbody></table></div>
{bts}
</div></section>
<section class="band" id="test"><div class="wrap">
<div class="sec-head"><h2>İlk test</h2><p class="lead">Tekerler havadayken başla. Bir adım tutmazsa dur, sebebini bul.</p></div>
<div class="box"><ol class="steps">{test}</ol></div>
<p>Sonra yazılımı kur: <code>test_donanim.py</code> programı kamera, buton, LED, direksiyon ve motorları tek tek dener.</p>
<nav class="pager"><a href="montaj.html"><small>← Önceki</small>Montaj</a><a class="next" href="yazilim.html"><small>Sıradaki →</small>Yazılımı kur</a></nav>
</div></section>""".format(akis=akis_h, a12=anim("", "adim_12", "Kablolama animasyonu"), pin=pin, test=test, bts=bts_h)
    sayfa("baglanti.html", "Kablolama ve ilk test", "Güç hattı, Pico pin planı ve ilk çalıştırma kontrol listesi.", govde, "baglanti.html")


# =====================================================================
# Yazilim kurulumu (kod/README.md)
# =====================================================================
def kopya_betik():
    return """<script>
document.querySelectorAll('pre').forEach(function(p){if(!p.closest('.term'))return;var b=document.createElement('button');b.className='copy';b.type='button';b.textContent='Kopyala';
b.onclick=function(){navigator.clipboard.writeText(p.innerText).then(function(){b.textContent='Kopyalandı ✓';setTimeout(function(){b.textContent='Kopyala'},1500)})};p.parentNode.appendChild(b);});
</script>"""


def yazilim():
    md = open(os.path.join(ROOT, "kod", "README.md"), encoding="utf-8").read()
    # Gorev tablosu gorevler sayfasinda; burada kurulum adimlari
    md = md.split("## Pistteki görevler")[0]
    h = markdown.markdown(md, extensions=["tables", "fenced_code"])
    h = re.sub(r"<pre><code[^>]*>(.*?)</code></pre>", lambda m: '<div class="term"><pre>%s</pre></div>' % m.group(1), h, flags=re.S)
    h = h.replace('href="pico/main.py"', 'href="kod.html#pico-main-py"')
    h = h.replace("<table>", "<div class=\"scroll\"><table class=\"tbl\">").replace("</table>", "</table></div>")
    govde = hero("Yazılımı kur: arabayı hazır hale getir", "Jetson'a ve Pico'ya programı yükle, donanımı dene, kamerayı ayarla. Komutların yanındaki <b>Kopyala</b> düğmesine bas, terminale yapıştır.", "4. adım")
    govde += """<section class="band"><div class="wrap"><div class="md">%s</div>
<div class="btns"><a class="btn btn-acc" href="kod.zip" download>Kodları indir (ZIP)</a><a class="btn" href="kod.html">Kodları oku</a><a class="btn" href="gorevler.html">Görevler →</a></div>
<nav class="pager"><a href="baglanti.html"><small>← Önceki</small>Kablolama ve ilk test</a><a class="next" href="kod.html"><small>Sıradaki →</small>Kodlar</a></nav>
</div></section>""" % h
    sayfa("yazilim.html", "Yazılım kurulumu", "Jetson ve Pico'ya yazılım kurulumu, adım adım.", govde, "yazilim.html", kopya_betik())


# =====================================================================
# Kodlar
# =====================================================================
KOD = [
    ("pico/main.py", "Pico: motorlar, direksiyon, buton, LED", "Jetson'dan gelen hız ve direksiyon komutunu uygular. 0,2 sn komut gelmezse motorları durdurur."),
    ("jetson/ana.py", "Ana program", "Kamerayı okur, bütün algılayıcıları sırayla çalıştırır, kararı Pico'ya yollar."),
    ("jetson/ayarlar.py", "Bütün ayarlar", "Hızlar, mesafeler, renkler, süreler. Ayar yapılacak tek yer burası."),
    ("jetson/gorev.py", "Görev yöneticisi (durum makinesi)", "Hangi görevde olduğunu bilir; hız ve direksiyon kararını verir."),
    ("jetson/serit.py", "Şerit takibi", "Beyaz çizgileri bulur, Pure Pursuit ile direksiyon açısını hesaplar."),
    ("jetson/nesneler.py", "Nesne algılama", "Trafik ışığı, yaya ve hemzemin geçidi, tümsek, turuncu araç, kırmızı park alanı."),
    ("jetson/tabela.py", "Tabela tanıma", "Tabelaları kayıtlı şablon resimlerle karşılaştırır."),
    ("jetson/kusbakisi.py", "Kuşbakışı dönüşüm", "Görüntüyü yukarıdan bakıyormuş gibi düzleştirir; mesafe doğrudan cm çıkar."),
    ("jetson/kamera.py", "Kamera", "Kamerayı açar, pozlamayı kilitler (salon ışığı renkleri bozmasın)."),
    ("jetson/pico_baglanti.py", "Pico bağlantısı", "USB seri port: S ve L komutlarını yollar, BUTON mesajını okur."),
    ("jetson/test_donanim.py", "Donanım testi", "Kamera, Pico, buton, LED, direksiyon ve motorları sırayla dener."),
    ("jetson/kalibrasyon.py", "Kamera kalibrasyonu", "Yere konan 4 işarete tıklayarak kuşbakışı ayarı."),
    ("jetson/renk_ayar.py", "Renk ayarı", "Kaydırıcılarla renk aralığını bulur."),
    ("jetson/sablon_kaydet.py", "Tabela şablonu kaydetme", "Yarışma tabelalarının fotoğrafından şablon çıkarır."),
    ("jetson/sentetik_test.py", "Bilgisayarda test", "Yapay kamera görüntüleriyle 28 test: hepsi TAMAM demeli."),
    ("jetson/otonom.service", "Otomatik başlatma", "Jetson açılınca programı kendiliğinden başlatır."),
]


def kod_kopyala():
    hedef = os.path.join(DOCS, "kod")
    if os.path.exists(hedef):
        shutil.rmtree(hedef)
    shutil.copytree(os.path.join(ROOT, "kod"), hedef, ignore=shutil.ignore_patterns("__pycache__", "kayit", "*.pyc", "test_kare.jpg"))
    z = os.path.join(DOCS, "kod.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for kok, _, dosyalar in os.walk(hedef):
            for d in sorted(dosyalar):
                tam = os.path.join(kok, d)
                zf.write(tam, os.path.join("otonom-arac-kod", os.path.relpath(tam, hedef)))
    return os.path.getsize(z)


def kodlar():
    fm = HtmlFormatter(style="github-dark", nowrap=False, cssclass="hl")
    css = fm.get_style_defs(".hl")
    dosyalar = ""
    for yol, ad, acik in KOD:
        kaynak = open(os.path.join(ROOT, "kod", yol), encoding="utf-8").read()
        lex = IniLexer() if yol.endswith(".service") else PythonLexer()
        satir = kaynak.count("\n")
        kimlik = re.sub(r"[^a-z0-9]+", "-", yol.lower()).strip("-")
        dosyalar += """<details class="file" id="{k}"{ac}><summary><b>{y}</b><span>{ad} · {s} satır</span></summary>
<div class="codewrap"><p>{acik} <a href="kod/{y}" download>İndir</a> · <a href="{repo}/blob/{dal}/kod/{y}">GitHub'da aç</a></p>
<div class="code">{h}</div></div></details>""".format(k=kimlik, ac=" open" if yol == "jetson/gorev.py" else "", y=e(yol), ad=e(ad), s=satir, acik=e(acik),
                                                    repo=REPO, dal=DAL, h=highlight(kaynak, lex, fm))
    boy = kod_kopyala()
    akis = [("Kamera", "640 × 480 · 30 kare/sn", "kamera.py"), ("Kuşbakışı", "yer düzlemi, 1 cm = 4 px", "kusbakisi.py"),
            ("Algılama", "şerit · ışık · geçit · tümsek · araç · park · tabela", "serit.py · nesneler.py · tabela.py"),
            ("Görev yöneticisi", "durum makinesi: hız + direksiyon", "gorev.py"), ("Pico", "USB: S hız direksiyon", "pico/main.py"),
            ("Motor + servo", "Pololu VNH5019 ya da BTS7960 · LD-1501MG", "")]
    ark = '<span class="ar">→</span>'.join('<div class="node"><b>%s</b><small>%s</small><br><code>%s</code></div>' % (e(a), e(b), e(c)) if c else
                                           '<div class="node"><b>%s</b><small>%s</small></div>' % (e(a), e(b)) for a, b, c in akis)
    fsm = ('<span>BEKLE_BUTON</span><i>→</i><span>BEKLE_ISIK</span><i>→</i><span>SERIT</span><i>⇄</i>'
           '<span class="t">DUR_GECIT</span><span class="t">TUMSEK</span><span class="t">SOLLAMA</span><span class="t">KAVSAK_SAG</span><span class="t">KAYIP</span>'
           '<i>→</i><span class="t">PARK</span><i>→</i><span>BITTI</span>')
    govde = hero("Arabanın kodları", "Bütün kod Türkçe açıklamalı. Pistteki bütün görevler hazır. Bilgisayarda kamera olmadan denemek için <code>sentetik_test.py</code> var: 28 testin hepsi geçiyor.", "4. adım · Kodlar")
    govde += """<style>{css}.hl{{background:transparent}}.hl pre{{margin:0}}</style>
<section class="band"><div class="wrap">
<div class="sec-head"><h2>Araba nasıl düşünüyor?</h2><p class="lead">Her karede (saniyede 30 kez) aynı sıra çalışır:</p></div>
<div class="arch">{ark}</div>
<div class="box" style="margin-top:22px"><h3><span class="ic">◎</span>Durum makinesi</h3><div class="fsm">{fsm}</div>
<p class="small" style="margin-top:10px">Turuncu kutular görev durumları. Görev bitince araç yine SERIT (şerit takibi) durumuna döner. <a href="simulasyon.html">Simülasyonda canlı izle →</a></p></div>
<div class="btns"><a class="btn btn-acc" href="kod.zip" download>Bütün kodları indir (ZIP, {kb} KB)</a><a class="btn" href="{repo}/tree/{dal}/kod">GitHub'da kod klasörü</a><a class="btn" href="yazilim.html">Kurulum adımları</a></div>
</div></section>
<section class="band white"><div class="wrap"><div class="sec-head"><h2>Dosyalar</h2><p class="lead">Dosya adına basınca kod açılır.</p></div>{d}
<nav class="pager"><a href="yazilim.html"><small>← Önceki</small>Yazılım kurulumu</a><a class="next" href="gorevler.html"><small>Sıradaki →</small>Görevler</a></nav></div></section>""".format(
        css=css, ark=ark, fsm=fsm, kb=boy // 1024, repo=REPO, dal=DAL, d=dosyalar)
    sayfa("kod.html", "Kodlar", "Otonom aracın Jetson ve Pico kodları, açıklamalı.", govde, "kod.html")


# =====================================================================
# Gorevler
# =====================================================================
GOREV = [
    ("🔘", "Buton ile başlatma", "50", "Araç bilgisayar bağlanmadan, butona basınca hazır hâle gelmeli.",
     "Buton Pico'nun GP16 pinine bağlı. Basılınca Pico Jetson'a <code>BUTON</code> yazar.",
     "Program Jetson açılınca kendiliğinden başlar (otonom.service). Butona basılınca trafik ışığını beklemeye geçer, LED yanar.",
     "pico/main.py · gorev.py → BEKLE_BUTON", "—", "test_donanim.py 4. adım: butona bas, 'BUTON TAMAM' yazmalı."),
    ("🚦", "Trafik ışığı", "50", "Yeşil yandıktan sonra en geç 3 sn içinde hareket etmeli. Işık başlangıçtan 1 m ileride, sağda.",
     "Görüntünün sağ üst bölgesinde çok parlak, yuvarlak, renkli leke arar: kırmızı, sarı ya da yeşil.",
     "Yeşili art arda 3 karede (0,1 sn) görünce kalkar. Süre araç hareket edince başlar.",
     "nesneler.trafik_isigi · BEKLE_ISIK", "ISIK_BOLGESI, ISIK_LAMBA_V_MIN, YESIL_ONAY_KARE", "LED'li ışıkla dene: kırmızıda beklemeli, yeşilde hemen kalkmalı."),
    ("🛣️", "Şerit takibi ve bölge tamamlama", "50", "Parkurdan çıkmadan, sollama yasağı olan bölgelerde şerit ihlali yapmadan bölgeyi bitirmek.",
     "Kuşbakışı görüntüde beyaz çizgileri kayan pencerelerle bulur. Sağ ve sol çizginin ortası şeridin ortasıdır.",
     "Pure Pursuit: 45 cm ileriye bakıp oraya gidecek direksiyon açısını hesaplar. Virajda yavaşlar. Şerit kaybolursa durur (KAYIP).",
     "serit.py · gorev.py → SERIT, KAYIP", "ILERI_BAKIS_CM, HIZ_DUZ, HIZ_VIRAJ, SERIT_KAYIP_S", "python3 ana.py --goster: kuşbakışı pencerede kırmızı nokta şeridin ortasında olmalı."),
    ("🚸", "Yaya geçidi", "50", "Geçide en fazla 30 cm kala durmalı, en az 5 sn beklemeli.",
     "Şeridi enine kesen beyaz çubuk deseni. Mesafe kuşbakışından doğrudan cm olarak ölçülür.",
     "60 cm'de yavaşlar, 15 cm kala durur, 5,8 sn bekler, devam eder. Geçtiği geçitte tekrar durmaz.",
     "nesneler.gecit_bul · DUR_GECIT", "GECIT_DURMA_CM, GECIT_BEKLEME_S, GECIT_YAVASLA_CM", "Bant ile geçit çiz. Durduğunda tampon ile geçit arasını cetvelle ölç."),
    ("🚆", "Hemzemin geçit", "50", "Yaya geçidi ile aynı: en fazla 30 cm kala dur, en az 5 sn bekle.",
     "Rayları gösteren boydan boya çizgiler + traversler. Tek bir enine çizgi geçit sayılmaz.",
     "Yaya geçidiyle aynı: 15 cm kala dur, 5,8 sn bekle.", "nesneler.gecit_bul · DUR_GECIT", "GECIT_DURMA_CM, GECIT_BEKLEME_S",
     "Yarışmadaki hemzemin geçit çizimini kopyala, araç durmalı."),
    ("〰️", "Hız tümseği", "50", "Şeritten ve parkurdan çıkmadan geçmeli. Elle yardım = 0 puan. Tümsek 100 × 30 cm, 1 cm yüksek, sarı-siyah.",
     "Yerde, kendi şeridinde sarı renk bandı.", "50 cm kala yavaşlar. Tümseğin üstündeyken direksiyonu düz tutar, 1,5 sn sonra normale döner.",
     "nesneler.tumsek_bul · TUMSEK", "SARI, TUMSEK_YAVASLA_CM, TUMSEK_GECIS_S", "1 cm'lik çıta + sarı-siyah bant ile dene."),
    ("🚗", "Araç sollama", "100", "Sadece \"sollama serbest\" bölgesinde sollamalı. Sollanacak araç turuncu, 20 × 30 × 25 cm.",
     "Turuncu renkli blok ve tabanının yere değdiği noktadan mesafesi. \"Sollama serbest\" tabelası şablonla tanınır.",
     "Tabeladan sonra araç 70 cm kala sola geçer, 1,6 sn yanından gider, sağa döner. Tabela okunamazsa 45 cm'de yine solar (turuncu araç kurala göre zaten serbest bölgede).",
     "nesneler.turuncu_arac · tabela.py · SOLLAMA", "TURUNCU, SOLLAMA_BASLA_CM, SOLLAMA_SOLA_S, SOLLAMA_YANINDA_S, SOLLAMA_SAGA_S",
     "Turuncu kutu koy. Süreleri, araç karşı şeride taşmadan geçecek şekilde ayarla."),
    ("⛔", "Çıkmaz yol", "100", "Çıkmaz yola girmeden sağa dönmeli.",
     "\"Çıkmaz yol\" tabelası + sağ kenar çizgisinin kesildiği yer (kavşak ağzı).",
     "Tabelayı görünce sağ çizgiyi takip etmeye başlar. Sağda yol açılınca 2,2 sn sağa döner, sonra şerit takibine döner.",
     "tabela.py · nesneler.sag_bosluk · KAVSAK_SAG", "KAVSAK_SAG_S, KAVSAK_DIREKSIYON", "T kavşak çiz, tabelayı koy. Araç düz gitmemeli."),
    ("🅿️", "Kırmızı alana park", "100", "Aracın tamamı kırmızı alanın içinde durmalı. 3 alan (kırmızı, mavi, yeşil) her turda farklı sırada.",
     "Yerdeki kırmızı dikdörtgen; ortasının yeri ve uç kenarının mesafesi.",
     "Kırmızı alanın ortasına yönelir, uç kenara 4 cm kala durur. Kenar görünmez olursa kalan mesafeyi hızdan hesaplar. LED yanıp söner: bitti.",
     "nesneler.park_alani · PARK → BITTI", "KIRMIZI_1, KIRMIZI_2, PARK_DURMA_PAYI_CM", "Renklerin yerini değiştirerek 10 kez dene."),
]


def gorevler():
    kart = ""
    for ic, ad, puan, kural, gorme, yapma, kod, ayar, test in GOREV:
        kart += """<article class="task"><div class="lft"><div style="font-size:40px">{ic}</div><h3>{ad}</h3><span class="pts">{p}</span> <span>puan</span>
<p style="margin-top:12px">{kural}</p></div><div class="rgt"><dl>
<dt>Araç nasıl görüyor?</dt><dd>{g}</dd><dt>Ne yapıyor?</dt><dd>{y}</dd><dt>Kod</dt><dd><code>{k}</code></dd>
<dt>Ayarlar</dt><dd><code>{a}</code></dd><dt>Nasıl denenir?</dt><dd>{t}</dd></dl></div></article>""".format(
            ic=ic, ad=e(ad), p=puan, kural=e(kural), g=gorme, y=e(yapma), k=e(kod), a=e(ayar), t=e(test))
    govde = hero("Pistteki görevler", "Her görevde araç ne görüyor, ne yapıyor, hangi kod çalışıyor ve nasıl denenir. Hepsinin kodu hazır.", "5. adım")
    govde += """<section class="band"><div class="wrap">
<div class="box"><h3><span class="ic">★</span>Puan = görev puanları (en fazla 600) + (240 − bitirme süresi)</h3>
<p>Süre puanı sadece parkuru bitirene verilir. Önce bütün görevler, sonra hız. Yaya geçidi, hemzemin geçit, tümsek, sollanacak araç ve park renklerinin yeri her turda değişebilir: kod hiçbir şeyi koordinata göre yapmaz, her şeyi kamerayla görür.</p>
<div class="btns"><a class="btn btn-acc" href="simulasyon.html">Simülasyonda izle</a><a class="btn" href="belgeler/sartname.html">Şartname analizi</a></div></div>
{k}
</div></section>
<section class="band white" id="kurallar"><div class="wrap grid g2">
<div><h2>Kural kontrolü</h2><p>Araç 20 × 30 cm kutuya rahatça sığmalı, yükseklik ≤ 25 cm, teker ≤ 10 cm. Ölçüler fotoğraftan tahmin; şasi gelince cetvelle ölç.</p>
<table class="tbl"><thead><tr><th>Ölçü</th><th>Araç</th><th>Sınır</th><th>Durum</th></tr></thead><tbody>
<tr><td>Genişlik</td><td>≈24–25 cm</td><td>20 cm</td><td class="bad">Aşıyor olabilir</td></tr>
<tr><td>Uzunluk</td><td>≈30 cm</td><td>30 cm</td><td class="mid">Sınırda</td></tr>
<tr><td>Yükseklik</td><td>≈23 cm</td><td>25 cm</td><td class="ok">Uygun</td></tr>
<tr><td>Teker çapı</td><td>≈9,6 cm</td><td>10 cm</td><td class="ok">Uygun</td></tr></tbody></table>
<p class="small" style="margin-top:12px">Kamera dışında sensör yok · Wi-Fi/BT kartı sökülü · QR kod sabit gövdede · başlat butonu var. Genişlik aşarsa: kısa motor, dar teker veya 3B baskı braket.</p></div>
<a href="gorseller/final_rule.png"><img src="site/img/f_rule.jpg" alt="Araç kural kutusunun içinde" loading="lazy" style="border-radius:18px;box-shadow:var(--sh)"></a>
</div><div class="wrap"><nav class="pager"><a href="kod.html"><small>← Önceki</small>Kodlar</a><a class="next" href="simulasyon.html"><small>Sıradaki →</small>Simülasyon</a></nav></div></section>""".format(k=kart)
    sayfa("gorevler.html", "Görevler", "Pistteki 9 görev: kural, algılama, kod, ayar ve test.", govde, "gorevler.html")


# =====================================================================
# Simulasyon
# =====================================================================
def simulasyon():
    govde = hero("Pist simülasyonu", "Araç pistte bir tur atıyor. Üstteki kutuda arabanın o anki <b>durumu</b> yazıyor: bunlar gerçek koddaki (<code>gorev.py</code>) durumların aynısı. Sağda kameranın gördükleri, görev puanları ve süre.", "6. adım")
    govde += """<section class="band dark"><div class="wrap">
<div id="sim"></div>
<div class="legend"><span><i style="background:#ff7a1a"></i>Bizim araç</span><span><i style="background:#38bdf8;opacity:.6"></i>Kameranın gördüğü alan</span>
<span><i style="background:#f97316;border:1px solid #9a3412"></i>Sollanacak turuncu araç</span><span><i style="background:#facc15"></i>Sarı araç (sollama yasak)</span>
<span><i style="background:rgba(239,68,68,.5)"></i>Sollama yasak bölge</span><span><i style="background:rgba(34,197,94,.5)"></i>Sollama serbest bölge</span>
<span><i style="background:#3b82f6"></i>Bölge sınırı</span><span><i style="background:#1e3a8a;border:1px solid #fff"></i>Tabela</span></div>
</div></section>
<section class="band"><div class="wrap grid g2">
<div class="box"><h3><span class="ic">▶</span>Nasıl kullanılır?</h3><ol class="steps"><li><b>Başlat</b>: butona basılmış olur. Araç trafik ışığının yeşil yanmasını bekler.</li><li><b>Hız</b>: 1×, 2×, 4× arasında değişir.</li><li><b>Yeni pist</b>: geçit, tümsek, turuncu araç ve park renkleri yer değiştirir (yarışmada da değişir).</li><li><b>Baştan</b>: aynı pistte yeniden başlar.</li></ol></div>
<div class="box warn"><h3><span class="ic">!</span>Bilmen gerekenler</h3><p>Pistin şekli <b>temsilîdir</b>: şartnamedeki şekle göre çizildi, ölçüler yaklaşık. Yarışma günü nesnelerin yeri değişir. Hızlar, mesafeler ve bekleme süreleri <code>ayarlar.py</code> ile aynı. Gerçek pistte süreleri deneme turunda ayarlayın.</p></div>
</div><div class="wrap"><nav class="pager"><a href="gorevler.html"><small>← Önceki</small>Görevler</a><a class="next" href="sunum.html"><small>Sıradaki →</small>Sunum</a></nav></div></section>"""
    sayfa("simulasyon.html", "Pist simülasyonu", "Otonom aracın pistte bir turu: durum makinesi, görevler, puan ve süre.", govde, "simulasyon.html",
          '<script src="site/sim.js"></script>')


# =====================================================================
# Sunum, gorseller, videolar
# =====================================================================
def sunum():
    sl = "".join('<figure class="slide" id="s%d"><img src="site/slayt/%02d.jpg" alt="Slayt %d" loading="%s" width="1600" height="900"><figcaption><span>Slayt %d / 29</span><a href="#ust">↑ Başa dön</a></figcaption></figure>'
                 % (i, i, i, "eager" if i <= 2 else "lazy", i) for i in range(1, 30))
    govde = hero("Sunum", "Montaj sunumunun 29 slaytı aşağıda tek tek. İndirmek için PowerPoint ya da PDF'e bas.", "Sunum")
    govde += """<section class="band" id="ust"><div class="wrap">
<div class="btns" style="margin:0 0 26px"><a class="btn btn-acc" href="sunum/Otonom_Arac_Montaj_Sunumu.pptx" download>PowerPoint indir (10 MB)</a><a class="btn" href="sunum/Otonom_Arac_Montaj_Sunumu.pdf">PDF aç (3 MB)</a><a class="btn" href="videolar.html">Videolar</a></div>
<div class="player" style="max-width:1100px;margin:0 auto 30px">%s</div>
<p class="small" style="text-align:center;margin-bottom:30px">Sunumun 5. slaytındaki montaj videosu.</p>
<div class="slides">%s</div></div></section>""" % (video("", "site/montaj_720p.mp4", "Montaj videosu", "site/img/poster.jpg"), sl)
    sayfa("sunum.html", "Sunum", "Otonom araç montaj sunumu: 29 slayt, PowerPoint ve PDF.", govde, "sunum.html")


def gorseller():
    def g(liste, sinif=""):
        return '<div class="gal %s">%s</div>' % (sinif, "".join(
            '<a href="%s"><img src="site/img/%s" alt="%s" loading="lazy"><span>%s</span></a>' % (u, i, e(t), e(t)) for u, i, t in liste))
    bitmis = [("gorseller/final_front.png", "f_front.jpg", "Önden"), ("gorseller/final_front2.png", "f_front2.jpg", "Önden 2"),
              ("gorseller/final_rear.png", "f_rear.jpg", "Arkadan"), ("gorseller/final_side.png", "f_side.jpg", "Yandan"),
              ("gorseller/final_top.png", "f_top.jpg", "Üstten"), ("gorseller/final_rule.png", "f_rule.jpg", "Kural kutusu içinde"),
              ("gorseller/final_summary.png", "k_final_summary.jpg", "Özet"), ("gorseller/once_sonra.png", "k_once_sonra.jpg", "Önce / sonra")]
    kartlar = [("gorseller/parca_%s.png" % p["f"], "k_parca_%s.jpg" % p["f"], p["t"]) for p in PARCA]
    foto = [("parca/%s.html" % p["id"], p["img"] + ".jpg", p["t"]) for p in PARCA]
    adimlar = [("adim/%02d.html" % (i + 1), s[1], "Adım %d: %s" % (i + 1, s[0])) for i, s in enumerate(ADIM)]
    govde = hero("Resimler", "Bütün resimler burada. Büyük halini açmak için resme bas.", "Resimler")
    govde += """<section class="band"><div class="wrap">
<h2>Bitmiş araç</h2>{a}
<h2 style="margin-top:44px">Parça kartları</h2>{b}
<h2 style="margin-top:44px">Parça fotoğrafları</h2>{c}
<h2 style="margin-top:44px">Montaj adımları</h2>{d}
</div></section>""".format(a=g(bitmis, "wide"), b=g(kartlar, "tall"), c=g(foto), d=g(adimlar, "wide"))
    sayfa("gorseller.html", "Resimler", "Bitmiş araç görselleri, parça kartları ve montaj resimleri.", govde, "gorseller.html")


def videolar():
    adim = "".join('<div class="card vcard">%s<div class="in"><span class="badge">Adım %d</span><h3>%s</h3></div></div>'
                   % (video("", "site/klip/adim_%02d.mp4" % (i + 1), s[0]), i + 1, e(s[0])) for i, s in enumerate(ADIM))
    parca = "".join('<div class="card vcard">%s<div class="in"><h3>%s</h3><p><a href="parca/%s.html">Parça sayfası →</a></p></div></div>'
                    % (video("", "site/klip/%s.mp4" % parca_klip(p), p["t"]), e(p["t"]), p["id"]) for p in PARCA)
    govde = hero("Videolar", "Montaj videosu, 12 adım videosu ve 14 parça animasyonu. Oynat düğmesine bas.", "Videolar")
    govde += """<section class="band dark"><div class="wrap"><h2>Montaj videosu (68 sn)</h2>
<div class="player">%s</div><p class="small" style="margin-top:12px;color:#9fb0c9">İndir: <a style="color:#ffb27a" href="gorseller/otonom_arac_montaj.mp4" download>1080p (26 MB)</a> · <a style="color:#ffb27a" href="site/montaj_720p.mp4" download>720p (6 MB)</a></p></div></section>
<section class="band"><div class="wrap"><h2>Montaj adımları</h2><div class="grid g3">%s</div>
<h2 style="margin-top:44px">Parça animasyonları</h2><div class="grid g3">%s</div></div></section>""" % (
        video("", "site/montaj_720p.mp4", "Montaj", "site/img/poster.jpg"), adim, parca)
    sayfa("videolar.html", "Videolar", "Montaj videosu, adım videoları ve parça animasyonları.", govde, "videolar.html")


# =====================================================================
# Urunler, indir, asistan
# =====================================================================
def urunler():
    U = VERI["urunler"]

    def sat(p):
        return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (e(p["link"]), e(p["satici"])) if p.get("link", "").startswith("https://") else e(p.get("satici", ""))
    al = "".join("<tr><td><b>%s</b>%s</td><td class='n'>%s</td><td>%s</td><td>%s</td></tr>" % (
        e(p["ad"]), ("<br><span class='small'>%s</span>" % e(p["detay"])) if p.get("detay") else "", e(p["adet"]), sat(p), e(p["gorev"])) for p in U["alinan"])
    tk = "".join("<tr><td>%s</td><td class='n'>%s</td><td>%s</td></tr>" % (e(p["ad"]), e(p["adet"]), e(p["not"])) for p in U["takimda"])
    ia = "".join("<tr><td>%s<br><span class='small'>%s</span></td><td class='n'>%s</td><td>%s</td></tr>" % (e(p["ad"]), sat(p), e(p["adet"]), e(p["not"])) for p in U["iade"])
    tu = "".join("<tr><td>%s</td><td class='n'>%s</td></tr>" % (e(k), e(v)) for k, v in U.get("tutar", [])) + \
        "".join("<tr class='sum'><td>%s</td><td class='n'>%s</td></tr>" % (e(k), e(v)) for k, v in U.get("toplam", []))
    ist = "".join("<tr><td><b>%s</b></td><td>%s</td></tr>" % (e(k), e(v)) for k, v in U.get("istege", []))
    kodmap = {
        "sasi": ("Yazılım yok (mekanik)", "ayarlar.py: AKS_MESAFESI_CM, MAKS_DIREKSIYON_DERECE (şasiyi ölçüp yaz)"),
        "jetson": ("JetPack 7.2.1 (Ubuntu), Python 3, OpenCV", "kod/jetson/ klasörünün tamamı: ana.py, gorev.py, serit.py, nesneler.py, tabela.py"),
        "ssd": ("JetPack bu diske kurulur (Jetson ISO, USB bellek)", "—"),
        "kamera": ("Sürücü gerekmez (USB/UVC), v4l-utils", "kamera.py, kusbakisi.py, kalibrasyon.py, renk_ayar.py"),
        "motor": ("—", "pico/main.py: motor(), sur(); ters dönerse SOL_MOTOR_TERS / SAG_MOTOR_TERS"),
        "servo": ("—", "pico/main.py: servo_us(); ortası SERVO_ORTA_US"),
        "pico": ("MicroPython (.uf2), Thonny", "pico/main.py (Pico'ya main.py adıyla kaydedilir)"),
        "vnh": ("—", "pico/main.py: SURUCU = VNH5019 / BTS7960; GP2–GP8, 20 kHz PWM"),
        "batarya": ("—", "—"),
        "ubec": ("—", "—"),
        "guvenlik": ("—", "pico/main.py: 200 ms komut gelmezse motorları durdurur"),
        "baslat": ("—", "pico/main.py: buton GP16, LED GP17 · gorev.py: BEKLE_BUTON"),
        "seviye": ("—", "—"),
        "kablolar": ("—", "Pin planı: Kablolama sayfası"),
    }
    pt = "".join("<tr><td><a href='parca/%s.html' style='display:flex;gap:10px;align-items:center;font-weight:700'><img src='site/img/%s.jpg' alt='' loading='lazy' style='width:56px;height:56px;object-fit:cover;border-radius:10px;flex:none'>%s</a></td><td>%s</td><td>%s</td><td>%s</td><td><code>%s</code></td></tr>" % (
        p["id"], p["img"], e(p["t"]), e(p["adet"]), e(p["adim"]), e(kodmap.get(p["id"], ("—", "—"))[0]), e(kodmap.get(p["id"], ("—", "—"))[1])) for p in PARCA)
    govde = hero("Malzeme listesi", "Aracın 14 parçası, her parçada hangi yazılım ve kod çalışıyor, alınan ürünler ve fiyatlar. <b>Zorunlu eksik yok.</b> 1. araçta Pololu VNH5019, 2. araçta iki BTS7960 var. Bilinen kalemler ≈104.100 TL, şasi dahil ≈140.100 TL.", "Malzeme")
    govde += """<section class="band"><div class="wrap">
<h2>Parçalar, montaj adımı ve kodu</h2><p class="lead">Parça adına basınca nasıl takıldığını görürsün.</p>
<div class="scroll"><table class="tbl"><thead><tr><th>Parça</th><th>Adet</th><th>Montaj</th><th>Yazılım</th><th>Kod</th></tr></thead><tbody>{pt}</tbody></table></div>
<h2 style="margin-top:44px">Alınan ürünler</h2>
<div class="scroll"><table class="tbl"><thead><tr><th>Ürün</th><th>Adet</th><th>Satıcı</th><th>Ne işe yarar</th></tr></thead><tbody>{al}</tbody></table></div>
<div class="grid g2" style="margin-top:28px">
<div><h3>Takımda olanlar</h3><table class="tbl"><thead><tr><th>Ürün</th><th>Adet</th><th>Not</th></tr></thead><tbody>{tk}</tbody></table></div>
<div><h3>İptal / iade edilecekler</h3><table class="tbl"><thead><tr><th>Ürün</th><th>Adet</th><th>Neden</th></tr></thead><tbody>{ia}</tbody></table></div></div>
<div class="grid g2" style="margin-top:28px">
<div><h3>Tahmini tutar</h3><table class="tbl"><thead><tr><th>Kalem</th><th>TL</th></tr></thead><tbody>{tu}</tbody></table>
<p class="small" style="margin-top:8px">Jetson ve batarya fiyatları satıcı sayfalarından; diğerleri tahmini (±%10). "Faturadan" yazanlar toplama dahil değil. Kargo hariç.</p></div>
<div><h3>İsteğe bağlı</h3><table class="tbl"><tbody>{ist}</tbody></table></div></div>
<p style="margin-top:20px"><a href="belgeler/linkler.html">Ürün linkleri ve sipariş durumu →</a></p>
<div class="btns"><a class="btn btn-acc" href="Otonom_Arac_Malzeme_Listesi.docx" download>Malzeme listesi (Word)</a><a class="btn" href="Alinan_Urunler_Son_Hali.docx" download>Alınan ürünler (Word)</a><a class="btn" href="belgeler/malzeme.html">Malzeme listesi (sayfa)</a></div>
</div></section>""".format(pt=pt, al=al, tk=tk, ia=ia, tu=tu, ist=ist)
    sayfa("urunler.html", "Malzeme listesi", "Otonom araç için alınan ürünler, adetler, satıcılar ve tutar.", govde, "urunler.html")


def indir(kod_boy):
    gruplar = []
    for f in VERI["dosyalar"]:
        if f["grup"] not in gruplar:
            gruplar.append(f["grup"])
    h = ""
    for g in gruplar:
        h += "<h3>%s</h3><ul class='files'>%s</ul>" % (e(g), "".join(
            "<li><a href='%s' download><span>%s<br><small>%s</small></span><small class='sz'>%s</small></a></li>" % (e(f["yol"]), e(f["ad"]), e(f["not"]), e(f["boy"]))
            for f in VERI["dosyalar"] if f["grup"] == g))
    govde = hero("İndir", "Dosyanın adına bas, iner. Hepsi tek seferde: <a style='color:#ffb27a' href='%s/archive/refs/heads/%s.zip'>bütün siteyi ZIP indir</a>." % (REPO, DAL), "İndir")
    govde += """<section class="band"><div class="wrap">
<h3>Kodlar</h3><ul class="files"><li><a href="kod.zip" download><span>Arabanın bütün kodları<br><small>ZIP · Jetson + Pico + testler + kurulum rehberi</small></span><small class="sz">{kb} KB</small></a></li>
<li><a href="Jetson_Yazilim_Kurulumu.pdf" download><span>Jetson yazılım kurulumu (PDF)<br><small>sırayla bütün komutlar, hata ve çözüm tablosu</small></span><small class="sz">PDF</small></a></li>
<li><a href="Jetson_Yazilim_Kurulumu.docx" download><span>Jetson yazılım kurulumu (Word)<br><small>aynı belge, düzenlenebilir</small></span><small class="sz">DOCX</small></a></li>
<li><a href="kod/pico/main.py" download><span>Pico programı (main.py)<br><small>Thonny ile Pico'ya kaydet</small></span><small class="sz">PY</small></a></li></ul>
{h}
<h3>Belgeler (sayfa olarak)</h3><ul class="files">
<li><a href="belgeler/son-durum.html"><span>Son durum<br><small>alınanlar, kablolama, montaj</small></span></a></li>
<li><a href="belgeler/sartname.html"><span>Şartname analizi ve strateji<br><small>puanlar, pist, kurallar</small></span></a></li>
<li><a href="belgeler/linkler.html"><span>Ürün linkleri<br><small>sipariş durumu</small></span></a></li>
<li><a href="belgeler/malzeme.html"><span>Malzeme listesi<br><small>ilk plan</small></span></a></li>
<li><a href="belgeler/yazilim-gorevler.html"><span>Yazılım, kodlar ve görevler<br><small>kurulum, dosyalar, görevler, simülasyon</small></span></a></li></ul>
</div></section>""".format(kb=kod_boy // 1024, h=h)
    sayfa("indir.html", "İndir", "Word, PowerPoint, PDF, video, görsel ve kod dosyaları.", govde, "indir.html")


def asistan():
    govde = hero("Asistan", "<b>Hızlı</b>: site bilgisinden anında cevap verir, ücretsiz. <b>Claude</b>: Claude cevap verir; kendi Claude hesabınla aç ya da aşağıya API anahtarı gir.", "Soru sor")
    govde += """<section class="band"><div class="wrap" style="max-width:900px">
<div class="chat">
 <div class="chat-head"><div class="mode" role="group" aria-label="Cevap veren"><button id="mFast" aria-pressed="true">Hızlı</button><button id="mClaude" aria-pressed="false">Claude</button></div>
 <button class="btn ghost" id="reset" style="min-height:40px;padding:6px 12px;font-size:14px">Yeni sohbet</button></div>
 <div class="log" id="log" aria-live="polite"><div class="msg bot"><div class="who">Asistan</div><p>Merhaba. Araç, montaj, kablolama, kod, görevler, kurallar ya da alınan ürünlerle ilgili sorunu yaz.</p><div class="sugg" id="sugg"></div></div></div>
 <form class="ask" id="ask"><label for="q" class="skip">Soru</label><textarea id="q" rows="1" placeholder="Sorunu yaz… (ör. Jetson'u ne besliyor?)"></textarea><button class="btn" type="submit">Sor</button></form>
</div>
<details class="set" id="set"><summary>Claude ayarları</summary>
 <p><b>1) Claude hesabınla (ek ücret yok):</b> <a id="artLink" href="#" target="_blank" rel="noopener">Claude asistanını aç</a>. Sorunu orada yaz; aynı proje bilgisiyle Claude cevaplar.</p>
 <p><b>2) Bu sitede Claude (API anahtarı):</b> Anthropic Console'dan alınan anahtar. Kullandıkça ücretlidir.</p>
 <div class="f"><input id="key" type="password" autocomplete="off" placeholder="sk-ant-…" aria-label="API anahtarı">
 <select id="model" aria-label="Model"><option value="claude-opus-5-5">Claude Opus 5.5 (en iyi)</option><option value="claude-haiku-5-5">Claude Haiku 5.5 (en ucuz)</option></select></div>
 <div class="cta" style="margin:0 0 10px"><button class="btn dark" id="save" type="button">Kaydet</button><button class="btn ghost" id="del" type="button">Anahtarı sil</button></div>
 <p class="small">Anahtar sadece bu tarayıcıda saklanır, siteye yüklenmez. Ortak bilgisayarda kaydetme. Yaklaşık maliyet: Opus 5.5 ile soru başına birkaç kuruş, Haiku 5.5 ile çok daha az.</p>
 <p class="small" id="keyState"></p></details>
</div></section>"""
    harita = {"guc": "baglanti.html#guc", "pin": "baglanti.html#pin", "test": "baglanti.html#test", "kurallar": "gorevler.html#kurallar",
              "montaj": "montaj.html", "parcalar": "parcalar.html", "urunler": "urunler.html", "indir": "indir.html",
              "video": "videolar.html", "videolar": "videolar.html", "sunum": "sunum.html", "galeri": "gorseller.html",
              "gorseller": "gorseller.html", "kod": "kod.html", "yazilim": "yazilim.html", "gorevler": "gorevler.html",
              "simulasyon": "simulasyon.html", "asistan": "asistan.html"}
    betik = """<script src="site/bilgi.js"></script>
<script>var HARITA=%s;document.addEventListener('click',function(ev){var a=ev.target.closest('a[href^="#"]');if(!a)return;var k=a.getAttribute('href').slice(1);if(HARITA[k]){ev.preventDefault();location.href=HARITA[k];}});</script>
<script type="module" src="site/asistan.js"></script>""" % json.dumps(harita)
    sayfa("asistan.html", "Asistan", "Otonom araçla ilgili soru sor.", govde, "asistan.html", betik)


def main():
    import kilavuz
    open(os.path.join(DOCS, "site", "kilavuz.css"), "w", encoding="utf-8").write(kilavuz.CSS)
    kilavuz.yap(sayfa, hero, DOCS)
    ana_sayfa()
    parcalar()
    montaj()
    baglanti()
    yazilim()
    kodlar()
    gorevler()
    simulasyon()
    sunum()
    gorseller()
    videolar()
    urunler()
    indir(os.path.getsize(os.path.join(DOCS, "kod.zip")))
    asistan()
    print("Site yazildi:", len(PARCA), "parca,", len(ADIM), "adim sayfasi")


if __name__ == "__main__":
    main()
