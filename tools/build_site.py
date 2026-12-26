#!/usr/bin/env python3
"""Siteyi gunceller: belgeleri HTML'e cevirir, asistan bilgi bankasini ve dosya listesini yazar.

Kullanim (depo kokunden):  python3 tools/build_site.py
Gerekenler: pandoc, node (urun listesi tools/urunler.json'dan okunur).
"""
import json, os, re, subprocess, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')

BELGELER = [
    ('docs/01-sartname-analizi-ve-strateji.md', 'sartname', 'Şartname analizi ve strateji'),
    ('docs/02-malzeme-listesi-revize.md', 'malzeme', 'Malzeme listesi (ilk plan)'),
    ('docs/03-urun-linkleri.md', 'linkler', 'Ürün linkleri ve sipariş durumu'),
    ('tools/kb/04-son-durum.md', 'son-durum', 'Son durum: alınanlar, kablolama, montaj'),
    ('tools/kb/05-yazilim-ve-gorevler.md', 'yazilim-gorevler', 'Yazılım, kodlar ve görevler'),
    ('tools/kb/06-kilavuz.md', 'kilavuz', 'Adım adım kurulum kılavuzu'),
]

TEMPLATE = '''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Otonom Araç</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Space+Grotesk:wght@600;700&display=swap">
<script src="../site/giris.js"></script>
<link rel="stylesheet" href="../site/belge.css">
</head><body>
<header><a href="../index.html">← Otonom Araç sitesi</a><a href="../asistan.html">Asistana sor</a></header>
<main>
$body$
</main>
</body></html>
'''


def md_to_html(src, dst, title):
    tpl = os.path.join(ROOT, 'tools', '_tpl.html')
    with open(tpl, 'w', encoding='utf-8') as f:
        f.write(TEMPLATE.replace('{title}', html.escape(title)))
    subprocess.run(['pandoc', src, '-f', 'gfm', '-t', 'html5', '--template', tpl, '--metadata', 'title=' + title,
                    '-o', dst], check=True)
    os.remove(tpl)
    pages = {os.path.basename(s): p for s, p, _ in BELGELER}
    out = open(dst, encoding='utf-8').read()

    def fix(m):
        u = m.group(1)
        if re.match(r'(https?:|#|mailto:|\.\./)', u):
            return m.group(0)
        if u.endswith('.md'):
            return f'href="{pages.get(os.path.basename(u), "../index")}.html"'
        return f'href="../{u}"'
    out = re.sub(r'href="([^"]+)"', fix, out)
    open(dst, 'w', encoding='utf-8').write(out)


def plain(md):
    t = re.sub(r'```.*?```', lambda m: m.group(0).strip('`'), md, flags=re.S)
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    t = re.sub(r'[*_`#>|]', ' ', t)
    t = re.sub(r'-{3,}', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()


def chunks(md, page, doc_title):
    out, parent = [], ''
    for p in re.split(r'\n(?=###? )', md):
        if not p.strip():
            continue
        first = p.strip().splitlines()[0]
        head = first.lstrip('# ').strip()
        if first.startswith('## '):
            parent = head
        elif first.startswith('### ') and parent:
            head = f'{parent} › {head}'
        body = plain(p)
        if len(body) < 40:
            continue
        out.append({'t': f'{doc_title} · {head}', 'x': body[:1800], 'u': f'belgeler/{page}.html'})
    return out


def size(path):
    b = os.path.getsize(os.path.join(DOCS, path))
    return f'{b / 1e6:.1f} MB' if b >= 1e6 else f'{round(b / 1e3)} KB'


def main():
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import kilavuz
    kilavuz.kb_yaz(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kb', '06-kilavuz.md'))
    os.makedirs(os.path.join(DOCS, 'belgeler'), exist_ok=True)
    full, parca = [], []
    for src, page, title in BELGELER:
        md = open(os.path.join(ROOT, src), encoding='utf-8').read()
        md_to_html(os.path.join(ROOT, src), os.path.join(DOCS, 'belgeler', page + '.html'), title)
        full.append(f'### BELGE: {title}\n\n{md.strip()}')
        parca += chunks(md, page, title)

    sss = json.load(open(os.path.join(ROOT, 'tools', 'sss.json'), encoding='utf-8'))
    bilgi = {'sss': sss, 'parca': parca, 'metin': '\n\n'.join(full)}
    with open(os.path.join(DOCS, 'site', 'bilgi.js'), 'w', encoding='utf-8') as f:
        f.write('window.BILGI=' + json.dumps(bilgi, ensure_ascii=False).replace('</', '<\\/') + ';\n')

    PARCA = ['Şasi', 'Jetson Orin Nano', 'SSD', 'Kamera', 'Motor', 'Servo', 'Pico', 'Motor sürücü', 'Batarya',
             'UBEC', 'Şalter ve sigorta', 'Başlat butonu ve LED', 'Seviye dönüştürücü', 'Kablolar']
    ADIM = ['Şasiyi aç, say, ölç', 'Arka motorları değiştir', 'Bataryayı yerleştir', 'Motor sürücüyü bağla',
            'Güç dağıtımını kur', 'Üst katı kapat', "Jetson'u hazırla", "Jetson'u yerleştir", 'Pico ve seviye dönüştürücü',
            'Kamera ve QR kod', 'Şalterler, buton, LED', 'Kablolama ve son kontrol']
    FINAL = [('front', 'Önden'), ('front2', 'Önden 2'), ('rear', 'Arkadan'), ('side', 'Yandan'), ('top', 'Üstten'),
             ('rule', 'Kural kutusu'), ('summary', 'Özet')]
    G = 'grup'
    dosyalar = [
        ('Word', 'Alınan ürünlerin son hali', 'Alinan_Urunler_Son_Hali.docx', 'Word · 3 sayfa'),
        ('Word', 'Malzeme listesi', 'Otonom_Arac_Malzeme_Listesi.docx', 'Word · ilk plan'),
        ('Video', 'Montaj videosu, tam boy', 'gorseller/otonom_arac_montaj.mp4', 'MP4 · 1080p · 68 sn'),
        ('Video', 'Montaj videosu, küçük', 'site/montaj_720p.mp4', 'MP4 · 720p'),
        ('Sunum', 'Sunum (PowerPoint)', 'sunum/Otonom_Arac_Montaj_Sunumu.pptx', 'PPTX · video 5. slaytta'),
        ('Sunum', 'Sunum (PDF)', 'sunum/Otonom_Arac_Montaj_Sunumu.pdf', 'PDF · 29 sayfa'),
    ]
    dosyalar += [('Bitmiş araç görselleri', ad, f'gorseller/final_{k}.png', 'PNG') for k, ad in FINAL]
    dosyalar.append(('Bitmiş araç görselleri', 'Önce / sonra', 'gorseller/once_sonra.png', 'PNG'))
    kart = sorted(f for f in os.listdir(os.path.join(DOCS, 'gorseller')) if f.startswith('parca_') and f.endswith('.png'))
    dosyalar += [('Parça kartları', PARCA[int(f[6:8]) - 1], 'gorseller/' + f, 'PNG') for f in kart]
    klip = sorted(f for f in os.listdir(os.path.join(DOCS, 'site', 'klip')) if f.startswith('parca_') and f.endswith('.mp4'))
    dosyalar += [('Parça animasyonları', PARCA[int(f[6:8]) - 1], 'site/klip/' + f, 'MP4 · 720p') for f in klip]
    assert len(klip) == 14, klip
    dosyalar += [('Adım adım montaj videoları', f'Adım {i + 1}: {ad}', f'site/klip/adim_{i + 1:02d}.mp4', 'MP4 · 720p')
                 for i, ad in enumerate(ADIM)]
    dosyalar += [
        ('Yazılı belgeler', 'Şartname analizi', '01-sartname-analizi-ve-strateji.md', 'Markdown · sayfada oku: belgeler/sartname.html'),
        ('Yazılı belgeler', 'Malzeme listesi', '02-malzeme-listesi-revize.md', 'Markdown · sayfada oku: belgeler/malzeme.html'),
        ('Yazılı belgeler', 'Ürün linkleri', '03-urun-linkleri.md', 'Markdown · sayfada oku: belgeler/linkler.html'),
    ]
    assert len(kart) == 14, kart
    veri = {'dosyalar': [{G: g, 'ad': a, 'yol': y, 'not': n, 'boy': size(y)} for g, a, y, n in dosyalar]}
    veri['urunler'] = json.load(open(os.path.join(ROOT, 'tools', 'urunler.json'), encoding='utf-8'))
    with open(os.path.join(DOCS, 'site', 'veri.js'), 'w', encoding='utf-8') as f:
        f.write('window.VERI=' + json.dumps(veri, ensure_ascii=False).replace('</', '<\\/') + ';\n')
    print('belgeler:', len(BELGELER), 'sss:', len(sss), 'parca:', len(parca), 'dosya:', len(dosyalar),
          'metin karakter:', len(bilgi['metin']))


if __name__ == '__main__':
    main()
