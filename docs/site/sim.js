/* Pist simulasyonu: arabanin gercek kodundaki durum makinesi (kod/jetson/gorev.py) ile ayni
   durum adlari ve ayni sayilar. Pist yerlesimi TEMSILIDIR: yarismada nesnelerin yeri degisir. */
(function () {
  "use strict";
  var el = document.getElementById("sim");
  if (!el) return;

  // ---- Arabanin ayarlari (kod/jetson/ayarlar.py ile ayni) ----
  var A = {
    HIZ_DUZ: 60, HIZ_VIRAJ: 40, HIZ_YAVAS: 30, HIZ_CM_S_YUZDE: 1.6,
    GECIT_DURMA_CM: 15, GECIT_BEKLEME_S: 5.8, GECIT_YAVASLA_CM: 60, GECIT_GECIS_S: 2.0,
    TUMSEK_YAVASLA_CM: 50, TUMSEK_GECIS_S: 1.5,
    SOLLAMA_BASLA_CM: 70, SOLLAMA_SOLA_S: 1.0, SOLLAMA_YANINDA_S: 1.6, SOLLAMA_SAGA_S: 1.0,
    KAVSAK_SAG_S: 2.2, PARK_DURMA_PAYI_CM: 4, YESIL_ONAY_KARE: 3,
    AKS: 0.205, MAKS_DIR: 28
  };
  var BOY = 0.28, EN = 0.18;           // arac 28 x 18 cm (kural: 20 x 30 kutuya sigmali)
  var GORUS = 1.0;                      // kamera tamponun 3..103 cm onunu gorur

  var ACIKLAMA = {
    BEKLE_BUTON: "Butona basılmasını bekliyor",
    BEKLE_ISIK: "Trafik ışığının yeşil yanmasını bekliyor",
    SERIT: "Şeridi takip ediyor, görevleri kolluyor",
    DUR_GECIT: "Geçidin önünde durdu, 5,8 sn bekliyor",
    TUMSEK: "Tümsekte yavaşladı, direksiyon düz",
    SOLLAMA: "Turuncu aracı soldan geçiyor",
    KAVSAK_SAG: "Çıkmaz yol: sağa dönüyor",
    PARK: "Kırmızı park alanına giriyor",
    KAYIP: "Şerit kayboldu: durdu",
    BITTI: "Park tamam, parkur bitti"
  };

  // ---------------- Pist geometrisi (metre) ----------------
  var ADIM = 0.01, P = [];
  function yolYap() {
    var x = 0.5, y = 0.8, h = 0;
    function duz(l) { var n = Math.round(l / ADIM); for (var i = 0; i < n; i++) { P.push({ x: x, y: y, h: h, k: 0 }); x += Math.cos(h) * ADIM; y += Math.sin(h) * ADIM; } }
    function yay(r, a) {
      var n = Math.round(Math.abs(a) * r / ADIM), dh = a / n;
      for (var i = 0; i < n; i++) { P.push({ x: x, y: y, h: h, k: (a > 0 ? 1 : -1) / r }); var hm = h + dh / 2; x += Math.cos(hm) * r * Math.abs(dh); y += Math.sin(hm) * r * Math.abs(dh); h += dh; }
    }
    duz(7.9); yay(0.8, Math.PI / 2); duz(2.8); yay(0.8, Math.PI / 2); duz(6.3);
    var kavsak = P.length * ADIM;
    yay(0.5, Math.PI / 2); duz(0.5); yay(0.5, Math.PI / 2);
    var donusBitti = P.length * ADIM;
    duz(5.2); yay(0.75, -Math.PI); duz(4.7);
    var seritSonu = P.length * ADIM;
    duz(0.9); P.push({ x: x, y: y, h: h, k: 0 });
    return { kavsak: kavsak, donusBitti: donusBitti, seritSonu: seritSonu };
  }
  var G = yolYap();
  var UZUNLUK = (P.length - 1) * ADIM;
  function nokta(s, lat) {
    var i = Math.max(0, Math.min(P.length - 1, Math.round(s / ADIM))), p = P[i];
    lat = lat || 0;
    return { x: p.x - Math.sin(p.h) * lat, y: p.y + Math.cos(p.h) * lat, h: p.h, k: p.k };
  }

  // ---------------- Pist nesneleri (rastgele yerlesim) ----------------
  function r(a, b) { return a + Math.random() * (b - a); }
  var N;
  function pistKur(rastgele) {
    var renk = ["kirmizi", "mavi", "yesil"];
    if (rastgele) renk.sort(function () { return Math.random() - 0.5; });
    else renk = ["mavi", "kirmizi", "yesil"];
    var f = rastgele ? r : function (a, b) { return (a + b) / 2; };
    var sar1 = f(3.0, 3.8), yaya = f(5.6, 6.6), tum = f(10.0, 11.0), hem = f(13.8, 14.6), sar2 = f(15.3, 15.8), tur = f(17.5, 17.9);
    N = {
      isik: 1.3,
      yasak: [[2.3, 4.7], [14.95, 16.5]],
      serbest: [16.6, 19.0],
      sari: [sar1, sar2],
      gecit: [{ tur: "yaya", s: yaya, bitti: false }, { tur: "hemzemin", s: hem, bitti: false }],
      tumsek: tum,
      turuncu: tur,
      tabela: [
        { ad: "yaya", s: yaya, yazi: "YAYA" }, { ad: "tumsek", s: tum, yazi: "TÜMSEK" },
        { ad: "hemzemin", s: hem, yazi: "TREN" }, { ad: "sollama_serbest", s: 16.6, yazi: "SOLLA" },
        { ad: "cikmaz_yol", s: G.kavsak - 0.55, yazi: "ÇIKMAZ" }, { ad: "park", s: G.seritSonu - 1.2, yazi: "P" }
      ],
      park: { renk: renk, s1: G.seritSonu + 0.3, s2: G.seritSonu + 0.7 }
    };
  }

  // ---------------- Arayuz ----------------
  el.innerHTML =
    '<div class="sim-ust">' +
    '<button class="btn btn-acc" data-k="basla">▶ Başlat</button>' +
    '<button class="btn" data-k="dur">⏸ Duraklat</button>' +
    '<button class="btn" data-k="hiz">Hız: 1×</button>' +
    '<button class="btn" data-k="yeni">🔀 Yeni pist</button>' +
    '<button class="btn" data-k="bas">↺ Baştan</button></div>' +
    '<div class="sim-gov"><div class="sim-tuval"><canvas></canvas>' +
    '<div class="sim-durum"><span class="sim-ad"></span><span class="sim-acik"></span></div></div>' +
    '<aside class="sim-panel">' +
    '<div class="sim-sayac"><div><b class="sim-sure">0,0</b><span>saniye</span></div><div><b class="sim-puan">0</b><span>puan</span></div></div>' +
    '<h4>Kamera ne görüyor?</h4><pre class="sim-algi"></pre>' +
    '<h4>Görevler</h4><ul class="sim-gorev"></ul>' +
    '<h4>Olaylar</h4><ol class="sim-olay"></ol></aside></div>';
  var tuval = el.querySelector("canvas"), c = tuval.getContext("2d");
  var $ = function (s) { return el.querySelector(s); };

  var GOREVLER = [
    ["buton", "Buton ile başlatma", 50], ["isik", "Trafik ışığı", 50], ["yaya", "Yaya geçidi", 50],
    ["hemzemin", "Hemzemin geçit", 50], ["tumsek", "Hız tümseği", 50], ["sollama", "Araç sollama", 100],
    ["cikmaz", "Çıkmaz yol (sağa dön)", 100], ["park", "Kırmızı alana park", 100], ["bolge", "Bölge tamamlama", 50]
  ];

  // ---------------- Durum ----------------
  var S, oynuyor = false, carpan = 1;
  function sifirla() {
    S = {
      t: 0, s: 0.2, lat: 0.25, v: 0, hedefHiz: 0, durum: "BEKLE_BUTON", alt: "", giris: 0,
      isik: "kirmizi", yesilAn: null, kalkis: null, yesil_sayac: 0, gecit_yoksay: -1, tumsek_yoksay: -1,
      kavsak_bekle: false, park_bekle: false, sollama_izin: false, sollama_yapildi: false,
      latBas: 0.25, latHedef: 0.25, tabelaSay: {}, olay: [], puan: {}, bitis: null, buton: false,
      durmaMesafe: null, bekleBas: null, ihlal: false, algi: {}
    };
    var ol = $(".sim-olay"); ol.innerHTML = "";
    ciz(); panel();
  }
  function olay(m) {
    S.olay.push(m);
    var li = document.createElement("li");
    li.innerHTML = "<b>" + (S.kalkis !== null ? (S.t - S.kalkis).toFixed(1).replace(".", ",") : "0,0") + " sn</b> " + m;
    var ol = $(".sim-olay"); ol.insertBefore(li, ol.firstChild);
  }
  function gec(yeni, alt) {
    olay(S.durum + " → <b>" + yeni + "</b>" + (alt ? " (" + alt + ")" : ""));
    S.durum = yeni; S.alt = alt || ""; S.giris = S.t;
  }
  function puanVer(k, not) { if (!S.puan[k]) { S.puan[k] = true; if (not) olay("✓ " + not); } }

  // ---------------- Algi: kamera bu anda ne gorur? ----------------
  function on() { return S.s + BOY / 2; }           // tamponun yol uzerindeki yeri
  function algila() {
    var a = {}, o = on();
    if (S.durum === "BEKLE_BUTON" || S.durum === "BEKLE_ISIK") a.isik = S.isik;
    N.gecit.forEach(function (g) {
      var d = g.s - o;
      if (d > 0.03 && d < GORUS && !a.gecit) a.gecit = [g.tur, d * 100];
    });
    var dt = N.tumsek - o;
    if (dt + 0.3 > 0.03 && dt < GORUS) a.tumsek = Math.max(3, dt * 100);
    var du = N.turuncu - 0.15 - o;
    if (du > 0 && du < GORUS + 0.2) a.turuncu = [(0.25 - S.lat) * 100, du * 100];
    N.tabela.forEach(function (t) { var d = t.s - o; if (d > 0.15 && d < GORUS) a.tabela_ham = t.ad; });
    if (S.kavsak_bekle && G.kavsak - o < 0.3 && G.kavsak - o > -0.5) a.sag_bosluk = true;
    var dp = N.park.s1 - o;
    if (dp < GORUS) {
      var uzak = N.park.s2 - o;
      a.park = { yakin: Math.max(0, dp * 100), uzak: uzak * 100, uzak_gorunur: uzak > 0.03 };
    }
    // tabela onayi: art arda 3 karede gorulunce
    var ad = a.tabela_ham;
    for (var k in S.tabelaSay) if (k !== ad) S.tabelaSay[k] = 0;
    if (ad) { S.tabelaSay[ad] = (S.tabelaSay[ad] || 0) + 1; if (S.tabelaSay[ad] === 3) a.tabela = ad; }
    return a;
  }

  function viraj(sOn) {
    var kmax = 0;
    for (var d = 0; d <= 0.45; d += 0.05) kmax = Math.max(kmax, Math.abs(nokta(sOn + d).k));
    var aci = Math.atan(A.AKS * kmax) * 180 / Math.PI;
    var dir = Math.min(100, aci / A.MAKS_DIR * 100);
    var k = Math.min(1, dir / 70);
    return A.HIZ_DUZ - (A.HIZ_DUZ - A.HIZ_VIRAJ) * k;
  }
  function yumusak(a, b, x) { x = Math.max(0, Math.min(1, x)); return a + (b - a) * (1 - Math.cos(Math.PI * x)) / 2; }

  // ---------------- Durum makinesi (gorev.py'nin aynisi) ----------------
  function adim(a) {
    var t = S.t, d = S.durum, hiz = 0;
    if (a.tabela === "cikmaz_yol" && !S.kavsak_bekle) { S.kavsak_bekle = true; olay("tabela: çıkmaz yol → ilk sağ açılışta dön"); }
    if (a.tabela === "sollama_serbest" && !S.sollama_izin) { S.sollama_izin = true; olay("tabela: sollama serbest"); }
    if (a.tabela === "park" && !S.park_bekle) { S.park_bekle = true; olay("tabela: park"); }
    if (a.tabela === "yaya" || a.tabela === "hemzemin" || a.tabela === "tumsek") olay("tabela: " + a.tabela);

    if (d === "BEKLE_BUTON") { if (S.buton) { S.buton = false; puanVer("buton", "Buton görevi"); gec("BEKLE_ISIK"); } return 0; }
    if (d === "BEKLE_ISIK") {
      S.yesil_sayac = a.isik === "yesil" ? S.yesil_sayac + 1 : 0;
      if (S.yesil_sayac >= A.YESIL_ONAY_KARE) {
        gec("SERIT"); S.kalkis = S.t;
        if (S.t - S.yesilAn <= 3) puanVer("isik", "Yeşilde " + (S.t - S.yesilAn).toFixed(2).replace(".", ",") + " sn içinde kalktı");
      }
      return 0;
    }
    if (d === "BITTI") return 0;
    if (d === "DUR_GECIT") {
      if (t - S.giris >= A.GECIT_BEKLEME_S) {
        var g = S.durGecit;
        if (S.durmaMesafe <= 30) puanVer(g.tur, (g.tur === "yaya" ? "Yaya geçidi" : "Hemzemin geçit") + ": " + Math.round(S.durmaMesafe) + " cm önünde " + (t - S.giris).toFixed(1).replace(".", ",") + " sn durdu");
        g.bitti = true; S.gecit_yoksay = t + A.GECIT_GECIS_S; gec("SERIT");
      }
      return 0;
    }
    if (d === "TUMSEK") {
      if (S.alt === "yaklas") { if (a.tumsek === undefined) { S.alt = "ustunde"; S.giris = t; } return Math.min(A.HIZ_YAVAS, viraj(on())); }
      if (t - S.giris >= A.TUMSEK_GECIS_S) { puanVer("tumsek", "Tümsekten şeritten çıkmadan geçti"); S.tumsek_yoksay = t + 1; gec("SERIT"); }
      return A.HIZ_YAVAS;
    }
    if (d === "SOLLAMA") {
      var ge = t - S.giris;
      if (S.alt === "sola") { S.lat = yumusak(0.25, -0.25, ge / A.SOLLAMA_SOLA_S); if (ge >= A.SOLLAMA_SOLA_S) { S.alt = "yaninda"; S.giris = t; olay("sollama: sol şeritteyim"); } return A.HIZ_YAVAS + 10; }
      if (S.alt === "yaninda") { S.lat = -0.25; if (ge >= A.SOLLAMA_YANINDA_S) { S.alt = "saga"; S.giris = t; olay("sollama: sağa dönüyorum"); } return A.HIZ_YAVAS + 10; }
      S.lat = yumusak(-0.25, 0.25, ge / A.SOLLAMA_SAGA_S);
      if (ge >= A.SOLLAMA_SAGA_S) { S.lat = 0.25; S.sollama_yapildi = true; puanVer("sollama", "Sollama serbest bölgede sollandı"); gec("SERIT"); }
      return A.HIZ_YAVAS + 10;
    }
    if (d === "KAVSAK_SAG") {
      if (t - S.giris >= A.KAVSAK_SAG_S && S.s > G.donusBitti - 0.2) { S.kavsak_bekle = false; puanVer("cikmaz", "Çıkmaz yola girmeden sağa döndü"); gec("SERIT"); }
      return A.HIZ_YAVAS;
    }
    if (d === "PARK") return park(a);

    // ---- SERIT ----
    hiz = viraj(on());
    if (a.gecit && t > S.gecit_yoksay) {
      if (a.gecit[1] <= A.GECIT_DURMA_CM) {
        S.durGecit = N.gecit.filter(function (g) { return g.tur === a.gecit[0]; })[0];
        gec("DUR_GECIT", a.gecit[0]); S.durmaBekle = true; return 0;
      }
      if (a.gecit[1] <= A.GECIT_YAVASLA_CM) hiz = Math.min(hiz, A.HIZ_YAVAS);
    }
    if (a.tumsek !== undefined && t > S.tumsek_yoksay && a.tumsek <= A.TUMSEK_YAVASLA_CM) { gec("TUMSEK", "yaklas"); return A.HIZ_YAVAS; }
    if (a.turuncu && !S.sollama_yapildi) {
      var sinir = S.sollama_izin ? A.SOLLAMA_BASLA_CM : 45;
      if (Math.abs(a.turuncu[0]) < 25 && a.turuncu[1] <= sinir) { gec("SOLLAMA", "sola"); return A.HIZ_YAVAS + 10; }
      if (a.turuncu[1] <= A.SOLLAMA_BASLA_CM + 40) hiz = Math.min(hiz, A.HIZ_YAVAS + 10);
    }
    if (S.kavsak_bekle) { hiz = Math.min(hiz, A.HIZ_YAVAS + 10); if (a.sag_bosluk) { gec("KAVSAK_SAG"); return A.HIZ_YAVAS; } }
    if (a.park && (S.park_bekle || a.park.yakin < 60)) { gec("PARK", "yaklas"); return park(a); }
    return hiz;
  }
  function park(a) {
    var i = N.park.renk.indexOf("kirmizi"), hedefLat = (1 - i) * 0.32; // yol saga bakarken sag +
    var p = a.park;
    if (p) {
      var kalan = Math.max(0.05, (N.park.s1 + 0.2) - S.s);
      S.lat += (hedefLat - S.lat) * Math.min(1, (1 / 60) * 1.8 / kalan * 1.2);
      if (p.uzak <= A.PARK_DURMA_PAYI_CM) {
        S.lat = hedefLat; S.v = 0;
        var ic = S.s - BOY / 2 >= N.park.s1 && Math.abs(S.lat - hedefLat) < 0.04;
        if (ic) puanVer("park", "Aracın tamamı kırmızı alanın içinde");
        gec("BITTI"); S.bitis = S.t;
        if (!S.ihlal) puanVer("bolge", "Parkurdan çıkmadan, yasak bölgede şerit ihlali yapmadan bitirdi");
        return 0;
      }
    }
    return A.HIZ_YAVAS;
  }

  // ---------------- Fizik adimi ----------------
  var DT = 1 / 60;
  function ilerle() {
    S.t += DT;
    if (S.durum === "BEKLE_ISIK" && S.isik === "kirmizi" && S.t >= S.yesilPlan) { S.isik = "yesil"; S.yesilAn = S.t; olay("trafik ışığı <b style='color:#22c55e'>YEŞİL</b>"); }
    var a = algila();
    S.algi = a;
    var hedef = adim(a);
    if (S.durum === "DUR_GECIT" && S.durmaBekle && S.v < 0.001) { S.durmaBekle = false; S.durmaMesafe = (S.durGecit.s - on()) * 100; olay("geçide " + Math.round(S.durmaMesafe) + " cm kala durdu"); }
    var vh = hedef * A.HIZ_CM_S_YUZDE / 100;
    var ivme = vh > S.v ? 1.2 : 3.0;
    if (Math.abs(vh - S.v) < ivme * DT) S.v = vh; else S.v += (vh > S.v ? 1 : -1) * ivme * DT;
    S.s = Math.min(UZUNLUK - BOY, S.s + S.v * DT);
    // yasak bolgede sol serite gecmek ihlal
    N.yasak.forEach(function (z) { if (S.s > z[0] && S.s < z[1] && S.lat < 0) S.ihlal = true; });
  }

  // ---------------- Cizim ----------------
  var olcek = 80, ox = 0, oy = 0, dpr = 1;
  function boyut() {
    dpr = window.devicePixelRatio || 1;
    var w = tuval.parentNode.clientWidth;
    olcek = w / 10.3; var h = 6.3 * olcek;
    tuval.width = Math.round(w * dpr); tuval.height = Math.round(h * dpr);
    tuval.style.width = w + "px"; tuval.style.height = h + "px";
    ox = 0.15 * olcek; oy = 0.15 * olcek;
    ciz();
  }
  function X(x) { return ox + x * olcek; }
  function Y(y) { return oy + y * olcek; }
  function yolCiz(s1, s2, lat) {
    c.beginPath();
    for (var s = s1; s <= s2 + 1e-9; s += 0.05) { var p = nokta(Math.min(s, s2), lat); if (s === s1) c.moveTo(X(p.x), Y(p.y)); else c.lineTo(X(p.x), Y(p.y)); }
  }
  function kutu(s, lat, uz, gen, renk, kenar) { // yola hizali dikdortgen (uz: yol boyunca)
    var p = nokta(s, lat);
    c.save(); c.translate(X(p.x), Y(p.y)); c.rotate(p.h);
    c.fillStyle = renk; c.fillRect(-uz / 2 * olcek, -gen / 2 * olcek, uz * olcek, gen * olcek);
    if (kenar) { c.strokeStyle = kenar; c.lineWidth = 1.5; c.strokeRect(-uz / 2 * olcek, -gen / 2 * olcek, uz * olcek, gen * olcek); }
    c.restore();
  }
  function yazi(m, x, y, renk, boy, hiza) { c.fillStyle = renk; c.font = "600 " + boy + "px system-ui,sans-serif"; c.textAlign = hiza || "center"; c.fillText(m, x, y); }

  function ciz() {
    if (!N) return;
    c.setTransform(dpr, 0, 0, dpr, 0, 0);
    var W = tuval.width / dpr, H = tuval.height / dpr;
    c.fillStyle = "#0e1726"; c.fillRect(0, 0, W, H);
    c.strokeStyle = "rgba(255,255,255,.05)"; c.lineWidth = 1;
    for (var gx = 0; gx <= 10; gx++) { c.beginPath(); c.moveTo(X(gx), Y(0)); c.lineTo(X(gx), Y(6)); c.stroke(); }
    for (var gy = 0; gy <= 6; gy++) { c.beginPath(); c.moveTo(X(0), Y(gy)); c.lineTo(X(10), Y(gy)); c.stroke(); }
    c.strokeStyle = "rgba(255,255,255,.25)"; c.strokeRect(X(0), Y(0), 10 * olcek, 6 * olcek);
    yazi("10 m × 6 m pist (temsilî yerleşim)", X(5), Y(6) + 0.11 * olcek, "rgba(255,255,255,.45)", Math.max(10, olcek * 0.13));

    // yol: once beyaz kenar, sonra asfalt
    var parcalar = [function () { yolCiz(0, G.seritSonu); }, function () { var p = nokta(G.kavsak); c.beginPath(); c.moveTo(X(p.x), Y(p.y)); c.lineTo(X(0.6), Y(p.y)); }];
    c.lineCap = "butt"; c.lineJoin = "round";
    parcalar.forEach(function (f) { f(); c.strokeStyle = "#e8edf5"; c.lineWidth = 1.0 * olcek; c.stroke(); });
    parcalar.forEach(function (f) { f(); c.strokeStyle = "#2a3242"; c.lineWidth = 0.92 * olcek; c.stroke(); });
    // bolgeler: yasak (kirmizi), serbest (yesil) karsi seritte
    N.yasak.forEach(function (z) { yolCiz(z[0], z[1], -0.24); c.strokeStyle = "rgba(239,68,68,.22)"; c.lineWidth = 0.44 * olcek; c.stroke(); });
    yolCiz(N.serbest[0], N.serbest[1], -0.24); c.strokeStyle = "rgba(34,197,94,.22)"; c.lineWidth = 0.44 * olcek; c.stroke();
    // orta kesikli cizgi
    c.setLineDash([0.1 * olcek, 0.1 * olcek]); c.strokeStyle = "#e8edf5"; c.lineWidth = Math.max(1, 0.03 * olcek);
    yolCiz(0.1, G.kavsak - 0.5); c.stroke(); yolCiz(G.donusBitti + 0.5, G.seritSonu); c.stroke();
    var pk = nokta(G.kavsak); c.beginPath(); c.moveTo(X(pk.x - 0.5), Y(pk.y)); c.lineTo(X(0.7), Y(pk.y)); c.stroke();
    c.setLineDash([]);
    // cikmaz yol sonu bariyeri
    for (var b = 0; b < 5; b++) { c.fillStyle = b % 2 ? "#fff" : "#ef4444"; c.fillRect(X(0.55), Y(pk.y - 0.5 + b * 0.2), 0.07 * olcek, 0.2 * olcek); }
    yazi("ÇIKMAZ", X(0.95), Y(pk.y) + 4, "rgba(255,255,255,.6)", Math.max(9, olcek * 0.11));
    // baslangic cizgisi
    for (var q = 0; q < 10; q++) kutu(0.32 + (q % 2) * 0.05, -0.45 + q * 0.1, 0.05, 0.1, q % 2 ? "#fff" : "#111");
    for (var q2 = 0; q2 < 10; q2++) kutu(0.32 + ((q2 + 1) % 2) * 0.05, -0.45 + q2 * 0.1, 0.05, 0.1, (q2 + 1) % 2 ? "#fff" : "#111");
    // mavi bolge isaretleri
    N.yasak.concat([N.serbest]).forEach(function (z) { [z[0], z[1]].forEach(function (s) { kutu(s, 0.56, 0.07, 0.07, "#3b82f6"); kutu(s, -0.56, 0.07, 0.07, "#3b82f6"); }); });
    // gecitler
    N.gecit.forEach(function (g) {
      if (g.tur === "yaya") { for (var i = 0; i < 9; i++) kutu(g.s + 0.2, -0.4 + i * 0.1, 0.4, 0.05, "#f8fafc"); }
      else {
        kutu(g.s + 0.2, 0, 0.4, 0.92, "#3a3f4a");
        kutu(g.s + 0.12, 0, 0.025, 0.92, "#cbd5e1"); kutu(g.s + 0.28, 0, 0.025, 0.92, "#cbd5e1");
        for (var j = 0; j < 8; j++) kutu(g.s + 0.2, -0.42 + j * 0.12, 0.3, 0.03, "#8b6b47");
      }
    });
    // tumsek
    for (var k = 0; k < 10; k++) kutu(N.tumsek + 0.15, -0.45 + k * 0.1, 0.3, 0.1, k % 2 ? "#111" : "#facc15");
    // park alanlari
    var renkKod = { kirmizi: "#dc2626", mavi: "#2563eb", yesil: "#16a34a" };
    kutu((N.park.s1 + N.park.s2) / 2, 0, 0.44, 1.0, "#f8fafc");
    N.park.renk.forEach(function (rn, i) { kutu((N.park.s1 + N.park.s2) / 2, (1 - i) * 0.32, 0.4, 0.28, renkKod[rn]); });
    // sari araclar (karsi seritte) ve turuncu arac
    N.sari.forEach(function (s) { kutu(s, -0.25, 0.45, 0.2, "#facc15", "#a16207"); });
    kutu(N.turuncu, 0.25, 0.3, 0.2, "#f97316", "#9a3412");
    // tabelalar
    N.tabela.forEach(function (t) {
      var p = nokta(t.s, 0.68);
      c.fillStyle = "#1e3a8a"; c.strokeStyle = "#fff"; c.lineWidth = 1.5;
      var w = Math.max(26, olcek * 0.42), h = Math.max(13, olcek * 0.17);
      c.beginPath(); c.rect(X(p.x) - w / 2, Y(p.y) - h / 2, w, h); c.fill(); c.stroke();
      yazi(t.yazi, X(p.x), Y(p.y) + h * 0.3, "#fff", Math.max(8, h * 0.62));
    });
    // trafik isigi
    var pi = nokta(N.isik, 0.66), r0 = Math.max(4, olcek * 0.055);
    c.fillStyle = "#0b0b0b"; c.fillRect(X(pi.x) - r0 * 1.4, Y(pi.y) - r0 * 3.6, r0 * 2.8, r0 * 7.2);
    [["kirmizi", "#ef4444", -2.3], ["sari", "#eab308", 0], ["yesil", "#22c55e", 2.3]].forEach(function (l) {
      c.beginPath(); c.arc(X(pi.x), Y(pi.y) + l[2] * r0, r0, 0, 7);
      var yan = (S && S.durum !== "BEKLE_BUTON" && S.isik === l[0]) || (S && S.durum === "BEKLE_BUTON" && l[0] === "kirmizi");
      c.fillStyle = yan ? l[1] : "#333"; c.fill();
      if (yan) { c.shadowColor = l[1]; c.shadowBlur = 14; c.fill(); c.shadowBlur = 0; }
    });

    if (!S) return;
    // kamera gorus alani
    var a = nokta(S.s + BOY / 2 + 0.03, S.lat), u = nokta(S.s + BOY / 2 + GORUS, S.lat);
    function yan(p, l) { return [X(p.x - Math.sin(p.h) * l), Y(p.y + Math.cos(p.h) * l)]; }
    var p1 = yan(a, -0.2), p2 = yan(a, 0.2), p3 = yan(u, 0.55), p4 = yan(u, -0.55);
    c.beginPath(); c.moveTo(p1[0], p1[1]); c.lineTo(p2[0], p2[1]); c.lineTo(p3[0], p3[1]); c.lineTo(p4[0], p4[1]); c.closePath();
    c.fillStyle = "rgba(56,189,248,.13)"; c.fill(); c.strokeStyle = "rgba(56,189,248,.5)"; c.lineWidth = 1; c.stroke();
    // araba
    var ds = 0.05, pa = nokta(S.s, S.lat), pb = nokta(S.s + ds, S.lat);
    var h = Math.atan2(pb.y - pa.y, pb.x - pa.x);
    c.save(); c.translate(X(pa.x), Y(pa.y)); c.rotate(h);
    var L = BOY * olcek, Wd = EN * olcek;
    c.fillStyle = "#111"; [[-0.32, -0.55], [-0.32, 0.55], [0.32, -0.55], [0.32, 0.55]].forEach(function (w) { c.fillRect(w[0] * L - L * 0.1, w[1] * Wd - Wd * 0.12, L * 0.2, Wd * 0.24); });
    c.fillStyle = "#ff7a1a"; c.strokeStyle = "#fff"; c.lineWidth = 1.5;
    c.beginPath(); if (c.roundRect) c.roundRect(-L / 2, -Wd / 2, L, Wd, Wd * 0.25); else c.rect(-L / 2, -Wd / 2, L, Wd); c.fill(); c.stroke();
    c.fillStyle = "#1e293b"; c.fillRect(-L * 0.25, -Wd * 0.3, L * 0.38, Wd * 0.6);
    c.fillStyle = "#38bdf8"; c.beginPath(); c.arc(L * 0.3, 0, Wd * 0.13, 0, 7); c.fill();
    c.restore();
  }

  function panel() {
    $(".sim-ad").textContent = S.durum + (S.alt ? " · " + S.alt : "");
    $(".sim-acik").textContent = ACIKLAMA[S.durum];
    var sure = S.kalkis === null ? 0 : ((S.bitis || S.t) - S.kalkis);
    $(".sim-sure").textContent = sure.toFixed(1).replace(".", ",");
    var top = 0, html = "";
    GOREVLER.forEach(function (g) { var ok = !!S.puan[g[0]]; if (ok) top += g[2]; html += '<li class="' + (ok ? "ok" : "") + '"><span>' + (ok ? "✓" : "○") + "</span>" + g[1] + "<b>" + g[2] + "</b></li>"; });
    if (S.bitis) { var sp = Math.max(0, Math.round(240 - sure)); top += sp; html += '<li class="ok"><span>⏱</span>Süre puanı (240 − ' + Math.round(sure) + ")<b>" + sp + "</b></li>"; }
    $(".sim-gorev").innerHTML = html;
    $(".sim-puan").textContent = top;
    var a = S.algi || {};
    function f(v) { return v === undefined || v === null ? "—" : v; }
    $(".sim-algi").textContent =
      "ışık     : " + f(a.isik) + "\n" +
      "geçit    : " + (a.gecit ? a.gecit[0] + ", " + Math.round(a.gecit[1]) + " cm" : "—") + "\n" +
      "tümsek   : " + (a.tumsek !== undefined ? Math.round(a.tumsek) + " cm" : "—") + "\n" +
      "turuncu  : " + (a.turuncu ? Math.round(a.turuncu[1]) + " cm ileride" : "—") + "\n" +
      "park     : " + (a.park ? "kırmızı alan " + Math.round(a.park.yakin) + " cm" : "—") + "\n" +
      "tabela   : " + f(a.tabela_ham) + "\n" +
      "hız      : %" + Math.round(S.v * 100 / A.HIZ_CM_S_YUZDE) + "  (" + Math.round(S.v * 100) + " cm/sn)";
  }

  var son = 0, birikim = 0;
  function dongu(zaman) {
    if (!oynuyor) return;
    var gecen = son ? Math.min(0.1, (zaman - son) / 1000) : 0; son = zaman;
    birikim += gecen * carpan;
    var n = 0;
    while (birikim >= DT && n < 2000) { ilerle(); birikim -= DT; n++; if (S.durum === "BITTI") break; }
    ciz(); panel();
    if (S.durum === "BITTI") { oynuyor = false; olay("<b>Parkur bitti. Toplam puan: " + $(".sim-puan").textContent + "</b>"); return; }
    requestAnimationFrame(dongu);
  }
  function oynat() { if (oynuyor) return; oynuyor = true; son = 0; requestAnimationFrame(dongu); }

  el.addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    var k = b.getAttribute("data-k");
    if (k === "basla") {
      if (S.durum === "BITTI") { sifirla(); }
      if (S.durum === "BEKLE_BUTON") { S.buton = true; S.yesilPlan = S.t + 2 + Math.random() * 2; olay("butona basıldı"); }
      oynat();
    } else if (k === "dur") { oynuyor = false; }
    else if (k === "hiz") { carpan = carpan === 1 ? 2 : carpan === 2 ? 4 : 1; b.textContent = "Hız: " + carpan + "×"; }
    else if (k === "yeni") { oynuyor = false; pistKur(true); sifirla(); }
    else if (k === "bas") { oynuyor = false; N.gecit.forEach(function (g) { g.bitti = false; }); sifirla(); }
  });
  window.addEventListener("resize", boyut);
  pistKur(false); sifirla(); boyut();
  // test icin: window.__sim
  window.__sim = { durum: function () { return S; }, hizli: function (sn) { for (var i = 0; i < sn * 60 && S.durum !== "BITTI"; i++) ilerle(); ciz(); panel(); return S; },
    bas: function () { S.buton = true; S.yesilPlan = S.t + 2.5; }, yeni: function () { pistKur(true); sifirla(); } };
})();
