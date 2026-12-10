# Otonom Araç – MEB Robot Yarışması

Sadece kamera tabanlı görüntü işleme ile otonom sürüş yapan araç projesi.

**Site:** https://gencbeyinlernet.github.io/otonomclaude/ (montaj videosu, sunum, 12 adımda montaj, parçalar, güç hattı, kurallar, dosyalar ve soru-cevap asistanı)

## Belgeler

- [Şartname analizi ve kazanma stratejisi](docs/01-sartname-analizi-ve-strateji.md)
- [Malzeme listesi – şartnameye göre revize (2 araç)](docs/02-malzeme-listesi-revize.md)
- [Ürün linkleri](docs/03-urun-linkleri.md)
- [Son durum: alınanlar, kablolama, montaj](tools/kb/04-son-durum.md)

## Siteyi güncelleme

Site `docs/` klasöründen yayınlanır (GitHub Pages). Belgeleri veya `tools/sss.json` dosyasındaki hazır cevapları değiştirdikten sonra:

```bash
python3 tools/build_site.py
```

Bu komut `docs/belgeler/` sayfalarını, asistanın bilgi bankasını (`docs/site/bilgi.js`) ve dosya listesini (`docs/site/veri.js`) yeniden yazar.
