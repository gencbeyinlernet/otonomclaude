/* Kilavuz giris sifresi. Not: statik sitede sifre yalnizca bir kapidir; dosyalar dogrudan adresle acilabilir. */
(function () {
  var ANAHTAR = "otonom_giris", OZET = "70b977c88e6c92b45ba68d785840cba8698ba38f8902eabf179396f3fe4f7d5f";
  function sha256(m) {
    function r(n, x) { return (x >>> n) | (x << (32 - n)); }
    var K = [], H = [], p = 2, i, j;
    function asal(n) { for (var d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; }
    for (i = 0; i < 64; p++) if (asal(p)) { if (i < 8) H[i] = (Math.pow(p, 1 / 2) * 4294967296) | 0; K[i++] = (Math.pow(p, 1 / 3) * 4294967296) | 0; }
    var b = unescape(encodeURIComponent(m)), w = [], L = b.length * 8;
    b += "\x80"; while (b.length % 64 !== 56) b += "\x00";
    for (i = 0; i < b.length; i++) w[i >> 2] |= b.charCodeAt(i) << ((3 - i % 4) * 8);
    w[w.length] = (L / 4294967296) | 0; w[w.length] = L | 0;
    for (j = 0; j < w.length; j += 16) {
      var W = w.slice(j, j + 16), a = H.slice(0);
      for (i = 0; i < 64; i++) {
        if (i >= 16) { var x = W[i - 15], y = W[i - 2]; W[i] = (W[i - 16] + (r(7, x) ^ r(18, x) ^ (x >>> 3)) + W[i - 7] + (r(17, y) ^ r(19, y) ^ (y >>> 10))) | 0; }
        var t1 = (a[7] + (r(6, a[4]) ^ r(11, a[4]) ^ r(25, a[4])) + ((a[4] & a[5]) ^ (~a[4] & a[6])) + K[i] + W[i]) | 0;
        var t2 = ((r(2, a[0]) ^ r(13, a[0]) ^ r(22, a[0])) + ((a[0] & a[1]) ^ (a[0] & a[2]) ^ (a[1] & a[2]))) | 0;
        a = [(t1 + t2) | 0].concat(a); a[4] = (a[4] + t1) | 0; a.pop();
      }
      for (i = 0; i < 8; i++) H[i] = (H[i] + a[i]) | 0;
    }
    var s = ""; for (i = 0; i < 8; i++) s += ("00000000" + (H[i] >>> 0).toString(16)).slice(-8); return s;
  }
  window.__sha256 = sha256;
  var acik = false; try { acik = localStorage.getItem(ANAHTAR) === OZET; } catch (e) {}
  if (acik) return;
  var st = document.createElement("style");
  st.textContent = "body>*:not(#giris){display:none!important}#giris{position:fixed;inset:0;display:grid;place-items:center;background:#0f172a;z-index:9999;font-family:Inter,system-ui,sans-serif}" +
    "#giris form{background:#fff;padding:28px;border-radius:16px;width:min(340px,90vw);box-shadow:0 20px 60px #0006}#giris h1{margin:0 0 6px;font-size:22px}#giris p{margin:0 0 16px;color:#475569}" +
    "#giris input{width:100%;box-sizing:border-box;font-size:20px;padding:12px;border:2px solid #cbd5e1;border-radius:10px;letter-spacing:4px;text-align:center}" +
    "#giris button{margin-top:12px;width:100%;padding:12px;font-size:17px;font-weight:700;border:0;border-radius:10px;background:#f97316;color:#fff;cursor:pointer}#giris .h{color:#dc2626;min-height:20px;margin-top:8px}";
  document.head.appendChild(st);
  document.addEventListener("DOMContentLoaded", function () {
    var d = document.createElement("div"); d.id = "giris";
    d.innerHTML = '<form><h1>Otonom Araç Kılavuzu</h1><p>Devam etmek için şifreyi yaz.</p><input type="password" inputmode="numeric" autocomplete="current-password" aria-label="Şifre" autofocus><button type="submit">Giriş</button><div class="h" role="alert"></div></form>';
    document.body.appendChild(d);
    var f = d.querySelector("form"), g = d.querySelector("input"), h = d.querySelector(".h");
    f.onsubmit = function (ev) {
      ev.preventDefault();
      if (sha256("otonom-kilavuz:" + g.value.trim()) === OZET) {
        try { localStorage.setItem(ANAHTAR, OZET); } catch (e) {}
        st.remove(); d.remove();
      } else { h.textContent = "Şifre yanlış."; g.select(); }
    };
    g.focus();
  });
})();
