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
]

TEMPLATE = '''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Otonom Araç</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Space+Grotesk:wght@600;700&display=swap">
<link rel="stylesheet" href="../site/belge.css">
</head><body>
<header><a href="../index.html">← Otonom Araç sitesi</a><a href="../index.html#asistan">Asistana sor</a></header>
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
    out = []
    parts = re.split(r'\n(?=## )', md)
    for p in parts:
        head = p.strip().splitlines()[0].lstrip('# ').strip() if p.strip() else ''
        body = plain(p)
        if len(body) < 40:
            continue
        out.append({'t': f'{doc_title} · {head}', 'x': body[:1800], 'u': f'belgeler/{page}.html'})
    return out


def size(path):
    b = os.path.getsize(os.path.join(DOCS, path))
    return f'{b / 1e6:.1f} MB' if b >= 1e6 else f'{round(b / 1e3)} KB'


def main():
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

    dosyalar = [
        ('Sunum (PowerPoint)', 'sunum/Otonom_Arac_Montaj_Sunumu.pptx', 'Video 5. slaytta'),
        ('Sunum (PDF)', 'sunum/Otonom_Arac_Montaj_Sunumu.pdf', '29 sayfa'),
        ('Alınan ürünlerin son hali (Word)', 'Alinan_Urunler_Son_Hali.docx', '3 sayfa'),
        ('Malzeme listesi (Word)', 'Otonom_Arac_Malzeme_Listesi.docx', 'İlk plan'),
        ('Montaj videosu, tam boy (MP4)', 'gorseller/otonom_arac_montaj.mp4', '1080p'),
        ('Montaj videosu, küçük (MP4)', 'site/montaj_720p.mp4', '720p'),
    ]
    for f in sorted(os.listdir(os.path.join(DOCS, 'gorseller'))):
        if f.endswith('.png'):
            ad = f[:-4].replace('parca_', 'Parça kartı ').replace('final_', 'Bitmiş araç: ').replace('_', ' ')
            dosyalar.append((ad, 'gorseller/' + f, 'PNG'))
    veri = {'dosyalar': [{'ad': a, 'yol': y, 'not': n, 'boy': size(y)} for a, y, n in dosyalar]}
    veri['urunler'] = json.load(open(os.path.join(ROOT, 'tools', 'urunler.json'), encoding='utf-8'))
    with open(os.path.join(DOCS, 'site', 'veri.js'), 'w', encoding='utf-8') as f:
        f.write('window.VERI=' + json.dumps(veri, ensure_ascii=False).replace('</', '<\\/') + ';\n')
    print('belgeler:', len(BELGELER), 'sss:', len(sss), 'parca:', len(parca), 'dosya:', len(dosyalar),
          'metin karakter:', len(bilgi['metin']))


if __name__ == '__main__':
    main()
