#!/usr/bin/env python3
"""Video proje (izleme) sayfalarını üretir.

Kullanım (depo kök dizininde):  python3 _kaynak/build_projeler.py

Üretilenler:
  projeler/<slug>.html      her video için bağımsız, taranabilir izleme ve proje detay sayfası
  projeler/index.html       tüm video projelerinin listesi
  assets/projeler-map.js    portföydeki "Detay" düğmesinin proje sayfasına bağlanması için eşleme
  video-sitemap.xml         video site haritası
  sitemap.xml               normal site haritası (canonical adreslerden yeniden oluşturulur)

Yeni video eklemek: _kaynak/projeler.json dosyasına bir kayıt ekleyin ve bu betiği çalıştırın.
"""
import datetime
import glob, html, json, os, re, subprocess
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = 'https://busedigitalstudio.com'
DATA = json.load(open('_kaynak/projeler.json'))['projeler']
TEMPLATE = 'kisiye-ozel-animasyon.html'      # standart başlık/alt bilgi düzenini taşıyan hizmet sayfası
BRAND_NOTE = 'Videoda yer alan marka ile resmî reklam veya iş birliği anlaşmam yoktur. Yapay zekâ portföy çalışmasıdır.'
TUR = {'konsept': 'Bağımsız konsept çalışma', 'kisisel-ornek': 'Kişiye özel animasyon örneği', 'gercek-isbirligi': 'Gerçek iş birliği'}
E = lambda x: html.escape(x, quote=True)
STAMP = '<span class="bd-pg-stamp" aria-hidden="true"><span class="n">BUSE DIGITAL</span><span class="s"><i></i>AI CREATIVE STUDIO<i></i></span></span>'

def url_path(p):  # dosya yolunu güvenli URL'ye çevir
    return '/' + quote(p, safe='/()-_.~')

def probe(p):
    j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=width,height',
                                   '-of', 'json', p], capture_output=True, text=True).stdout or '{}')
    st = next((s for s in j.get('streams', []) if 'width' in s), {})
    return float(j.get('format', {}).get('duration', 0) or 0), st.get('width'), st.get('height')

def first_added(p):
    out = subprocess.run(['git', 'log', '--diff-filter=A', '--follow', '--format=%cI', '--', p], capture_output=True, text=True).stdout.split()
    return out[-1] if out else None

def iso_dur(sec):
    sec = int(round(sec)); m, s = divmod(sec, 60)
    return f'PT{m}M{s}S' if m else f'PT{s}S'

def human_dur(sec):
    sec = int(round(sec)); m, s = divmod(sec, 60)
    return f'{m} dk {s} sn' if m else f'{s} saniye'

tpl = open(TEMPLATE).read()
HEAD_END = tpl.index('</head>')
M0 = tpl.index('<main'); M1 = tpl.index('</main>') + len('</main>')

def page(title, desc, canon, og_image, ld, main, extra_css=''):
    head = tpl[:HEAD_END]
    head = re.sub(r'<title>.*?</title>', '<title>' + html.escape(title, quote=False) + '</title>', head, count=1, flags=re.S)
    reps = {r'<meta name="description" content="[^"]*">': f'<meta name="description" content="{E(desc)}">',
            r'<link rel="canonical" href="[^"]*">': f'<link rel="canonical" href="{canon}">',
            r'<meta property="og:url" content="[^"]*">': f'<meta property="og:url" content="{canon}">',
            r'<meta property="og:title" content="[^"]*">': f'<meta property="og:title" content="{E(title)}">',
            r'<meta property="og:description" content="[^"]*">': f'<meta property="og:description" content="{E(desc)}">',
            r'<meta property="og:image" content="[^"]*">': f'<meta property="og:image" content="{og_image}">',
            r'<meta name="twitter:image" content="[^"]*">': f'<meta name="twitter:image" content="{og_image}">',
            r'<meta name="twitter:title" content="[^"]*">': f'<meta name="twitter:title" content="{E(title)}">',
            r'<meta name="twitter:description" content="[^"]*">': f'<meta name="twitter:description" content="{E(desc)}">'}
    for a, b in reps.items():
        head = re.sub(a, b, head, count=1)
    head = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>', '', head, flags=re.S)
    head += '<script type="application/ld+json" id="bd-proj-ld">' + json.dumps(ld, ensure_ascii=False) + '</script>'
    head += '<link rel="stylesheet" href="/assets/projeler.css?v=20261130">' + extra_css
    return head + tpl[HEAD_END:M0] + main + tpl[M1:]

projects = []
for p in DATA:
    dur, w, h = probe(p['video'])
    p = dict(p, sure=dur, w=w, h=h, tarih=first_added(p['video']) or first_added(p['poster']),
             url=f'{SITE}/projeler/{p["slug"]}.html', path=f'/projeler/{p["slug"]}.html')
    projects.append(p)

def card(q):
    return (f'<a class="bd-proj-card" href="{q["path"]}"><span class="bd-proj-thumb"><img src="{url_path(q["poster"])}" '
            f'alt="{E(q["baslik"])} — video kapağı" loading="lazy" decoding="async"><span class="bd-proj-play" aria-hidden="true">▶</span></span>'
            f'<span class="bd-proj-card-meta">{E(q["sektor"])}</span><strong>{E(q["baslik"])}</strong>'
            f'<span class="bd-proj-card-link">Projeyi izle →</span></a>')

os.makedirs('projeler', exist_ok=True)
for p in projects:
    others = [q for q in projects if q['slug'] != p['slug']]
    others.sort(key=lambda q: (q['hizmet'][1] != p['hizmet'][1], q['tur'] != p['tur']))
    similar = others[:3]
    vertical = (p['h'] or 0) > (p['w'] or 1)
    brief = f'Portföyünüzdeki “{p["baslik"]}” projesini izledim. Markam için benzer bir iş istiyorum.'
    teklif = '/#/iletisim?service=' + quote(p['teklif_hizmet']) + '&brief=' + quote(brief)
    note = ''
    if p.get('marka_notu'):
        note = f'<p class="bd-proj-note">{E(BRAND_NOTE)}</p>'
    elif p['tur'] == 'konsept':
        note = '<p class="bd-proj-note">Bağımsız portföy çalışmasıdır; herhangi bir marka veya işletmeyle iş birliği içermez.</p>'
    ext = ''
    if p.get('dis_baglanti'):
        ext = f'<a class="bd-sv-btn ghost" href="{E(p["dis_baglanti"][1])}" target="_blank" rel="noopener">{E(p["dis_baglanti"][0])}</a>'
    facts = [('Sektör', p['sektor']), ('Hizmet', p['hizmet'][0]), ('Süre', human_dur(p['sure'])),
             ('Format', '9:16 dikey' if vertical else '16:9 yatay'), ('Çalışma türü', TUR[p['tur']])]
    main = f'''<main class="bd-sv bd-proj">
<nav class="bd-proj-crumb" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a> / <a href="/portfoy.html">Portföy</a> / <a href="/projeler/">Video Projeleri</a> / <span aria-current="page">{E(p["baslik"])}</span></nav>
<section class="bd-proj-hero{' is-vertical' if vertical else ''}">
<div class="bd-proj-player"><video controls playsinline preload="metadata" poster="{url_path(p["poster"])}" width="{p["w"]}" height="{p["h"]}" aria-label="{E(p["baslik"])} videosu"><source src="{url_path(p["video"])}" type="video/mp4">Tarayıcınız video oynatmayı desteklemiyor.</video>{'' if (p['tur']=='gercek-isbirligi' or '-imzali' in p['video']) else STAMP}</div>
<div class="bd-proj-copy">
<p class="eyebrow">{E(p["sektor"].upper())} · {E(TUR[p["tur"]].upper())}</p>
<h1>{E(p["baslik"])}</h1>
<p class="bd-service-lead">{E(p["ozet"])}</p>
<dl class="bd-proj-facts">{''.join(f'<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>' for k, v in facts)}</dl>
{note}
<div class="bd-sv-cta"><a class="bd-sv-btn" href="{E(teklif)}">Markanız için teklif alın</a>{ext or f'<a class="bd-sv-btn ghost" href="{p["hizmet"][1]}">{E(p["hizmet"][0])} hizmetini incele</a>'}</div>
</div>
</section>
<section class="bd-sv-sec bd-proj-concept"><p class="eyebrow">KREATİF KONSEPT</p><h2>Projenin fikri ve anlatımı</h2>
{''.join(f'<p>{E(t)}</p>' for t in p["konsept"])}
<ul class="bd-proj-highlights">{''.join(f'<li>{E(t)}</li>' for t in p["one_cikanlar"])}</ul>
<p class="bd-proj-service">Bu çalışma <a href="{p["hizmet"][1]}">{E(p["hizmet"][0])}</a> hizmetimin bir örneğidir. Tüm çalışmalarımı <a href="/portfoy.html">portföyde</a> inceleyebilirsiniz.</p>
</section>
<section class="bd-sv-sec"><p class="eyebrow">BENZER PROJELER</p><h2>Diğer video projelerim</h2>
<div class="bd-proj-grid">{''.join(card(q) for q in similar)}</div>
<p class="bd-sv-more"><a href="/projeler/">Tüm video projelerini gör →</a></p></section>
<section class="bd-sv-end"><h2>Markanız için benzer bir video hazırlayalım</h2><p>Ürününüzü ve hedefinizi anlatın; size özel kapsamı ve fiyatı ücretsiz teklifle birlikte ileteyim.</p>
<div class="bd-sv-cta"><a class="bd-sv-btn" href="{E(teklif)}">Markanız için teklif alın</a><a class="bd-sv-btn ghost" href="https://ig.me/m/busedigitalstudio" target="_blank" rel="noopener">Instagram’dan Yaz</a></div></section>
</main>'''
    desc_ld = p['ozet'] + (' ' + BRAND_NOTE if p.get('marka_notu') else '')
    video_ld = {"@context": "https://schema.org", "@type": "VideoObject", "@id": p['url'] + '#video',
                "name": p['baslik'], "description": desc_ld, "thumbnailUrl": [SITE + url_path(p['poster'])],
                "contentUrl": SITE + url_path(p['video']), "uploadDate": p['tarih'], "duration": iso_dur(p['sure']),
                "inLanguage": "tr-TR", "isFamilyFriendly": True,
                "creator": {"@type": "Person", "name": "Buse Vatansever", "url": SITE + "/hakkimda.html"},
                "publisher": {"@type": "Organization", "@id": SITE + "/#studio", "name": "Buse Digital AI Creative Studio",
                              "logo": {"@type": "ImageObject", "url": SITE + "/assets/media/marka/busedigital-logo-tam.png"}}}
    ld = [video_ld,
          {"@context": "https://schema.org", "@type": "WebPage", "@id": p['url'], "url": p['url'], "name": p['seo_title'],
           "description": p['seo_desc'], "inLanguage": "tr-TR", "primaryImageOfPage": SITE + url_path(p['poster']),
           "mainEntity": {"@id": p['url'] + '#video'}, "isPartOf": {"@id": SITE + "/#website"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Portföy", "item": SITE + "/portfoy.html"},
              {"@type": "ListItem", "position": 3, "name": "Video Projeleri", "item": SITE + "/projeler/"},
              {"@type": "ListItem", "position": 4, "name": p['baslik'], "item": p['url']}]}]
    extra = f'<meta property="og:type" content="video.other"><meta property="og:video" content="{SITE + url_path(p["video"])}"><meta property="og:video:type" content="video/mp4">'
    out = page(p['seo_title'], p['seo_desc'], p['url'], SITE + url_path(p['poster']), ld, main, extra)
    out = out.replace('<meta property="og:type" content="website">', '', 1)
    open(f'projeler/{p["slug"]}.html', 'w').write(out)
    print('projeler/' + p['slug'] + '.html', f'{p["sure"]:.1f}s', p['tarih'])

# Liste sayfası
idx_title = 'Video Projeleri — Yapay Zekâ Reklam Filmi ve Animasyon Örnekleri | Buse Digital AI Creative Studio'
idx_desc = 'Yapay zekâ reklam videoları, marka animasyonları ve kişiye özel animasyon örnekleri. Her projenin videosu, konsepti ve ilgili hizmeti tek sayfada.'
idx_main = f'''<main class="bd-sv bd-proj">
<nav class="bd-proj-crumb" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a> / <a href="/portfoy.html">Portföy</a> / <span aria-current="page">Video Projeleri</span></nav>
<section class="bd-sv-sec bd-proj-index-head"><p class="eyebrow">VİDEO PROJELERİ</p><h1>Yapay zekâ reklam filmi ve animasyon projeleri</h1>
<p class="bd-service-lead">Öne çıkan video çalışmalarımı tek tek inceleyin: her sayfada videonun kendisi, kreatif konsepti, sektörü ve ilgili hizmet yer alıyor. Marka içeren çalışmalar bağımsız konsept çalışmalarıdır; gerçek iş birlikleri ayrıca belirtilmiştir.</p></section>
<section class="bd-sv-sec"><div class="bd-proj-grid">{''.join(card(q) for q in projects)}</div>
<p class="bd-sv-more"><a href="/portfoy.html">Tüm portföyü sektöre göre incele →</a></p></section>
<section class="bd-sv-end"><h2>Markanız için bir video planlayalım</h2><p>Ürününüzü ve hedefinizi anlatın; size özel kapsamı ve fiyatı ücretsiz teklifle birlikte ileteyim.</p>
<div class="bd-sv-cta"><a class="bd-sv-btn" href="/#/iletisim">Ücretsiz Teklif Al</a><a class="bd-sv-btn ghost" href="/hizmetlerim.html">Hizmetlerimi İncele</a></div></section>
</main>'''
idx_ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "@id": SITE + "/projeler/", "url": SITE + "/projeler/", "name": idx_title.split(' | ')[0],
           "description": idx_desc, "inLanguage": "tr-TR", "isPartOf": {"@id": SITE + "/#website"},
           "hasPart": [{"@type": "WebPage", "url": q['url'], "name": q['baslik']} for q in projects]},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Portföy", "item": SITE + "/portfoy.html"},
              {"@type": "ListItem", "position": 3, "name": "Video Projeleri", "item": SITE + "/projeler/"}]}]
open('projeler/index.html', 'w').write(page(idx_title, idx_desc, SITE + '/projeler/', SITE + '/assets/og-busedigital.jpg', idx_ld, idx_main))

# Portföy eşlemesi
open('assets/projeler-map.js', 'w').write('window.BD_PROJECTS=' + json.dumps({q['work_id']: q['path'] for q in projects}) + ';\n')

# Video site haritası: önce proje (izleme) sayfaları, sonra proje sayfası olmayan hizmet sayfası videoları
e = lambda x: html.escape(x, quote=False)
def vxml(loc, items):
    r = [f'  <url><loc>{loc}</loc>']
    for v in items:
        r.append('    <video:video>'
                 f'<video:thumbnail_loc>{e(v["thumb"])}</video:thumbnail_loc><video:title>{e(v["title"])}</video:title>'
                 f'<video:description>{e(v["desc"][:2000])}</video:description><video:content_loc>{e(v["content"])}</video:content_loc>'
                 + (f'<video:duration>{int(round(v["dur"]))}</video:duration>' if v.get('dur') else '')
                 + f'<video:publication_date>{v["date"]}</video:publication_date><video:family_friendly>yes</video:family_friendly></video:video>')
    r.append('  </url>')
    return r
lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">']
done = set()
for p in projects:
    content = SITE + url_path(p['video']); done.add(content)
    lines += vxml(p['url'], [{"thumb": SITE + url_path(p['poster']), "title": p['baslik'], "content": content, "dur": p['sure'], "date": p['tarih'],
                              "desc": p['ozet'] + (' ' + BRAND_NOTE if p.get('marka_notu') else '')}])
for f in sorted(glob.glob('*.html')):
    s = open(f).read()
    m = re.search(r'<script type="application/ld\+json" id="bd-seo-ld">(.*?)</script>', s, re.S)
    if not m: continue
    vids = [d for d in json.loads(m.group(1)) if d.get('@type') == 'VideoObject' and d['contentUrl'] not in done]
    if not vids: continue
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', s).group(1)
    lines += vxml(canon, [{"thumb": v['thumbnailUrl'], "title": v['name'], "content": v['contentUrl'], "date": v['uploadDate'], "desc": v['description']} for v in vids])
lines.append('</urlset>')
open('video-sitemap.xml', 'w').write('\n'.join(lines) + '\n')

# Sektör sayfaları
import sys; sys.path.insert(0, os.path.join(ROOT, '_kaynak'))
import sektor_sayfalari
sektor_sayfalari.build(SITE, E, page, projects)
import ekstra_sayfalar
ekstra_sayfalar.build(SITE, E, page)
import promptlar_sayfalari
promptlar_sayfalari.build(SITE, E, page)

# Normal site haritası
dirty = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True).stdout
pri = {'index.html': '1.0', 'hizmetlerim.html': '0.9', 'portfoy.html': '0.9', 'ai-reklam.html': '0.9', 'ai-urun-gorselleri.html': '0.9',
       'marka-animasyon.html': '0.9', 'kisiye-ozel-animasyon.html': '0.9', 'projeler/index.html': '0.8'}
urls = []
for f in sorted(glob.glob('*.html') + glob.glob('blog/*.html') + glob.glob('projeler/*.html') + glob.glob('sektorler/*.html')):
    s = open(f).read()
    if f == '404.html' or re.search(r'<meta name="robots" content="[^"]*noindex', s): continue
    c = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    if not c or '#' in c.group(1): continue
    c = c.group(1)
    me = SITE + '/' + ('' if f == 'index.html' else f.replace('index.html', ''))
    if c not in (me, me[:-5] if me.endswith('.html') else me): continue
    lm = datetime.date.today().isoformat() if f in dirty else (subprocess.run(['git', 'log', '-1', '--format=%cs', '--', f], capture_output=True, text=True).stdout.strip() or '2026-11-30')
    urls.append(f'  <url><loc>{c}</loc><lastmod>{lm}</lastmod><priority>{pri.get(f, "0.7" if f.startswith(("blog/", "projeler/", "sektorler/")) else "0.8" if not f.startswith(("kvkk", "cerez", "hizmet-kos", "sosyal-medya-talep")) else "0.4")}</priority></url>')
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(urls) + '\n</urlset>\n')
print('sitemap', len(urls), 'url; video-sitemap güncellendi')
