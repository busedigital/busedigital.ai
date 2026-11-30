# build_projeler.py tarafından çağrılır: proje planlayıcı ve karşılaştırma sayfası + bülten kutusu.
import json, re

NEWSLETTER = ('<section class="bd-sv-sec bd-nl" id="bulten"><div class="bd-nl-box"><div><p class="eyebrow">AYLIK BÜLTEN</p>'
              '<h2>Ayda bir e-posta: yapay zekâ ile reklam fikirleri</h2>'
              '<p>Yeni çalışmalarım, sektörlere göre içerik fikirleri ve yapay zekâ reklamcılığındaki gelişmeler. Ayda en fazla bir e-posta; istediğiniz zaman ayrılabilirsiniz.</p></div>'
              '<form class="bd-nl-form" novalidate><label class="bd-sr" for="bd-nl-email">E-posta adresiniz</label>'
              '<div class="bd-nl-row"><input id="bd-nl-email" type="email" name="email" placeholder="E-posta adresiniz" autocomplete="email" required><button type="submit" class="bd-sv-btn">Kaydol</button></div>'
              '<input type="text" name="_honey" tabindex="-1" autocomplete="off" class="bd-sr" aria-hidden="true">'
              '<label class="bd-nl-consent"><input type="checkbox" required> <span><a href="/kvkk.html">KVKK Aydınlatma Metni</a>’ni okudum, aylık bülten için e-posta almayı kabul ediyorum.</span></label>'
              '<p class="bd-nl-msg" role="status" aria-live="polite"></p></form></div></section>')

NL_CSS = ('<style id="bd-nl-css">.bd-sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}'
          '.bd-nl-box{display:grid;grid-template-columns:1.1fr .9fr;gap:28px;align-items:center;background:#F1EBF6;border:1px solid #E3D8EE;border-radius:22px;padding:28px}'
          '.bd-nl-box h2{font-size:clamp(20px,2.2vw,26px)!important}.bd-nl-row{display:flex;gap:10px}'
          '.bd-nl-row input{flex:1;min-height:48px;border:1px solid #D9CCE6;border-radius:999px;padding:0 18px;font:inherit;background:#fff}'
          '.bd-nl-consent{display:flex;gap:8px;align-items:flex-start;font-size:12.5px;color:#6B5F78;margin-top:10px;line-height:1.5}.bd-nl-consent a{color:#5F4B78}'
          '.bd-nl .bd-sv-btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 24px;border:0;border-radius:999px;background:#76618F;color:#fff!important;font-weight:700;font-size:15px;cursor:pointer}.bd-nl .eyebrow{color:#76618F;font-size:12px;letter-spacing:.16em}.bd-nl h2{color:#5F4B78;margin:0 0 8px}.bd-nl p{color:#4A4155;line-height:1.6}'
          '.bd-nl-msg{font-size:13px;color:#5F4B78;min-height:1em;margin:8px 0 0}'
          '@media(max-width:760px){.bd-nl-box{grid-template-columns:1fr}.bd-nl-row{flex-direction:column}}</style>'
          '<script src="/assets/bulten.js?v=20261130" defer></script>')


def build(SITE, E, page):
    # ---------------- Proje planlayıcı ----------------
    url = SITE + '/proje-planlayici.html'
    title = 'Proje Planlayıcı — Reklam Videosu ve Ürün Görseli Kapsamı | Buse Digital AI Creative Studio'
    desc = 'Birkaç soruyla projenizin kapsamını ve ortalama teslim süresini görün; seçimleriniz teklif formuna otomatik eklensin. Ücretsiz, kayıt gerektirmez.'
    def opts(name, items, typ='radio'):
        return ''.join(f'<label class="bd-pl-opt"><input type="{typ}" name="{name}" value="{E(v)}"{" checked" if i == 0 and typ == "radio" else ""}><span>{E(v)}</span></label>' for i, v in enumerate(items))
    main = ('<main class="bd-sv bd-proj bd-planner">'
            '<nav class="bd-proj-crumb" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a> / <a href="/hizmetlerim.html">Hizmetler</a> / <span aria-current="page">Proje Planlayıcı</span></nav>'
            '<section class="bd-sv-sec bd-proj-index-head"><p class="eyebrow">PROJE PLANLAYICI</p><h1>Projenizin kapsamını birkaç adımda planlayın</h1>'
            '<p class="bd-service-lead">Ne istediğinizi seçin; kapsam özeti ve ortalama teslim süresi anında oluşsun. Fiyat her projeye özel hazırlanır; bu özet teklif formunuza otomatik eklenir.</p></section>'
            '<section class="bd-sv-sec"><form class="bd-pl" id="bd-planner" novalidate>'
            f'<fieldset><legend>1. Ne üretelim?</legend><div class="bd-pl-grid">{opts("tur", ["Reklam videosu", "Ürün görseli", "Marka animasyonu / maskot", "Kişiye özel animasyon", "Web sitesi"])}</div></fieldset>'
            f'<fieldset><legend>2. Kaç adet?</legend><div class="bd-pl-grid">{opts("adet", ["1", "2–3", "4–6", "7 ve üzeri"])}</div></fieldset>'
            f'<fieldset data-video><legend>3. Video süresi</legend><div class="bd-pl-grid">{opts("sure", ["15 saniyeye kadar", "15–30 saniye", "30–60 saniye", "60 saniyeden uzun", "Emin değilim"])}</div></fieldset>'
            f'<fieldset data-media><legend>4. Hangi formatlar?</legend><div class="bd-pl-grid">{opts("format", ["9:16 (Reels, TikTok, Story)", "1:1 / 4:5 (gönderi)", "16:9 (YouTube, web)"], "checkbox")}</div></fieldset>'
            f'<fieldset data-media><legend>5. Ekstralar</legend><div class="bd-pl-grid">{opts("ekstra", ["Seslendirme", "Müzik", "Ekran yazıları / altyazı", "Yapay zekâ model ile ürün giydirme"], "checkbox")}</div></fieldset>'
            '<fieldset><legend>6. Sektörünüz</legend><select name="sektor" class="bd-pl-select"><option>Seçmek istemiyorum</option><option>Kozmetik &amp; Kişisel Bakım</option><option>Gıda &amp; İçecek</option><option>Otomotiv</option><option>E-Ticaret &amp; Perakende</option><option>Otel &amp; Turizm</option><option>Moda &amp; Takı</option><option>Mobilya &amp; Ev</option><option>Anne &amp; Bebek</option><option>Kişisel / özel gün</option><option>Diğer</option></select></fieldset>'
            '</form>'
            '<aside class="bd-pl-result" aria-live="polite"><p class="eyebrow">KAPSAM ÖZETİ</p><ul id="bd-pl-summary"></ul>'
            '<div class="bd-pl-time"><span>Ortalama teslim</span><strong id="bd-pl-time"></strong></div>'
            '<p class="bd-pl-note">Her projede 1 revize dahildir. Fiyat proje bazlıdır ve ücretsiz teklifle iletilir; bu araç fiyat hesaplamaz.</p>'
            '<a class="bd-sv-btn" id="bd-pl-cta" href="/#/iletisim">Bu kapsamla teklif al</a></aside></section>'
            + NEWSLETTER +
            '</main>')
    js = r'''<script>document.addEventListener('DOMContentLoaded',function(){var f=document.getElementById('bd-planner');if(!f)return;
var svc={'Reklam videosu':'AI Reklam Filmi & Video','Ürün görseli':'AI Ürün Görselleri','Marka animasyonu / maskot':'Marka Maskotu & Animasyon','Kişiye özel animasyon':'Kişiye Özel Animasyon','Web sitesi':'Web Sitesi Tasarımı'};
function val(n){var x=f.querySelector('input[name="'+n+'"]:checked');return x?x.value:''}function vals(n){return [].map.call(f.querySelectorAll('input[name="'+n+'"]:checked'),function(x){return x.value})}
function upd(){var t=val('tur'),a=val('adet'),isVid=/video|animasyon/i.test(t),web=t==='Web sitesi';
f.querySelectorAll('[data-video]').forEach(function(x){x.hidden=!isVid});f.querySelectorAll('[data-media]').forEach(function(x){x.hidden=web});
var lines=['Tür: '+t,'Adet: '+a];if(isVid)lines.push('Süre: '+val('sure'));if(!web){var fm=vals('format');if(fm.length)lines.push('Format: '+fm.join(', '));var ex=vals('ekstra');if(ex.length)lines.push('Ekstralar: '+ex.join(', '))}
var s=f.querySelector('select').value;if(s&&s!=='Seçmek istemiyorum')lines.push('Sektör: '+s);
var time=web?'En az 5 gün; talebe göre değişir':(a==='4–6'||a==='7 ve üzeri')?'7 günden uzun sürebilir; net süre teklifte belirtilir':t==='Kişiye özel animasyon'?'Ortalama 2–7 gün (acil teslim seçeneği var)':'Ortalama 2–7 gün';
document.getElementById('bd-pl-summary').innerHTML=lines.map(function(l){var d=document.createElement('li');d.textContent=l;return d.outerHTML}).join('');
document.getElementById('bd-pl-time').textContent=time;
var brief='Proje planlayıcı özeti:\n'+lines.join('\n');document.getElementById('bd-pl-cta').href='/#/iletisim?service='+encodeURIComponent(svc[t]||'Diğer')+'&brief='+encodeURIComponent(brief)}
f.addEventListener('change',upd);upd()});</script>'''
    css = ('<style>.bd-planner .bd-sv-sec:nth-of-type(2){display:grid;grid-template-columns:minmax(0,1.4fr) minmax(280px,.8fr);gap:28px;align-items:start}'
           '.bd-pl fieldset{border:1px solid #E6DDEF;background:#fff;border-radius:18px;padding:16px 18px;margin:0 0 14px}.bd-pl fieldset[hidden]{display:none}'
           '.bd-pl legend{color:#5F4B78;font-weight:700;padding:0 6px}.bd-pl-grid{display:flex;flex-wrap:wrap;gap:8px}'
           '.bd-pl-opt{position:relative}.bd-pl-opt input{position:absolute;opacity:0}.bd-pl-opt span{display:inline-block;border:1px solid #D9CCE6;border-radius:999px;padding:9px 15px;color:#5F4B78;font-size:14px;cursor:pointer;background:#fff}'
           '.bd-pl-opt input:checked+span{background:#76618F;border-color:#76618F;color:#fff}.bd-pl-opt input:focus-visible+span{outline:2px solid #76618F;outline-offset:2px}'
           '.bd-pl-select{min-height:44px;border:1px solid #D9CCE6;border-radius:12px;padding:0 12px;font:inherit;color:#4A4155;background:#fff;width:100%;max-width:360px}'
           '.bd-pl-result{position:sticky;top:110px;background:#F1EBF6;border:1px solid #E3D8EE;border-radius:22px;padding:22px}'
           '.bd-pl-result ul{padding-left:18px;margin:0 0 14px;color:#4A4155;line-height:1.7}.bd-pl-time{background:#fff;border-radius:14px;padding:12px 14px;margin:0 0 12px}'
           '.bd-pl-time span{display:block;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:#76618F}.bd-pl-time strong{color:#5F4B78}'
           '.bd-pl-note{font-size:12.5px!important;color:#6B5F78!important}.bd-pl-result .bd-sv-btn{width:100%}'
           '@media(max-width:860px){.bd-planner .bd-sv-sec:nth-of-type(2){grid-template-columns:1fr}.bd-pl-result{position:static}}</style>') + NL_CSS + js
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "@id": url, "url": url, "name": title.split(' | ')[0], "description": desc, "inLanguage": "tr-TR", "isPartOf": {"@id": SITE + "/#website"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "Hizmetler", "item": SITE + "/hizmetlerim.html"},
              {"@type": "ListItem", "position": 3, "name": "Proje Planlayıcı", "item": url}]}]
    open('proje-planlayici.html', 'w').write(page(title, desc, url, SITE + '/assets/og-busedigital.jpg', ld, main, css))
    print('proje-planlayici.html')

    # ---------------- Karşılaştırma sayfası ----------------
    url = SITE + '/yapay-zeka-reklam-filmi-mi-geleneksel-cekim-mi.html'
    title = 'Yapay Zekâ Reklam Filmi mi, Geleneksel Çekim mi? | Buse Digital AI Creative Studio'
    desc = 'Yapay zekâ ile reklam filmi ve geleneksel prodüksiyon arasındaki farklar: süre, ekip, değişiklik, format, bütçe ve hangi projede hangisinin uygun olduğu.'
    rows = [('Hazırlık ve süre', 'Mekân, ekip ve çekim günü planlanır; süreç genellikle haftalar alabilir.', 'Brif ve ürün fotoğrafıyla başlar; ortalama 2–7 günde teslim edilir.'),
            ('Ekip ve ekipman', 'Yönetmen, kamera ekibi, ışık, model, mekân ve ekipman gerekir.', 'Set ve çekim ekibi gerekmez; kreatif yönetim, üretim ve kurgu tek elden yürür.'),
            ('Değişiklik', 'Çekim sonrası büyük değişiklikler yeniden çekim gerektirebilir.', 'Sahneler dijital olarak yeniden üretilebilir; her projede 1 revize dahildir.'),
            ('Mekân ve konsept', 'Fiziksel olarak ulaşılabilen mekânlar ve bütçe sınırlar.', 'Karlı dağdan minyatür dünyalara kadar fiziksel olarak zor konseptler kurulabilir.'),
            ('Format', 'Farklı formatlar için ayrı çekim ya da kurgu planlaması gerekir.', '9:16, 1:1 ve 16:9 formatları aynı projeden hazırlanabilir.'),
            ('Gerçek insan ve gerçek mekân', 'Gerçek kişileri, gerçek mekânı ve canlı performansı birebir yansıtır.', 'Gerçek bir kişiyi ya da mekânı birebir göstermek gerekiyorsa sınırlıdır; karakterler yapay zekâ ile oluşturulur.')]
    table = ''.join(f'<tr><th scope="row">{E(a)}</th><td>{E(b)}</td><td>{E(c)}</td></tr>' for a, b, c in rows)
    faq = [('Yapay zekâ reklam filmi geleneksel çekimin yerini alır mı?', 'Her projede değil. Ürün odaklı, yaratıcı ve hızlı içerik gereken işlerde yapay zekâ güçlü bir seçenektir; gerçek kişilerin ve mekânın birebir görünmesi gereken işlerde geleneksel çekim daha uygundur. İkisi birlikte de kullanılabilir.'),
           ('Hangi projeler için yapay zekâ daha uygun?', 'Ürün tanıtım videoları, sosyal medya reklamları, kampanya görselleri, fiziksel olarak kurulması zor konseptler ve kısa sürede çok sayıda format gereken işler.'),
           ('Hangi projelerde geleneksel çekimi öneririm?', 'Gerçek bir ekibin, gerçek bir mekânın ya da canlı bir performansın birebir gösterilmesi gereken belgesel, röportaj ve etkinlik videolarında.'),
           ('Maliyet nasıl karşılaştırılır?', 'Her iki yöntemde de maliyet kapsama göre değişir. Yapay zekâ ile üretimde set, ekip ve mekân giderleri olmadığından fiyatlandırma video süresi, sahne sayısı ve formatlara göre proje bazlı yapılır.')]
    main = ('<main class="bd-sv bd-proj">'
            '<nav class="bd-proj-crumb" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a> / <a href="/ai-reklam.html">AI Reklam Filmi</a> / <span aria-current="page">Yapay zekâ mı, geleneksel çekim mi?</span></nav>'
            '<section class="bd-sv-sec bd-proj-index-head"><p class="eyebrow">KARŞILAŞTIRMA</p><h1>Yapay zekâ reklam filmi mi, geleneksel çekim mi?</h1>'
            '<p class="bd-service-lead">İki yöntem de iyi reklam üretir; doğru seçim projenizin ihtiyacına bağlıdır. Aşağıda farkları dürüstçe karşılaştırdım ve hangi işte hangisini önerdiğimi yazdım.</p></section>'
            f'<section class="bd-sv-sec"><div class="bd-compare-table"><table><thead><tr><th scope="col"><span class="bd-sr">Kriter</span></th><th scope="col">Geleneksel çekim</th><th scope="col">Yapay zekâ ile üretim</th></tr></thead><tbody>{table}</tbody></table></div></section>'
            '<section class="bd-sv-sec"><p class="eyebrow">ÖRNEK</p><h2>Yapay zekâ ile kurulan sahnelerden örnekler</h2><p>Karlı bir kayak merkezinde karaktere dönüşen bir ürün ya da dev bir otomobil üzerinde çalışan minyatür teknisyenler gibi konseptler, fiziksel bir sette kurulması zor sahnelerdir. '
            '<a href="/projeler/cerave-nemlendirici-losyon-yapay-zeka-reklam-videosu.html">Ürün karakteri örneğini</a> ve <a href="/projeler/minyatur-teknisyenler-otomotiv-reklam-filmi.html">minyatür konsept örneğini</a> izleyebilir, tüm çalışmalar için <a href="/projeler/">video projelerine</a> göz atabilirsiniz.</p></section>'
            f'<section class="bd-sv-sec"><p class="eyebrow">SIKÇA SORULAN SORULAR</p><h2>Karar verirken merak edilenler</h2><div class="bd-sv-faq">{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faq)}</div></section>'
            '<section class="bd-sv-end"><h2>Projeniz için hangisi uygun, birlikte bakalım</h2><p>Ürününüzü ve hedefinizi anlatın; yapay zekânın projenize uygun olup olmadığını dürüstçe söyleyeyim.</p>'
            '<div class="bd-sv-cta"><a class="bd-sv-btn" href="/#/iletisim?service=AI%20Reklam%20Filmi%20%26%20Video">Ücretsiz teklif al</a><a class="bd-sv-btn ghost" href="/ai-reklam.html">AI Reklam Filmi hizmeti</a></div></section>'
            '</main>')
    css = ('<style>.bd-compare-table{overflow-x:auto;background:#fff;border:1px solid #E6DDEF;border-radius:18px}.bd-compare-table table{width:100%;border-collapse:collapse;font-size:15px}'
           '.bd-compare-table th,.bd-compare-table td{padding:14px 18px;text-align:left;border-bottom:1px solid #EFE8F5;vertical-align:top;color:#4A4155;line-height:1.55}'
           '.bd-compare-table thead th{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#76618F}.bd-compare-table thead th:last-child,.bd-compare-table td:last-child{background:#F6F1FA}'
           '.bd-compare-table tbody th{color:#5F4B78;font-weight:700}.bd-compare-table tr:last-child th,.bd-compare-table tr:last-child td{border-bottom:0}'
           '.bd-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}.bd-proj .bd-sv-sec p a{color:#5F4B78;font-weight:600}</style>')
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "@id": url, "url": url, "name": title.split(' | ')[0], "description": desc, "inLanguage": "tr-TR", "isPartOf": {"@id": SITE + "/#website"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Ana Sayfa", "item": SITE + "/"},
              {"@type": "ListItem", "position": 2, "name": "AI Reklam Filmi", "item": SITE + "/ai-reklam.html"},
              {"@type": "ListItem", "position": 3, "name": "Yapay zekâ mı, geleneksel çekim mi?", "item": url}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    open('yapay-zeka-reklam-filmi-mi-geleneksel-cekim-mi.html', 'w').write(page(title, desc, url, SITE + '/assets/og-busedigital.jpg', ld, main, css))
    print('yapay-zeka-reklam-filmi-mi-geleneksel-cekim-mi.html')

    # ---------------- Bülten kutusu: blog ana sayfası ----------------
    b = open('blog/index.html').read()
    b = re.sub(r'<section class="bd-sv-sec bd-nl" id="bulten">.*?</form></div></section>', '', b, flags=re.S)
    b = re.sub(r'<style id="bd-nl-css">.*?</style><script src="/assets/bulten.js[^"]*" defer></script>', '', b, flags=re.S)
    b = b.replace('</main>', NEWSLETTER + '</main>', 1).replace('</head>', NL_CSS + '</head>', 1)
    open('blog/index.html', 'w').write(b)
