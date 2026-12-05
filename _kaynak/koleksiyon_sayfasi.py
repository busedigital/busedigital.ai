# Premium koleksiyon tanıtım sayfası (ör. /yapay-zekayla-annelik.html). promptlar_sayfalari.build tarafından çağrılır.
# Veri: _kaynak/promptlar.json → "paketler" kaydı (sayfa, gorseller, bolumler, uzun_aciklama, neler_var, sss, fiyat, satin_al_url).
# Satın alma butonu yalnızca durum "satista" ve satin_al_url doluyken görünür; ödeme Shopier'de yapılır, sitede PDF yoktur.

ICONS = {
    "moon": '<path d="M70 22a34 34 0 1 0 28 52A28 28 0 0 1 70 22z"/><path d="M88 26l3 7 7 3-7 3-3 7-3-7-7-3 7-3z"/>',
    "bowl": '<path d="M20 58h80a40 40 0 0 1-80 0z"/><path d="M48 96h24"/><path d="M78 20c8 6 8 18 0 26"/><path d="M90 44l14-24"/>',
    "sprout": '<path d="M60 100V54"/><path d="M60 62c0-20-14-30-34-30 0 20 14 30 34 30z"/><path d="M60 54c0-18 12-28 32-28 0 18-12 28-32 28z"/><path d="M38 100h44"/>',
    "blocks": '<rect x="22" y="62" width="34" height="34" rx="4"/><rect x="62" y="62" width="34" height="34" rx="4"/><rect x="42" y="24" width="34" height="34" rx="4" transform="rotate(8 59 41)"/>',
    "shield": '<path d="M60 18l34 12v26c0 22-14 38-34 46-20-8-34-24-34-46V30z"/><path d="M60 76s-16-9-16-20a8 8 0 0 1 16-3 8 8 0 0 1 16 3c0 11-16 20-16 20z"/>',
    "heart": '<path d="M60 98S20 74 20 46a20 20 0 0 1 40-6 20 20 0 0 1 40 6c0 28-40 52-40 52z"/>',
    "clock": '<circle cx="60" cy="60" r="38"/><path d="M60 36v24l16 10"/>',
    "house": '<path d="M20 58L60 24l40 34"/><path d="M30 50v46h60V50"/><path d="M60 84s-12-7-12-15a6 6 0 0 1 12-2 6 6 0 0 1 12 2c0 8-12 15-12 15z"/>',
    "bag": '<rect x="22" y="40" width="76" height="56" rx="8"/><path d="M44 40V30a8 8 0 0 1 8-8h16a8 8 0 0 1 8 8v10"/><path d="M22 62h76"/>',
}


def icon(name):
    return (f'<svg viewBox="0 0 120 120" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="6" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS.get(name, ICONS["heart"])}</svg>')


def build(SITE, E, page, k, cat, free_prompts, css, cover):
    slug = k['sayfa']
    url = f'{SITE}/{slug}.html'
    img_dir = f'/assets/promptlar/{k["id"]}/'
    imgs = k.get('gorseller', [])
    on_sale = k.get('durum') == 'satista' and bool(k.get('satin_al_url'))
    price = k.get('fiyat')

    def buy_btn(cls='pk-btn'):
        if on_sale:
            return (f'<a class="{cls}" href="{E(k["satin_al_url"])}" target="_blank" rel="noopener">'
                    f'Shopier’den Satın Al{" · " + E(price) if price else ""} <span aria-hidden="true">↗</span></a>')
        return '<span class="pk-status pk-status-dark">Çok yakında satışta</span>'

    facts = [(str(k.get('adet', '')), 'kişisel asistan'), (str(len(k.get('bolumler', []))), 'bölüm'),
             (str(k.get('sayfa_sayisi', '')), 'sayfa'), (k.get('format', 'Dijital PDF'), '')]
    facts_html = ''.join(f'<li><strong>{E(a)}</strong>{" " + E(b) if b else ""}</li>' for a, b in facts if a)

    hero_img = (f'<div class="kp-hero-img"><img src="{img_dir}{imgs[0][0]}" alt="{E(imgs[0][1])}" width="1200" height="1200" fetchpriority="high"></div>'
                if imgs else '')
    gallery = ''.join(f'<figure><a href="{img_dir}{f}" target="_blank" rel="noopener"><img src="{img_dir}{f}" alt="{E(a)}" width="1200" height="1200" loading="lazy"></a></figure>'
                      for f, a in imgs[1:])
    desc_html = ''.join(f'<p>{E(x)}</p>' for x in k.get('uzun_aciklama', []))
    feats = ''.join(f'<li><h3>{E(a)}</h3><p>{E(b)}</p></li>' for a, b in k.get('neler_var', []))
    secs = ''
    for b in k.get('bolumler', []):
        items = ''.join(f'<li><span>{E(n)}</span>{E(t)}</li>' for n, t in b['promptlar'])
        secs += (f'<details class="kp-sec"><summary><span class="kp-ic">{icon(b["ikon"])}</span>'
                 f'<span class="kp-sec-t"><small>Bölüm {b["no"]} · {len(b["promptlar"])} asistan</small>{E(b["ad"])}</span></summary>'
                 f'<ol class="kp-plist">{items}</ol></details>')
    free = ''.join(f'<li><a href="{p["path"]}">{E(p["baslik"])} <span aria-hidden="true">→</span></a></li>' for p in free_prompts)
    free_html = (f'<section class="pk-sec kp-free"><p class="pk-eyebrow">ÜCRETSİZ DENEYİN</p><h2>Önce ücretsiz promptlarla tanışın</h2>'
                 f'<p>Koleksiyonun yaklaşımını görmek için Prompt Kütüphanesi’ndeki ücretsiz promptları hemen kullanabilirsiniz.</p><ul class="kp-free-list">{free}</ul></section>'
                 if free else '')
    sss = k.get('sss', [])
    faq_html = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in sss)

    main = f'''<main class="bd-sv pk kp">
<nav class="pk-crumb" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a> / <a href="/prompt-kutuphanesi.html">Prompt Kütüphanesi</a> / <span aria-current="page">{E(k["ad"])}</span></nav>
<section class="kp-hero" aria-labelledby="kp-title">
<div class="kp-hero-copy"><p class="pk-eyebrow pk-eyebrow-light">PREMIUM KOLEKSİYON · {E(cat[k["kategori"]]["ad"]).upper()}</p>
<h1 id="kp-title">{E(k["ad"])}</h1><p class="kp-sub">{E(k["altbaslik"])}</p>
<p class="kp-lead">{E(k["aciklama"])}</p>
<ul class="kp-facts">{facts_html}</ul>
<div class="kp-actions">{buy_btn()}<a class="pk-btn pk-btn-outline-light" href="#icerik">İçeriğe göz at ↓</a></div>
<p class="kp-note">{E(k["fiyat_notu"]) + ": " + E(price) + " · " if on_sale and price and k.get("fiyat_notu") else ""}Ödeme Shopier üzerinden güvenle yapılır. Kişisel kullanım içindir.</p></div>
{hero_img}
</section>

<section class="pk-sec kp-desc"><p class="pk-eyebrow">KOLEKSİYON HAKKINDA</p><h2>Yorgun annelere gerçekten yardım eden asistanlar</h2>{desc_html}</section>

{'<section class="pk-sec"><p class="pk-eyebrow">GÖRSELLER</p><h2>Koleksiyona yakından bakın</h2><div class="kp-gallery">' + gallery + '</div></section>' if gallery else ''}

<section class="pk-sec"><p class="pk-eyebrow">NELER VAR?</p><h2>Her asistanda sizi neler bekliyor?</h2><ul class="kp-feats">{feats}</ul></section>

<section class="pk-sec" id="icerik"><p class="pk-eyebrow">İÇERİK</p><h2>{len(k.get("bolumler", []))} bölüm, {k.get("adet", "")} asistan</h2>
<p class="pk-muted">Bir bölüme dokunarak içindeki asistanların adlarını görebilirsiniz.</p><div class="kp-secs">{secs}</div></section>

<section class="pk-sec"><p class="pk-eyebrow">NASIL ÇALIŞIR</p><h2>Üç adımda kişisel asistanınız</h2>
<ol class="pk-steps"><li><span>1</span><h3>Formu doldurun</h3><p>Bebeğinizin yaşını, düzenini ve kendi koşullarınızı köşeli parantezlere yazın; bilmediklerinizi boş bırakın.</p></li>
<li><span>2</span><h3>Sohbete yapıştırın</h3><p>ChatGPT, Claude veya Gemini’de yeni bir sohbet açıp promptu gönderin; asistan size özel çalışmaya başlar.</p></li>
<li><span>3</span><h3>Komutlarla devam edin</h3><p>KAYIT, HAFTALIK, ÖZET gibi komutlarla aynı sohbette her gün kaldığınız yerden sürdürün.</p></li></ol></section>

<section class="kp-cta"><div><p class="pk-eyebrow pk-eyebrow-light">TAM SET · TEK DOSYA</p><h2>{E(k["ad"])}</h2><p>{E(k["altbaslik"])} · {E(str(k.get("sayfa_sayisi", "")))} sayfa · {E(k.get("format", "Dijital PDF"))}</p></div>
<div class="kp-cta-act">{buy_btn('pk-btn pk-btn-light')}</div></section>

{free_html}

<aside class="pk-warn" role="note"><strong>Sağlık ve güvenlik açıklaması</strong><p>{E(k.get("uyari", ""))}</p></aside>

<section class="pk-sec"><p class="pk-eyebrow">SIKÇA SORULAN SORULAR</p><h2>{E(k["ad"])} hakkında</h2><div class="pk-faq">{faq_html}</div></section>

<p class="kp-copy">© 2026 Buse Digital AI Creative Studio — Tüm hakları saklıdır. Koleksiyonun içeriği izinsiz kopyalanamaz, çoğaltılamaz, paylaşılamaz ve satılamaz.</p>
</main>'''

    og_rel = f'assets/promptlar/{k["id"]}-og.jpg'
    cover('Premium Koleksiyon', f'{k["ad"]}: {k["altbaslik"]}', og_rel)
    og = SITE + '/' + og_rel
    product = {"@type": "Product", "@id": url + "#product", "name": k['ad'], "description": k['seo_aciklama'],
               "image": [SITE + img_dir + f for f, _ in imgs] or [og], "category": "Dijital ürün · Yapay zekâ promptları",
               "brand": {"@type": "Brand", "name": "Buse Digital AI Creative Studio"}, "url": url}
    if on_sale and price:
        num = ''.join(ch for ch in str(price) if ch.isdigit() or ch in ',.').replace('.', '').replace(',', '.')
        if num:
            product["offers"] = {"@type": "Offer", "url": k['satin_al_url'], "price": num, "priceCurrency": "TRY",
                                 "availability": "https://schema.org/InStock"}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": k['seo_baslik'], "description": k['seo_aciklama'],
         "inLanguage": "tr-TR", "isPartOf": {"@id": SITE + "/#website"}, "primaryImageOfPage": og,
         "keywords": ', '.join(k.get('anahtar_kelimeler', [])), "mainEntity": {"@id": url + "#product"}},
        product,
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in sss]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Prompt Kütüphanesi", "item": SITE + "/prompt-kutuphanesi.html"},
            {"@type": "ListItem", "position": 3, "name": k['ad'], "item": url}]}]}
    out = page(k['seo_baslik'], k['seo_aciklama'], url, og, ld, main, css)
    open(slug + '.html', 'w').write(out)
    print('koleksiyon sayfası:', slug + '.html', '(satışta)' if on_sale else '(yakında)')
