# build_projeler.py tarafından çağrılır: sektör açılış sayfalarını üretir.
import json, os, re
from urllib.parse import quote
from PIL import Image


def build(SITE, E, page, projects):
    SEK = json.load(open('_kaynak/sektorler.json'))['sektorler']
    idx = open('index.html').read()
    PORT = json.loads(re.search(r'const PORTFOLIO=(\{.*?\});\n', idx, re.S).group(1))
    MED = {m['id']: m for m in PORT['media']}
    WORKS = {w['id']: w for w in PORT['works']}
    PROJ = {q['work_id']: q for q in projects}
    os.makedirs('sektorler', exist_ok=True)
    os.makedirs('assets/sektorler', exist_ok=True)
    is_vid = lambda p: bool(re.search(r'\.(mp4|mov|m4v|webm)$', p or '', re.I))

    def thumb(src, key):
        out = f'assets/sektorler/{key}.webp'
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(src):
            im = Image.open(src).convert('RGB')
            im.thumbnail((720, 900), Image.LANCZOS)
            im.save(out, quality=82)
        return '/' + out

    for sk in SEK:
        url = f'{SITE}/sektorler/{sk["slug"]}.html'
        cards = []
        for wid in sk['ornekler']:
            w, m = WORKS.get(wid), MED.get(wid)
            if not w or not m:
                print('  uyarı: portföyde yok', wid); continue
            vid = is_vid(m['path'])
            src = m.get('poster') if vid else m['path']
            if not src or not os.path.exists(src):
                print('  uyarı: görsel yok', wid); continue
            th = thumb(src, wid)
            pj = PROJ.get(wid)
            href = pj['path'] if pj else f'/portfoy.html#/calismalarim?tab=ai&amp;sector={w.get("category")}&amp;project={wid}'
            note = 'Bu çalışmada gerçek bir marka yer almaz. Yapay zekâ portföy çalışmasıdır.' if w.get('noBrand') else ('Videoda' if vid else 'Görselde') + ' yer alan marka ile resmî reklam veya iş birliği anlaşmam yoktur. Yapay zekâ portföy çalışmasıdır.'
            kind = 'reklam videosu' if vid else 'ürün görseli'
            play = '<span class="bd-proj-play" aria-hidden="true">▶</span>' if vid else ''
            meta = ('Video' if vid else 'Görsel') + (' · Proje sayfası' if pj else '')
            cta = 'Projeyi izle →' if pj else 'Portföyde aç →'
            cards.append(
                f'<a class="bd-proj-card" href="{href}"><span class="bd-proj-thumb"><img src="{th}" alt="{E(w["title"])} — {E(sk["ad"])} için yapay zekâ {kind}" loading="lazy" decoding="async">{play}</span>'
                f'<span class="bd-proj-card-meta">{meta}</span><strong>{E(w["title"])}</strong>'
                f'<small class="bd-sek-note">{E(note)}</small><span class="bd-proj-card-link">{cta}</span></a>')
        brief = f'{sk["ad"]} sektöründe faaliyet gösteriyorum, markam için teklif almak istiyorum.'
        teklif = E('/#/iletisim?service=' + quote(sk['teklif_hizmet']) + '&brief=' + quote(brief))
        uret = ''.join(f'<div class="bd-sv-card"><h3>{E(t)}</h3><p>{E(d)}</p></div>' for t, d in sk['uretimler'])
        dikkat = ''.join(f'<li>{E(t)}</li>' for t in sk['dikkat'])
        sss = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in sk['sss'])
        ad = E(sk['ad'])
        main = (
            '<main class="bd-sv bd-proj bd-sek">'
            f'<nav class="bd-proj-crumb" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a> / <a href="/hizmetlerim.html">Hizmetler</a> / <span aria-current="page">{ad}</span></nav>'
            '<section class="bd-sv-hero"><div class="bd-sv-hero-copy">'
            f'<p class="eyebrow">SEKTÖR · {E(sk["ad"].upper())}</p><h1>{E(sk["h1"])}</h1>'
            f'<p class="bd-service-lead">{E(sk["lead"])}</p>'
            '<ul class="bd-sv-facts"><li><strong>2–7 gün</strong><span>ortalama teslim</span></li><li><strong>1 revize dahil</strong><span>her projede</span></li>'
            '<li><strong>9:16 · 16:9 · 1:1</strong><span>her mecraya uygun</span></li><li><strong>Ücretsiz teklif</strong><span>proje bazlı fiyat</span></li></ul>'
            f'<div class="bd-sv-cta"><a class="bd-sv-btn" href="{teklif}">Markanız için teklif alın</a>'
            f'<a class="bd-sv-btn ghost" href="/portfoy.html#/calismalarim?tab=ai&amp;sector={sk["portfoy"]}">Bu sektördeki tüm işler</a></div>'
            '</div></section>'
            f'<section class="bd-sv-sec"><p class="eyebrow">NELER ÜRETİYORUM</p><h2>{ad} markaları için yapay zekâ içerikleri</h2><div class="bd-sv-grid4">{uret}</div></section>'
            f'<section class="bd-sv-sec"><p class="eyebrow">ÖRNEK ÇALIŞMALAR</p><h2>{ad} portföyünden seçmeler</h2><div class="bd-proj-grid">{"".join(cards)}</div></section>'
            f'<section class="bd-sv-sec"><p class="eyebrow">KALİTE</p><h2>Bu sektörde özellikle dikkat ettiklerim</h2><ul class="bd-proj-highlights">{dikkat}</ul>'
            '<p class="bd-proj-service">İlgili hizmetler: <a href="/ai-reklam.html">yapay zekâ reklam filmi</a> · <a href="/ai-urun-gorselleri.html">yapay zekâ ürün fotoğrafı</a> · <a href="/projeler/">video projeleri</a></p></section>'
            f'<section class="bd-sv-sec"><p class="eyebrow">SIKÇA SORULAN SORULAR</p><h2>{ad} için merak edilenler</h2><div class="bd-sv-faq">{sss}</div></section>'
            f'<section class="bd-sv-end"><h2>{ad} markanız için ilk içeriği planlayalım</h2><p>Ürününüzü ve hedefinizi anlatın; size özel kapsamı ve fiyatı ücretsiz teklifle birlikte ileteyim.</p>'
            f'<div class="bd-sv-cta"><a class="bd-sv-btn" href="{teklif}">Markanız için teklif alın</a><a class="bd-sv-btn ghost" href="/proje-planlayici.html">Projenizi planlayın</a></div></section>'
            '</main>')
        ld = [{"@context": "https://schema.org", "@type": "Service", "name": sk['h1'], "serviceType": sk['ad'] + ' için yapay zekâ reklam ve ürün görseli',
               "url": url, "areaServed": "TR", "description": sk['seo_desc'],
               "provider": {"@type": "Organization", "@id": SITE + "/#studio", "name": "Buse Digital AI Creative Studio", "url": SITE + "/"}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE + "/"},
                  {"@type": "ListItem", "position": 2, "name": "Hizmetler", "item": SITE + "/hizmetlerim.html"},
                  {"@type": "ListItem", "position": 3, "name": sk['ad'], "item": url}]},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                  {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in sk['sss']]}]
        css = '<style>.bd-sek-note{display:block;padding:0 16px;font-size:11px;line-height:1.45;color:#7A6E86}</style>'
        open(f'sektorler/{sk["slug"]}.html', 'w').write(page(sk['seo_title'], sk['seo_desc'], url, SITE + '/assets/og-busedigital.jpg', ld, main, css))
        print(f'sektorler/{sk["slug"]}.html', len(cards), 'örnek')
    open('assets/sektorler-map.js', 'w').write('window.BD_SECTOR_PAGES=' + json.dumps({**{sk['portfoy']: f'/sektorler/{sk["slug"]}.html' for sk in SEK}, 'hotel': '/oteller.html'}) + ';\n')
    return [(sk['ad'], f'/sektorler/{sk["slug"]}.html') for sk in SEK]
