# Prompt Kütüphanesi üreticisi. build_projeler.py tarafından çağrılır (site haritası da orada güncellenir).
#
# YENİ PROMPT EKLEMEK:
#   1) _kaynak/promptlar.json içindeki "promptlar" listesine bir kayıt ekleyin (slug, baslik, kategori, erisim ...).
#   2) Prompt metnini _kaynak/promptlar/<slug>.txt dosyasına aynen yapıştırın (metin olduğu gibi yayınlanır).
#   3) python3 _kaynak/build_projeler.py  → kütüphane, prompt sayfası, kapak görseli ve site haritası güncellenir.
# Metin dosyası boşsa ya da yoksa sayfa "metin yakında" olarak, arama motorlarına kapalı (noindex) üretilir.
# erisim: "ucretsiz" | "premium". Premium kayıtta "satin_al_url" doluysa satın alma butonu çıkar (ödeme entegrasyonu yok).
import json, os, re, html, urllib.parse

DATA = '_kaynak/promptlar.json'
TXT = '_kaynak/promptlar/'
CSS_V = '20261205c'
EDITOR = 'Buse Vatansever'
PID = 'https://busedigitalstudio.com/hakkimda.html#buse-vatansever'


def build(SITE, E, page):
    d = json.load(open(DATA))
    cats = d['kategoriler']; cat = {c['id']: c for c in cats}
    prompts = [dict(p) for p in d['promptlar']]
    for p in prompts:
        f = TXT + p.get('metin_dosyasi', p['slug'] + '.txt')
        p['metin'] = open(f, encoding='utf-8').read().strip('\n') if os.path.exists(f) else ''
        p['hazir'] = bool(p['metin'].strip())
        p['url'] = f"{SITE}/{p['slug']}.html"; p['path'] = f"/{p['slug']}.html"
        assert p['kategori'] in cat, p['slug']
    count = {c['id']: sum(1 for p in prompts if p['kategori'] == c['id']) for c in cats}
    css = f'<link rel="stylesheet" href="/assets/prompt-kutuphanesi.css?v={CSS_V}">'
    lib_url = SITE + '/prompt-kutuphanesi.html'

    def badges(p):
        b = [f'<span class="pk-badge {"pk-free" if p["erisim"] == "ucretsiz" else "pk-prem"}">{"Ücretsiz" if p["erisim"] == "ucretsiz" else "Premium"}</span>']
        if p.get('kisisellestirilebilir'):
            b.append('<span class="pk-badge pk-soft">Kişiselleştirilebilir</span>')
        for t in p.get('etiketler', []):
            if t not in ('Ücretsiz', 'Premium', 'Kişiselleştirilebilir'):
                b.append(f'<span class="pk-badge pk-soft">{E(t)}</span>')
        return ''.join(b)

    def card(p, h='h3'):
        search = ' '.join([p['baslik'], p.get('kart_aciklama', ''), cat[p['kategori']]['ad'], ' '.join(p.get('etiketler', [])), ' '.join(p.get('anahtar_kelimeler', []))])
        tools = ''.join(f'<li>{E(t)}</li>' for t in p.get('araclar', []))
        return (f'<article class="pk-card" data-cat="{p["kategori"]}" data-access="{p["erisim"]}" data-search="{E(search)}">'
                f'<p class="pk-card-cat">{E(cat[p["kategori"]]["ad"])}</p>'
                f'<{h} class="pk-card-title"><a href="{p["path"]}">{E(p["baslik"])}</a></{h}>'
                f'<p class="pk-card-desc">{E(p.get("kart_aciklama") or p["altbaslik"])}</p>'
                f'<div class="pk-badges">{badges(p)}</div>'
                f'<div class="pk-tools"><span>Kullanılabilecek araçlar</span><ul>{tools}</ul></div>'
                f'<a class="pk-btn" href="{p["path"]}" aria-label="{E(p["baslik"])} promptunu incele">Promptu İncele <span aria-hidden="true">→</span></a></article>')

    # ------------------------------------------------------------ Kütüphane sayfası
    chips = (f'<button type="button" class="pk-chip" data-cat="tumu" aria-pressed="true">Tümü <span>{len(prompts)}</span></button>' +
             ''.join(f'<button type="button" class="pk-chip" data-cat="{c["id"]}" aria-pressed="false">{E(c["ad"])} '
                     f'<span>{count[c["id"]] if count[c["id"]] else "Yakında"}</span></button>' for c in cats))
    tiles = ''.join(f'<li><button type="button" class="pk-tile{"" if count[c["id"]] else " pk-tile-soon"}" data-cat="{c["id"]}">'
                    f'<span class="pk-tile-top"><strong>{E(c["ad"])}</strong>'
                    f'{"" if count[c["id"]] else "<b class=pk-soon-badge>Yakında</b>"}</span>'
                    f'<span>{E(c["aciklama"])}</span>'
                    f'{"<em>" + str(count[c["id"]]) + " prompt</em>" if count[c["id"]] else ""}</button></li>' for c in cats)
    cards = ''.join(card(p) for p in sorted(prompts, key=lambda x: x.get('tarih', ''), reverse=True))
    packs = ''
    for k in d.get('paketler', []):
        buy = (f'<a class="pk-btn pk-btn-light" href="{E(k["satin_al_url"])}" target="_blank" rel="noopener">Satın al{" · " + E(k["fiyat"]) if k.get("fiyat") else ""}</a>'
               if k.get('durum') == 'satista' and k.get('satin_al_url') else '<span class="pk-status">Yakında</span>')
        more = (f'<a class="pk-btn pk-btn-light" href="/{k["sayfa"]}.html">Koleksiyonu İncele <span aria-hidden="true">→</span></a>' if k.get('sayfa') else '')
        if k.get('sayfa') and k.get('durum') == 'satista' and k.get('satin_al_url'):
            buy = (f'<a class="pk-btn pk-btn-outline-light" href="{E(k["satin_al_url"])}" target="_blank" rel="noopener">Shopier’den Satın Al{" · " + E(k["fiyat"]) if k.get("fiyat") else ""}</a>')
        img = (f'<a class="pk-pack-img" href="/{k["sayfa"]}.html" tabindex="-1" aria-hidden="true"><img src="/assets/promptlar/{k["id"]}/{k["gorseller"][0][0]}" alt="" width="1200" height="1200" loading="lazy"></a>'
               if k.get('gorseller') and k.get('sayfa') else f'<div class="pk-pack-num" aria-hidden="true">{k.get("adet", "")}</div>')
        packs += (f'<section class="pk-pack{" pk-pack-has-img" if k.get("gorseller") else ""}" id="{k["id"]}" aria-labelledby="{k["id"]}-t">{img}'
                  f'<div class="pk-pack-copy"><p class="pk-eyebrow pk-eyebrow-light">PREMIUM KOLEKSİYON · {E(cat[k["kategori"]]["ad"]).upper()}</p>'
                  f'<h2 id="{k["id"]}-t">{E(k["ad"])}</h2><p class="pk-pack-sub">{E(k["altbaslik"])}</p><p>{E(k["aciklama"])}</p>'
                  f'<div class="pk-pack-actions">{more}{buy}</div></div></section>')
    faq = [('Promptlar ücretsiz mi?', 'Kütüphanedeki “Ücretsiz” etiketli promptları dilediğiniz kadar kopyalayıp kullanabilirsiniz. “Premium” etiketli promptlar ve koleksiyonlar ileride ayrıca satışa sunulacaktır.'),
           ('Promptları hangi yapay zekâ araçlarında kullanabilirim?', 'Promptlar ChatGPT başta olmak üzere Gemini, Claude ve Copilot gibi sohbet tabanlı yapay zekâ araçlarında kullanılabilir. Her kartta önerilen araçlar belirtilir.'),
           ('Kişiselleştirilebilir prompt ne demek?', 'Prompt içinde sizin doldurmanız gereken boş alanlar bulunur. Bu alanlara kendi bilgilerinizi yazdığınızda yapay zekâ size özel bir sonuç üretir.'),
           ('Kişisel bilgilerimi yazarken nelere dikkat etmeliyim?', 'Yalnızca gerekli bilgileri yazın; kimlik numarası, adres veya hassas sağlık bilgileri gibi verileri paylaşmayın. Yapay zekâ çıktılarını her zaman kendi değerlendirmenizle birlikte kullanın.')]
    faq_html = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faq)
    title = 'Prompt Kütüphanesi: Türkçe ChatGPT Prompt Örnekleri | Buse Digital'
    desc = 'Türkçe yapay zekâ promptları: kopyalayıp kendi bilgilerinize göre düzenleyebileceğiniz ücretsiz ve kişiselleştirilebilir ChatGPT prompt örnekleri.'
    main = f'''<main class="bd-sv pk">
<nav class="pk-crumb" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a> / <span aria-current="page">Prompt Kütüphanesi</span></nav>
<section class="pk-hero"><p class="pk-eyebrow">PROMPT KÜTÜPHANESİ</p>
<h1>Yapay Zekâyı Hayatına Dahil Et.</h1>
<p class="pk-lead">Günlük yaşamdan profesyonel iş hayatına, ihtiyaçlarınıza göre kişiselleştirebileceğiniz, özenle hazırlanmış yapay zekâ promptlarını keşfedin. Kopyalayın, kendi bilgilerinize göre düzenleyin ve hemen kullanmaya başlayın.</p>
<ul class="pk-facts"><li><strong>{len(prompts)}</strong> prompt</li><li><strong>{len(cats)}</strong> kategori</li><li><strong>Türkçe</strong> ve kişiselleştirilebilir</li></ul></section>

<section class="pk-library" aria-label="Promptlar">
<div class="pk-tools-bar">
<label class="pk-search"><span class="pk-sr">Prompt ara</span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input type="search" id="pk-q" placeholder="Prompt ara: uyku, sosyal medya, özgeçmiş…" autocomplete="off"></label>
<div class="pk-seg" role="group" aria-label="Erişim türü"><button type="button" class="pk-seg-btn" data-access="tumu" aria-pressed="true">Tümü</button><button type="button" class="pk-seg-btn" data-access="ucretsiz" aria-pressed="false">Ücretsiz Promptlar</button><button type="button" class="pk-seg-btn" data-access="premium" aria-pressed="false">Premium Promptlar</button></div>
</div>
<div class="pk-chips" role="group" aria-label="Kategoriler">{chips}</div>
<p class="pk-count" id="pk-count" role="status" aria-live="polite">{len(prompts)} prompt gösteriliyor</p>
<div class="pk-grid" id="pk-grid">{cards}</div>
<div class="pk-empty" id="pk-empty" hidden><strong id="pk-empty-t">Bu alanda promptlar yakında.</strong><p>Yeni promptlar düzenli olarak ekleniyor. Diğer kategorilere göz atabilirsiniz.</p><button type="button" class="pk-btn pk-btn-ghost" id="pk-reset">Tüm promptları göster</button></div>
</section>

<section class="pk-sec"><p class="pk-eyebrow">KATEGORİLER</p><h2>Hangi alanda destek arıyorsunuz?</h2><ul class="pk-tiles">{tiles}</ul></section>

<section class="pk-sec"><p class="pk-eyebrow">NASIL KULLANILIR</p><h2>Üç adımda kendi promptunuz</h2>
<ol class="pk-steps"><li><span>1</span><h3>Seçin</h3><p>İhtiyacınıza uygun promptu kategoriye göre ya da arayarak bulun.</p></li><li><span>2</span><h3>Kopyalayın ve düzenleyin</h3><p>Tek tıkla kopyalayın, boş alanlara kendi bilgilerinizi yazın.</p></li><li><span>3</span><h3>Kullanın</h3><p>ChatGPT ya da sevdiğiniz yapay zekâ aracına yapıştırın; sonucu birlikte geliştirin.</p></li></ol></section>

{packs}

<section class="pk-sec"><p class="pk-eyebrow">SIKÇA SORULAN SORULAR</p><h2>Prompt kütüphanesi hakkında</h2><div class="pk-faq">{faq_html}</div></section>
</main>
<script>{LIB_JS}</script>'''
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": lib_url + "#page", "url": lib_url, "name": "Prompt Kütüphanesi", "description": desc, "inLanguage": "tr-TR",
         "isPartOf": {"@id": SITE + "/#website"}, "publisher": {"@id": SITE + "/#studio"}, "editor": {"@id": PID},
         "keywords": "ChatGPT prompt örnekleri, Türkçe yapay zekâ promptları, ücretsiz ChatGPT promptları, kişiselleştirilebilir yapay zekâ promptları",
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(prompts),
                        "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": p['url'], "name": p['baslik']} for i, p in enumerate(prompts)]}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE + "/"},
                                                         {"@type": "ListItem", "position": 2, "name": "Prompt Kütüphanesi", "item": lib_url}]}]}
    og = SITE + '/assets/promptlar/prompt-kutuphanesi-og.jpg'
    cover('Prompt Kütüphanesi', 'Yapay Zekâyı Hayatına Dahil Et.', 'assets/promptlar/prompt-kutuphanesi-og.jpg')
    out = page(title, desc, lib_url, og, ld, main, css)
    open('prompt-kutuphanesi.html', 'w').write(out)

    # ------------------------------------------------------------ Prompt detay sayfaları
    for p in prompts:
        c = cat[p['kategori']]
        others = [o for o in prompts if o['slug'] != p['slug']]
        others.sort(key=lambda o: (o['kategori'] != p['kategori'], o.get('tarih', '')), reverse=False)
        rel = ''.join(card(o, 'h3') for o in others[:3])
        rel_html = (f'<div class="pk-grid">{rel}</div>' if rel else
                    f'<p class="pk-muted">{E(c["ad"])} ve diğer kategorilerdeki yeni promptlar çok yakında burada.</p>')
        tools = ', '.join(p.get('araclar', []))
        share_url = urllib.parse.quote(p['url'], safe='')
        share_t = urllib.parse.quote(p['baslik'], safe='')
        if p['hazir']:
            shown = E(p['metin'])
            shown = re.sub(r'(\[[^\]\n]{1,80}\])', r'<mark>\1</mark>', shown)
            prompt_block = (f'<div class="pk-prompt" id="tam-metin"><div class="pk-prompt-head"><h2>Tam prompt metni</h2>'
                            f'<div class="pk-actions"><button type="button" class="pk-btn" id="pk-copy">Promptu Kopyala</button>'
                            f'<button type="button" class="pk-btn pk-btn-ghost" id="pk-gpt">ChatGPT’de Aç</button></div></div>'
                            f'<pre class="pk-pre" id="pk-text" tabindex="0">{shown}</pre>'
                            f'<p class="pk-muted">İpucu: Promptu yapıştırdıktan sonra boş alanları kendi bilgilerinizle doldurun.</p></div>'
                            f'<textarea id="pk-raw" hidden>{E(p["metin"])}</textarea>')
        else:
            prompt_block = ('<div class="pk-prompt pk-prompt-wait" id="tam-metin"><h2>Tam prompt metni</h2>'
                            '<p>Prompt metni hazırlanıyor ve çok yakında bu sayfada olacak. Kopyalama ve ChatGPT’de açma butonları metin eklendiğinde burada görünecek.</p></div>')
        warn = (f'<aside class="pk-warn" role="note"><strong>Yasal ve sağlık açıklaması</strong><p>{E(p["uyari"])}</p></aside>' if p.get('uyari') else '')
        packs_by_id = {k['id']: k for k in d.get('paketler', [])}
        info = list(p.get('bilgiler', []))
        if p.get('koleksiyon') in packs_by_id:
            k = packs_by_id[p['koleksiyon']]
            info.insert(0, ['Koleksiyon', f'<a href="{"/" + k["sayfa"] + ".html" if k.get("sayfa") else "/prompt-kutuphanesi.html#" + k["id"]}">{E(k["ad"])}</a>'])
        info_html = ''.join(f'<div><dt>{E(a)}</dt><dd>{b if b.startswith("<a ") else E(b)}</dd></div>' for a, b in info)
        info_html = f'<dl class="pk-info">{info_html}</dl>' if info_html else ''
        kimler = ''.join(f'<li>{E(x)}</li>' for x in p.get('kimler', []))
        nasil = ''.join(f'<li>{E(x)}</li>' for x in p.get('nasil', []))
        main = f'''<main class="bd-sv pk pk-detail">
<nav class="pk-crumb" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a> / <a href="/prompt-kutuphanesi.html">Prompt Kütüphanesi</a> / <a href="/prompt-kutuphanesi.html?kategori={c["id"]}">{E(c["ad"])}</a></nav>
<header class="pk-hero pk-hero-detail"><p class="pk-eyebrow">{E(c["ad"]).upper()} · PROMPT</p>
<h1>{E(p["baslik"])}</h1><p class="pk-lead">{E(p["altbaslik"])}</p>
<div class="pk-badges">{badges(p)}</div>
<p class="pk-meta">Kullanılabilecek araçlar: <strong>{E(tools)}</strong> · Hazırlayan: <a href="/hakkimda.html">{EDITOR}</a></p>
{info_html}
{'<a class="pk-btn" href="#tam-metin">Prompta git ↓</a>' if p['hazir'] else ''}</header>

<div class="pk-detail-grid">
<section class="pk-sec pk-sec-tight"><h2>Prompt ne işe yarar?</h2><p>{E(p["ne_ise_yarar"])}</p></section>
<section class="pk-sec pk-sec-tight"><h2>Kimler kullanabilir?</h2><ul class="pk-list">{kimler}</ul></section>
<section class="pk-sec pk-sec-tight"><h2>Nasıl kullanılır?</h2><ol class="pk-list pk-list-num">{nasil}</ol></section>
</div>
{prompt_block}
{warn}
<section class="pk-sec pk-share" aria-label="Paylaş"><h2>Bu promptu paylaşın</h2><div class="pk-share-row">
<button type="button" class="pk-btn pk-btn-ghost" id="pk-share-native" hidden>Paylaş</button>
<a class="pk-sbtn" href="https://twitter.com/intent/tweet?url={share_url}&amp;text={share_t}" target="_blank" rel="noopener">X</a>
<a class="pk-sbtn" href="https://www.facebook.com/sharer/sharer.php?u={share_url}" target="_blank" rel="noopener">Facebook</a>
<a class="pk-sbtn" href="https://www.linkedin.com/sharing/share-offsite/?url={share_url}" target="_blank" rel="noopener">LinkedIn</a>
<a class="pk-sbtn" href="https://www.pinterest.com/pin/create/button/?url={share_url}&amp;description={share_t}" target="_blank" rel="noopener">Pinterest</a>
<button type="button" class="pk-sbtn" id="pk-link">Bağlantıyı kopyala</button></div></section>

<section class="pk-sec"><p class="pk-eyebrow">DİĞER PROMPTLAR</p><h2>Keşfetmeye devam edin</h2>{rel_html}
<p><a class="pk-btn pk-btn-ghost" href="/prompt-kutuphanesi.html">Tüm prompt kütüphanesine git →</a></p></section>
</main>
<div class="pk-toast" id="pk-toast" role="status" aria-live="polite"></div>
<script>{DETAIL_JS}</script>'''
        img_rel = f'assets/promptlar/{p["slug"]}-og.jpg'
        cover(c['ad'], p['baslik'], img_rel)
        og = SITE + '/' + img_rel
        ldp = {"@context": "https://schema.org", "@graph": [
            {"@type": "WebPage", "@id": p['url'] + "#page", "url": p['url'], "name": p['seo_baslik'], "description": p['seo_aciklama'], "inLanguage": "tr-TR",
             "isPartOf": {"@id": SITE + "/#website"}, "breadcrumb": {"@id": p['url'] + "#crumbs"}, "primaryImageOfPage": og},
            {"@type": "CreativeWork", "@id": p['url'] + "#prompt", "name": p['baslik'], "headline": p['baslik'], "description": p['altbaslik'], "url": p['url'],
             "genre": "Yapay zekâ promptu", "about": c['ad'], "inLanguage": "tr-TR", "isAccessibleForFree": p['erisim'] == 'ucretsiz',
             "keywords": ', '.join(p.get('anahtar_kelimeler', [])), "image": og, "datePublished": p.get('tarih'), "dateModified": p.get('tarih'),
             "author": {"@type": "Person", "@id": PID, "name": EDITOR, "url": SITE + "/hakkimda.html"}, "publisher": {"@id": SITE + "/#studio"},
             "isPartOf": {"@id": lib_url + "#page"}, "mainEntityOfPage": {"@id": p['url'] + "#page"}},
            {"@type": "BreadcrumbList", "@id": p['url'] + "#crumbs", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Prompt Kütüphanesi", "item": lib_url},
                {"@type": "ListItem", "position": 3, "name": p['baslik'], "item": p['url']}]}]}
        out = page(p['seo_baslik'], p['seo_aciklama'], p['url'], og, ldp, main, css)
        out = out.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">', 1)
        if not p['hazir']:
            out = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex,follow">', out, count=1)
        open(p['slug'] + '.html', 'w').write(out)
    print('prompt kütüphanesi:', len(prompts), 'prompt;', sum(p['hazir'] for p in prompts), 'metni hazır')
    import koleksiyon_sayfasi
    for k in d.get('paketler', []):
        if k.get('sayfa'):
            koleksiyon_sayfasi.build(SITE, E, page, k, cat, [p for p in prompts if p.get('koleksiyon') == k['id'] and p['hazir']], css, cover)


def cover(label, title, path):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except Exception:
        return
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), (22, 35, 56)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 18, H), fill=(118, 97, 143))
    for k in range(7):
        d.ellipse((880 + k * 22, -140 + k * 30, 1380 - k * 22, 360 - k * 30), outline=(103 + k * 6, 88 + k * 6, 121 + k * 8), width=2)
    SER = '/usr/share/fonts/truetype/google-fonts/ofl/gelasio/Gelasio[wght].ttf'; INT = '/usr/share/fonts/opentype/inter/Inter-'
    def ser(sz):
        f = ImageFont.truetype(SER, sz)
        try: f.set_variation_by_axes([600])
        except Exception: pass
        return f
    d.text((80, 90), 'BUSE DIGITAL · PROMPT KÜTÜPHANESİ', font=ImageFont.truetype(INT + 'Medium.otf', 20), fill=(227, 216, 238))
    f = ser(64); words = title.split(); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) > 960 and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    y = 180
    for ln in lines[:4]:
        d.text((80, y), ln, font=f, fill=(255, 255, 255)); y += 80
    lf = ImageFont.truetype(INT + 'SemiBold.otf', 24); tw = d.textlength(label, font=lf)
    d.rounded_rectangle((80, y + 30, 80 + tw + 44, y + 30 + 50), 25, fill=(227, 216, 238))
    d.text((102, y + 41), label, font=lf, fill=(103, 88, 121))
    d.text((80, H - 70), 'busedigitalstudio.com', font=ImageFont.truetype(INT + 'Medium.otf', 22), fill=(242, 243, 241))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, quality=86)


LIB_JS = r'''(function(){
var g=document.getElementById('pk-grid');if(!g)return;
var cards=[].slice.call(g.querySelectorAll('.pk-card')),q=document.getElementById('pk-q'),cnt=document.getElementById('pk-count'),
emp=document.getElementById('pk-empty'),empT=document.getElementById('pk-empty-t'),
chips=[].slice.call(document.querySelectorAll('.pk-chip')),segs=[].slice.call(document.querySelectorAll('.pk-seg-btn'));
var st={cat:'tumu',acc:'tumu',q:''};
function norm(s){return (s||'').toLocaleLowerCase('tr').normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/ı/g,'i');}
cards.forEach(function(c){c._s=norm(c.getAttribute('data-search'));});
function sync(){chips.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-cat')===st.cat?'true':'false');});
segs.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-access')===st.acc?'true':'false');});}
function apply(push){var words=norm(st.q).split(/\s+/).filter(Boolean),n=0;
cards.forEach(function(c){var ok=(st.cat==='tumu'||c.getAttribute('data-cat')===st.cat)&&(st.acc==='tumu'||c.getAttribute('data-access')===st.acc)&&words.every(function(w){return c._s.indexOf(w)>-1;});
c.hidden=!ok;if(ok)n++;});
cnt.textContent=n+' prompt gösteriliyor';emp.hidden=n>0;
if(!n){empT.textContent=st.q?'Aramanıza uygun prompt bulunamadı.':(st.acc==='premium'?'Premium promptlar yakında.':'Bu kategoride promptlar yakında.');}
sync();
if(push&&history.replaceState){var u=new URLSearchParams();if(st.cat!=='tumu')u.set('kategori',st.cat);if(st.acc!=='tumu')u.set('erisim',st.acc);if(st.q)u.set('q',st.q);
var s=u.toString();history.replaceState(null,'',location.pathname+(s?'?'+s:''));}}
chips.forEach(function(b){b.addEventListener('click',function(){st.cat=b.getAttribute('data-cat');apply(true);});});
segs.forEach(function(b){b.addEventListener('click',function(){st.acc=b.getAttribute('data-access');apply(true);});});
[].slice.call(document.querySelectorAll('.pk-tile')).forEach(function(b){b.addEventListener('click',function(){st.cat=b.getAttribute('data-cat');apply(true);
var t=document.querySelector('.pk-library');if(t)t.scrollIntoView({behavior:'smooth',block:'start'});});});
var tm;q.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(function(){st.q=q.value.trim();apply(true);},120);});
document.getElementById('pk-reset').addEventListener('click',function(){st={cat:'tumu',acc:'tumu',q:''};q.value='';apply(true);});
var p=new URLSearchParams(location.search);
if(p.get('kategori')&&chips.some(function(b){return b.getAttribute('data-cat')===p.get('kategori');}))st.cat=p.get('kategori');
if(p.get('erisim')==='ucretsiz'||p.get('erisim')==='premium')st.acc=p.get('erisim');
if(p.get('q')){st.q=p.get('q');q.value=st.q;}
apply(false);})();'''

DETAIL_JS = r'''(function(){
var t=document.getElementById('pk-toast'),tm;
function toast(m){if(!t)return;t.textContent=m;t.classList.add('on');clearTimeout(tm);tm=setTimeout(function(){t.classList.remove('on');},2600);}
function copy(s){if(navigator.clipboard&&window.isSecureContext){return navigator.clipboard.writeText(s).then(function(){return true;},function(){return fb(s);});}return Promise.resolve(fb(s));}
function fb(s){var a=document.createElement('textarea');a.value=s;a.setAttribute('readonly','');a.style.position='fixed';a.style.top='-1000px';document.body.appendChild(a);a.select();a.setSelectionRange(0,a.value.length);var ok=false;try{ok=document.execCommand('copy');}catch(e){}document.body.removeChild(a);return ok;}
var raw=document.getElementById('pk-raw'),text=raw?raw.value:'';
var c=document.getElementById('pk-copy');
if(c)c.addEventListener('click',function(){copy(text).then(function(ok){toast(ok?'Prompt kopyalandı!':'Kopyalanamadı. Metni seçip kopyalayabilirsiniz.');if(ok){c.textContent='Kopyalandı ✓';setTimeout(function(){c.textContent='Promptu Kopyala';},2200);}});});
var g=document.getElementById('pk-gpt');
if(g)g.addEventListener('click',function(){var w=window.open('about:blank','_blank');copy(text).then(function(ok){
var u=text.length<6000?'https://chatgpt.com/?q='+encodeURIComponent(text):'https://chatgpt.com/';
if(w){w.opener=null;w.location.href=u;}else{location.href=u;}toast(ok?'Prompt kopyalandı! ChatGPT açılıyor…':'ChatGPT açılıyor…');});});
var l=document.getElementById('pk-link');
if(l)l.addEventListener('click',function(){copy(location.href.split('#')[0]).then(function(ok){toast(ok?'Bağlantı kopyalandı!':'Bağlantı kopyalanamadı.');});});
var n=document.getElementById('pk-share-native');
if(n&&navigator.share){n.hidden=false;n.addEventListener('click',function(){navigator.share({title:document.title,url:location.href.split('#')[0]}).catch(function(){});});}
})();'''
