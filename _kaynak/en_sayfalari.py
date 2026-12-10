#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""İngilizce bölüm (/en/) sayfalarını üretir.

Kullanım (depo kökünden):  python3 _kaynak/en_sayfalari.py
Her sayfa mevcut Türkçe hizmet sayfalarının tasarımını (service-page.css,
conversion-refresh.css, pearl-lavender.css) ve üst/alt menü yapısını kullanır.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "en")
SITE = "https://busedigitalstudio.com"
OG = SITE + "/assets/og-busedigital.jpg"
DISCLAIMER = ("I have no official advertising or partnership agreement with the brand shown. "
              "This is an AI portfolio piece.")
STATS_NOTE = "Instagram Professional Dashboard, last 30 days as of December 8, 2026"
WA = "https://wa.me/905436427694?text=Hello%2C%20I%27m%20writing%20from%20your%20website."
IG = "https://ig.me/m/busedigitalstudio"
MAIL = "mailto:info@busedigitalstudio.com?subject=Project%20Enquiry%20-%20BUSE%20DIGITAL"

# Türkçe ↔ İngilizce sayfa eşleşmesi (hreflang ve dil bağlantıları için)
PAIRS = {
    "": "/",
    "services.html": "/hizmetlerim.html",
    "ai-advertising-films.html": "/ai-reklam.html",
    "ai-product-visuals.html": "/ai-urun-gorselleri.html",
    "brand-animation-mascots.html": "/marka-animasyon.html",
    "social-media-management.html": "/sosyal-medya.html",
    "meta-ads-management.html": "/meta-reklam.html",
    "web-design.html": "/web-tasarimi.html",
    "about.html": "/hakkimda.html",
    "contact.html": "/#/iletisim",
}

esc = html.escape

# ---------------------------------------------------------------- ortak parçalar
SERVICE_LINKS = [
    ("/en/ai-advertising-films.html", "AI Ad Films & Video"),
    ("/en/ai-product-visuals.html", "AI Product & Campaign Visuals"),
    ("/en/brand-animation-mascots.html", "Animation & Mascots"),
    ("/ai-avatarlar.html", "AI Avatars"),
    ("/en/social-media-management.html", "Social Media Management"),
    ("/en/meta-ads-management.html", "Meta Ads Management"),
    ("/en/web-design.html", "Website Design"),
]
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'


def header(slug):
    tr = PAIRS.get(slug, "/")
    svc = "".join(f'<a href="{u}">{esc(t)}</a>' for u, t in SERVICE_LINKS)
    shop = '<a href="/magaza.html">Digital Products</a><a href="/prompt-kutuphanesi.html">Prompt Library</a>'
    lang = (f'<a class="bd-lang-link" href="{tr}" hreflang="tr" lang="tr" data-set-lang="tr" '
            f'aria-label="Türkçe">TR</a>')
    return f'''<header class="bd-standalone-header"><div class="bd-standalone-navwrap"><a class="bd-standalone-brand" href="/en/"><img src="/assets/media/marka/busedigital-logo.svg?v=20261126" alt="Buse Digital logo" width="44" height="44"><span>Buse Digital<small>AI Creative Studio</small></span></a><nav class="bd-standalone-primary" aria-label="Main menu"><details class="bd-standalone-group"><summary>Services{CHEV}</summary><div class="bd-standalone-menu-items">{svc}</div></details><a class="bd-standalone-portfolio" href="/portfoy.html" data-set-lang="en">Portfolio</a><a href="/en/about.html">About</a><a href="/maskotlar.html" data-set-lang="en">Mascots</a><details class="bd-standalone-group bd-shop-mini"><summary>Shop{CHEV}</summary><div class="bd-standalone-menu-items">{shop}</div></details><a href="/en/contact.html">Contact</a></nav>{lang}<a class="bd-standalone-offer" href="/en/contact.html">Get a Free Quote</a><details class="bd-standalone-mobile"><summary aria-label="Open menu">Menu</summary><div class="bd-standalone-mobile-menu"><details class="bd-mm-group"><summary>Services{CHEV}</summary><div class="bd-mm-sub">{svc}</div></details><a href="/portfoy.html" data-set-lang="en">Portfolio</a><a href="/en/about.html">About</a><a href="/maskotlar.html" data-set-lang="en">Mascots</a><a href="/magaza.html">Shop</a><a href="/en/contact.html">Contact</a><a href="{tr}" hreflang="tr" lang="tr" data-set-lang="tr">Türkçe</a></div></details></div></header>'''


def footer():
    svc = "".join(f'<a href="{u}">{esc(t)}</a>' for u, t in SERVICE_LINKS)
    return f'''<footer class="site-footer bd-site-map-footer"><div class="bd-footer-grid"><div><h2>Buse Digital AI Creative Studio</h2><p>I create AI-powered ad films, product visuals and animation for brands.</p><div class="bd-footer-social"><a href="https://www.instagram.com/busedigitalstudio/" target="_blank" rel="noopener" aria-label="Instagram">◎ Instagram</a><a href="https://youtube.com/@hicfarketmedinmi" target="_blank" rel="noopener" aria-label="YouTube">▶ YouTube</a></div></div><nav aria-label="Services"><h2>Services</h2>{svc}</nav><nav aria-label="Explore"><h2>Explore</h2><a href="/portfoy.html" data-set-lang="en">Portfolio</a><a href="/maskotlar.html" data-set-lang="en">Mascots</a><a href="/magaza.html">Shop · Digital Products</a><a href="/prompt-kutuphanesi.html">Shop · Prompt Library</a><a href="/akademi.html">AI Academy</a></nav><nav aria-label="Studio"><h2>Studio</h2><a href="/en/about.html">About</a><a href="/en/contact.html">Contact / Get a Quote</a><a href="/kvkk.html">Privacy Notice (KVKK, Turkish)</a><a href="/cerez-politikasi.html">Cookie Policy (Turkish)</a><a href="/hizmet-kosullari.html">Terms of Service (Turkish)</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp (message only): 0543 642 76 94</a><a href="mailto:info@busedigitalstudio.com">info@busedigitalstudio.com</a></nav></div><div class="bd-footer-bottom">© 2026 Buse Digital AI Creative Studio · Buse Vatansever · Edirne / Merkez, Türkiye · <a href="mailto:info@busedigitalstudio.com">info@busedigitalstudio.com</a></div></footer><a class="bd-instagram-dm bd-fab-top" href="{IG}" target="_blank" rel="noopener" aria-label="Message on Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="2.5" y="2.5" width="19" height="19" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg><span class="bd-instagram-dm-label">Message on Instagram</span></a><a class="bd-instagram-dm" href="{MAIL}" aria-label="Send an email"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="m3 7 9 7 9-7"/></svg><span class="bd-instagram-dm-label">Send an email</span></a>'''


HEAD_STYLE = '''<style>*{box-sizing:border-box}body{margin:0;background:#f8f5ef;color:#17243a;font:16px/1.75 Arial,sans-serif}header,footer{background:#101b2d;color:#fff;padding:20px max(20px,calc((100vw - 1100px)/2))}header a,footer a{color:#f7e4bf;text-decoration:none}nav{display:flex;gap:16px;flex-wrap:wrap;margin-top:8px;font-size:14px}main{max-width:980px;margin:45px auto 90px;padding:0 22px;min-height:50vh}h1{font-size:clamp(30px,5vw,50px);line-height:1.15}h2{margin-top:36px}a{color:#184b80}.eyebrow{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#927044}.bd-service-lead{font-size:19px}li{margin:8px 0}footer{font-size:13px}</style>
<link rel="stylesheet" href="/assets/pearl-lavender.css?v=20261120b"><link rel="stylesheet" href="/assets/conversion-refresh.css?v=20261204a">
<style id="bd-static-dm">.bd-instagram-dm{position:fixed;z-index:900;right:20px;bottom:20px;width:56px;height:56px;display:flex;align-items:center;justify-content:center;border-radius:50%;background:#79628F;color:#fff;box-shadow:0 6px 18px rgba(48,31,65,.25);text-decoration:none}.bd-instagram-dm svg{width:27px;height:27px}.bd-instagram-dm-label{position:absolute;right:64px;white-space:nowrap;background:#352B43;color:white;border-radius:8px;padding:8px 12px;opacity:0;visibility:hidden}.bd-instagram-dm:hover .bd-instagram-dm-label,.bd-instagram-dm:focus-visible .bd-instagram-dm-label{opacity:1;visibility:visible}.bd-instagram-dm.bd-fab-top{bottom:88px!important;background:#fff!important;color:#79628F!important;border:1.5px solid #d9cce5}@media(max-width:768px){.bd-instagram-dm{width:52px;height:52px}.bd-instagram-dm.bd-fab-top{bottom:82px!important}.bd-instagram-dm-label{display:none}}</style>
<style id="bd-footer-sitemap-2026">.bd-site-map-footer{padding:48px 20px 20px!important}.bd-footer-grid{max-width:1200px;margin:auto;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px}.bd-footer-grid h2{font-size:16px;margin:0 0 18px;color:inherit}.bd-footer-grid p{font-size:13px;line-height:1.7}.bd-footer-grid nav{display:flex;flex-direction:column;align-items:flex-start}.bd-footer-grid a{display:inline-flex;align-items:center;min-height:40px;font-size:13px;color:inherit;text-decoration:none}.bd-footer-grid a:hover{text-decoration:underline}.bd-footer-social{display:flex;flex-wrap:wrap;gap:12px}.bd-footer-bottom{max-width:1200px;margin:30px auto 0;padding-top:20px;border-top:1px solid rgba(150,140,160,.3);font-size:12px}@media(max-width:768px){.bd-footer-grid{grid-template-columns:1fr;gap:24px}}</style>
<style id="bd-mobile-header-en">@media(max-width:850px){html body .site-header .menu-toggle::after{content:"Menu"}html body .site-header .menu-toggle[aria-expanded="true"]::after{content:"Close"}}.bd-lang-link{display:inline-flex;align-items:center;justify-content:center;min-width:40px;min-height:40px;padding:0 10px;margin-right:8px;border:1.5px solid #76618F;border-radius:10px;color:#5f4b78!important;background:transparent;font:700 13px Arial,sans-serif;letter-spacing:.06em;text-decoration:none}.bd-lang-link:hover{background:#76618F;color:#fff!important}.bd-standalone-mobile-menu a[lang="tr"]{font-weight:700}.bd-contact-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin:24px 0}.bd-contact-card{display:block;padding:20px;border:1px solid #d9cce5;border-radius:12px;background:#fff;text-decoration:none;color:#17243a}.bd-contact-card strong{display:block;font-size:18px;margin-bottom:6px;color:#5f4b78}.bd-contact-card span{font-size:14px;color:#4a4a55}.bd-contact-card:hover{border-color:#76618F}</style>
<link rel="icon" href="/assets/favicon-48.png?v=20261126" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=20261126"><link rel="stylesheet" href="/assets/service-page.css?v=20261206a">'''

LANG_JS = ('<script>(function(){document.addEventListener("click",function(e){var a=e.target.closest("[data-set-lang]");'
           'if(!a)return;try{localStorage.setItem("buse-language",a.getAttribute("data-set-lang"))}catch(x){}})})();'
           'try{localStorage.setItem("buse-language","en")}catch(e){}</script>')


def page(slug, title, desc, body, extra_ld=None, crumbs=None):
    url = f"{SITE}/en/{slug}"
    tr = SITE + PAIRS[slug] if PAIRS[slug] != "/#/iletisim" else SITE + "/"
    ld = [{
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
                            for i, (n, u) in enumerate(crumbs or [("Home", "/en/")])],
    }]
    if extra_ld:
        ld += extra_ld
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="format-detection" content="telephone=no"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{url}"><link rel="alternate" hreflang="tr" href="{tr}"><link rel="alternate" hreflang="x-default" href="{tr}"><meta property="og:type" content="website"><meta property="og:locale" content="en_US"><meta property="og:site_name" content="Buse Digital AI Creative Studio"><meta property="og:url" content="{url}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{OG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{OG}">{HEAD_STYLE}<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>{header(slug)}<main class="bd-sv">{body}</main>{footer()}{LANG_JS}</body></html>'''


# ---------------------------------------------------------------- içerik yardımcıları
def facts(items):
    return '<ul class="bd-sv-facts">' + "".join(f"<li><strong>{esc(a)}</strong><span>{esc(b)}</span></li>" for a, b in items) + "</ul>"


def ctas(primary=("Get a Free Quote", "/en/contact.html"), second=("Message on Instagram", IG)):
    ext = ' target="_blank" rel="noopener"' if second[1].startswith("http") else ""
    return (f'<div class="bd-sv-cta"><a class="bd-sv-btn" href="{primary[1]}">{esc(primary[0])}</a>'
            f'<a class="bd-sv-btn ghost" href="{second[1]}"{ext}>{esc(second[0])}</a></div>')


def cards(items):
    return '<div class="bd-sv-grid4">' + "".join(
        f'<div class="bd-sv-card"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for h, p in items) + "</div>"


def steps(items):
    return '<ol class="bd-sv-steps">' + "".join(
        f"<li><span>{i}</span><h3>{esc(h)}</h3><p>{esc(p)}</p></li>" for i, (h, p) in enumerate(items, 1)) + "</ol>"


def faq(items):
    return '<div class="bd-sv-faq">' + "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in items) + "</div>"


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def section(eyebrow, h2, inner, sub=None):
    s = f'<section class="bd-sv-sec"><p class="eyebrow">{esc(eyebrow)}</p><h2>{esc(h2)}</h2>'
    if sub:
        s += f'<p class="bd-sv-sub">{esc(sub)}</p>'
    return s + inner + "</section>"


STAMP = ('<span class="bd-pg-stamp" aria-hidden="true"><span class="n">BUSE DIGITAL</span>'
         '<span class="s"><i></i>AI CREATIVE STUDIO<i></i></span></span>')


def video(src, poster, label, sector, title, note=DISCLAIMER, stamp=True):
    return (f'<figure class="bd-pg-item"><div class="bd-pg-media"><video src="{src}" poster="{poster}" controls playsinline '
            f'preload="none" aria-label="{esc(label)}"></video>{STAMP if stamp else ""}</div><figcaption>'
            f'<span class="bd-pg-sector">{esc(sector)}</span><strong>{esc(title)}</strong><small>{esc(note)}</small></figcaption></figure>')


def image(src, alt, sector, title, note=DISCLAIMER, stamp=True):
    return (f'<figure class="bd-pg-item"><div class="bd-pg-media"><img src="{src}" alt="{esc(alt)}" loading="lazy">'
            f'{STAMP if stamp else ""}</div><figcaption><span class="bd-pg-sector">{esc(sector)}</span>'
            f'<strong>{esc(title)}</strong><small>{esc(note)}</small></figcaption></figure>')


def end_cta(h, p, primary=("Get a Free Quote", "/en/contact.html")):
    return f'<section class="bd-sv-end"><h2>{esc(h)}</h2><p>{esc(p)}</p>{ctas(primary)}</section>'


PROOF = ('I run the <a href="https://www.instagram.com/busedigitalstudio/" target="_blank" rel="noopener">@busedigitalstudio</a> '
         'account, where I share my AI work, myself: <strong>211,035 views</strong> in the last 30 days. '
         'My own animation series, Muse &amp; Cembo, is published on '
         '<a href="https://www.instagram.com/evreninanimasyonu/" target="_blank" rel="noopener">@evreninanimasyonu</a>, '
         f'which reached <strong>3,800,085 views</strong> <small>({STATS_NOTE})</small>.')

PAGES = {}

# ---------------------------------------------------------------- ANA SAYFA
home_faq = [
    ("What do you do?", "I create AI ad films, product visuals, UGC-style content, animation, avatars and mascots. I also manage social media and Meta ads, and design websites."),
    ("How do I get a quote?", "Use the Get a Free Quote button, or message me on Instagram, WhatsApp or email. Tell me about your product and goal, and I will prepare a quote for your specific scope. The quote is free."),
    ("How is pricing decided?", "Every project is different, so I do not have fixed public packages. We define the scope together based on your needs and budget, and I prepare an individual quote."),
    ("How long does delivery take?", "Usually 2–7 days depending on the scope. Larger projects can take longer; the exact time is stated in the quote."),
    ("Do you work remotely?", "Yes. I am based in Edirne, Türkiye, and run projects online, so we can work together wherever you are."),
    ("I don't have professional product photos. Is that a problem?", "No. A clear phone photo taken in daylight is enough for most projects. I will ask for the photos after the quote stage."),
    ("What if I don't like something?", "One round of revisions is included in standard projects. Bigger changes beyond that are discussed and agreed in advance."),
    ("Where can I use the content you deliver?", "On your website, social media, ads and printed materials. I ask you before showing a project in my own portfolio."),
]
home = f'''<section class="bd-sv-hero"><div class="bd-sv-hero-copy"><p class="eyebrow">BUSE DIGITAL · AI CREATIVE STUDIO</p>
<h1>No shoot. No set. Just results.</h1>
<p class="bd-service-lead">I create AI-powered ad films, product visuals and animation for brands. As a one-person AI ad studio, I manage every step from idea to delivery myself, so your message never gets lost in a team.</p>
{facts([("2–7 days", "average delivery"), ("1 revision included", "in every project"), ("Scope to your budget", "individual quotes"), ("100% remote", "work from anywhere")])}
{ctas(("Get a Free Quote", "/en/contact.html"), ("See My Portfolio", "/portfoy.html"))}</div>
<div class="bd-sv-hero-media"><figure class="bd-pg-item"><div class="bd-pg-media"><video src="/assets/ruffles-reklam-filmi.mp4" poster="/assets/ruffles-kapak.jpg" controls playsinline preload="none" aria-label="Ruffles | Ketchup — AI ad film"></video></div><figcaption><span class="bd-pg-sector">Food · Snacks</span><strong>Ruffles | Ketchup</strong><small>{DISCLAIMER}</small></figcaption></figure></div></section>

{section("SERVICES", "What I create for your brand", '<div class="bd-service-links">' + "".join(
    f'<a href="{u}"><strong>{esc(t)}</strong><br><span>{esc(d)}</span></a>' for u, t, d in [
        ("/en/ai-advertising-films.html", "AI Ad Films & Video", "Cinematic ad films from your product photos, with no shoot, set or crew."),
        ("/en/ai-product-visuals.html", "AI Product & Campaign Visuals", "Turn a phone photo into a studio-quality campaign image."),
        ("/en/brand-animation-mascots.html", "Animation & Mascots", "3D animated ads and custom brand mascots that people remember."),
        ("/ai-avatarlar.html", "AI Avatars", "Brand-specific AI characters you can buy for ads and UGC videos."),
        ("/en/social-media-management.html", "Social Media Management", "Content plan, production and posting for Instagram, TikTok and YouTube."),
        ("/en/meta-ads-management.html", "Meta Ads Management", "Scroll-stopping creatives, audience and campaign setup for Instagram and Facebook."),
        ("/en/web-design.html", "Website Design", "Mobile-friendly, Google-ready websites that explain your brand clearly."),
    ]) + "</div>")}

{section("WHY ME", "At your pace, not at agency pace", cards([
    ("No middleman", "The person you brief is the person who makes it. Your messages never get lost in a team."),
    ("A phone photo is enough", "From a simple product photo to a campaign visual, without renting a studio."),
    ("Scope to your budget", "I prepare a separate quote for every project and we set the scope together."),
    ("One hand, one look", "Product photos, ad films, mascots and animation come from the same hands, so your brand looks consistent everywhere."),
]))}

{section("FROM BRIEF TO DELIVERY", "Five steps, start to finish", steps([
    ("Brief", "We talk about your brand, audience and needs. I collect your product photos and references, and we settle the scope, timing and budget."),
    ("Concept", "I define the visual language, colors and atmosphere, and prepare a moodboard or short script. We move to production once you approve."),
    ("Production", "I produce the approved concept with AI tools, staying faithful to your product details, and share interim results with you."),
    ("Revision", "I apply your feedback within the agreed scope. One round of revisions is included in standard projects."),
    ("Delivery", "I deliver in the formats you need (Reels, Story, post, web) as high-resolution files, with post-launch support if you want it."),
]))}

<section class="bd-sv-sec bd-sv-proof"><div class="bd-sv-proof-copy"><p class="eyebrow">REAL COLLABORATIONS</p><h2>raHun — “Kelebek” music video</h2>
<p>For the band raHun’s song “Kelebek”, I created an AI-assisted music video, turning the feeling of the song into a scene-by-scene visual story.</p>
<p>{PROOF}</p>
<a class="bd-sv-link" href="/en/about.html">More about me →</a></div>
<figure class="bd-pg-item bd-sv-proof-media"><div class="bd-pg-media"><video src="/assets/media/gercek-isbirlikleri/collaboration-rahun.mp4" poster="/assets/posters/f5dfd7d339d8c2aec7.jpg" controls playsinline preload="none" aria-label="raHun Kelebek AI music video"></video>{STAMP}</div></figure></section>

{section("FAQ", "Frequently asked questions", faq(home_faq))}
{end_cta("Let’s plan your project together", "Tell me about your product and goal, and I will prepare a free quote for your specific scope.")}'''
PAGES["index.html"] = ("", "AI Ad Films, Product Visuals & Animation | Buse Digital AI Creative Studio",
                       "AI creative studio for brands: ad films, product visuals, animation, avatars and mascots. Idea to delivery by one person. Free quote.",
                       home, [faq_ld(home_faq)], [("Home", "/en/")])

# ---------------------------------------------------------------- HİZMETLER
svc_faq = [
    ("Which industries do you work with?", "There is no industry limit. My portfolio includes work for automotive, cosmetics, food, hotels and tourism, and more."),
    ("Can I combine several services?", "Yes. For example, we can plan an ad film, product visuals and Meta ads management together in one plan."),
    ("How much does it cost?", "Every project is different, so I do not have a fixed price list. Pricing depends on the number and length of the content, its scope and the AI tools used. I prepare a free quote for your brand."),
    ("How do we start?", "Fill in the quote form or message me on Instagram. We talk about your needs and I prepare the scope and price."),
]
services = f'''<section class="bd-sv-hero"><div class="bd-sv-hero-copy"><p class="eyebrow">BUSE DIGITAL · SERVICES</p><h1>What I create for your brand</h1>
<p class="bd-service-lead">I produce ad films, product visuals, animation and avatars with AI, and I manage your social media, Meta ads and website in one place. Choose the service you need and explore the details and examples.</p>{ctas()}</div></section>
{section("SERVICES", "Seven ways to work together", cards([
    ("AI Ad Films & Video", "Brand-specific ad films from your product photos, with no shoot, set or model. Concept, script and scene plan; Reels, TikTok and YouTube formats; editing, music and sound.") ,
    ("AI Product & Campaign Visuals", "I turn a phone photo into a studio-quality campaign image: e-commerce and marketplace visuals, lifestyle scenes, collections and launches."),
    ("Brand Animation & Mascots", "3D animated ads that place your product inside a story, custom mascot design, and product placement in my Muse & Cembo series."),
    ("AI Avatars", "AI avatars that become the face of your ads and content, sold exclusively to you, with different poses, expressions and outfits."),
    ("Social Media Management", "Content plan, production and posting for Instagram, TikTok and YouTube: monthly calendar, Reels, posts, Stories, AI UGC and animation content."),
    ("Meta Ads Management", "Creatives that stop the scroll, plus audience and campaign setup for Instagram and Facebook ads, with follow-up and improvement suggestions."),
    ("Website Design", "Custom-designed, mobile-friendly websites with no templates, using AI or real images, with Search Console and a sitemap."),
])).replace('<div class="bd-sv-grid4">', '<div class="bd-sv-grid4">', 1)}
<section class="bd-sv-sec"><p class="eyebrow">EXPLORE</p><h2>Pick a service page</h2><div class="bd-service-links">{"".join(f'<a href="{u}">{esc(t)} →</a>' for u, t in SERVICE_LINKS)}</div></section>
{section("WHAT THEY HAVE IN COMMON", "The same approach in every service", cards([
    ("No shoot, no set", "Brand-specific content without a studio, models or a film crew."),
    ("2–7 days on average", "Fast delivery for ad films, visuals and animation."),
    ("1 revision included", "Every project has one round of revisions, clear from the start."),
    ("Working one-to-one", "I am your single point of contact from idea to delivery."),
]))}
<section class="bd-sv-sec"><p class="eyebrow">TRUST</p><h2>Real collaborations and my own accounts</h2><p>I created an AI-assisted music video for the band raHun’s song “Kelebek”. {PROOF}</p><p class="bd-sv-more"><a href="/portfoy.html" data-set-lang="en">Browse the portfolio →</a></p></section>
{section("FAQ", "Good to know", faq(svc_faq))}
{end_cta("Not sure which service you need?", "Tell me about your brand and your goal, and we will choose the best service and scope together.")}'''
PAGES["services.html"] = ("services.html", "AI Creative Services for Brands | Buse Digital AI Creative Studio",
                          "AI ad films, product visuals, animation, avatars, social media and Meta ads management, and website design for brands. Free quote.",
                          services, [faq_ld(svc_faq)], [("Home", "/en/"), ("Services", "/en/services.html")])

# ---------------------------------------------------------------- AI REKLAM FİLMİ
ad_faq = [
    ("Will my product, packaging and logo look correct?", "I work from your product photos. Packaging, logo, color and product details are checked in every scene; scenes with distorted text or wrong details are fixed or regenerated before delivery."),
    ("Is a single product photo enough?", "For most projects, a clear photo taken in good light is enough to start. If different sides of the product appear on screen, I may ask for a few photos from different angles."),
    ("How long does delivery take?", "On average 2–7 days, depending on the number of scenes and the scope of the concept. The exact time is stated in the quote."),
    ("Which formats do you deliver?", "Vertical 9:16 for Instagram Reels, TikTok and YouTube Shorts; horizontal 16:9 for YouTube and websites; 1:1 or 4:5 for social posts."),
    ("Do I get a revision?", "Yes, one revision is included in every project. Additional revisions are priced separately, depending on the request."),
    ("How long will the ad be?", "The length is set by your needs and the channel, from a short Reels video to a longer brand film. We plan it together."),
    ("Do I need real models or a shoot?", "No. No studio, set or film crew is needed. Depending on the project, AI avatars and digital models can be used."),
    ("How much does it cost?", "Every project is different, so I have no fixed price list. Pricing depends on the number of visuals and videos, video length, number of scenes and the AI tools used. I prepare a free quote for your scope."),
    ("Are you using an automatic video generator?", "No. This is a professional creative service, not an automatic tool. I use several AI technologies, but the idea, script, scene design, product accuracy checks, editing and sound design are all handled by me for your brand."),
    ("How is an AI ad agency different from traditional production?", "Traditional production needs a studio, a crew and a shoot day. In an AI ad film the same creative process (idea, script, scene plan, editing) is kept, while the shooting stage is done with AI-assisted production. That lets us try different locations and concepts without reshooting."),
]
ads = f'''<section class="bd-sv-hero"><div class="bd-sv-hero-copy"><p class="eyebrow">BUSE DIGITAL · AI AD FILMS &amp; VIDEO</p>
<h1>Turn your brand’s story into a video people actually watch, with an AI ad film.</h1>
<p class="bd-service-lead">No shoot, no set, no models. Starting from your product photos, I create brand-specific AI ad videos that stop the scroll on social media. Idea, script, production, editing and sound in one place: not a template, but an ad film built for your brand.</p>
{facts([("2–7 days", "average delivery"), ("9:16 · 16:9 · 1:1", "for every channel"), ("1 revision included", "in every project"), ("No shoot needed", "no studio, set or crew")])}
{ctas()}</div>
<div class="bd-sv-hero-media">{video("/assets/ruffles-reklam-filmi.mp4", "/assets/ruffles-kapak.jpg", "Ruffles | Ketchup — AI ad film", "Food · Snacks", "Ruffles | Ketchup", stamp=False)}</div></section>
{section("WHAT I DELIVER", "What the AI ad video service includes", cards([
    ("Brand-specific ad idea and script", "I analyze your product and audience, then prepare the concept and script."),
    ("Cinematic scenes", "I show your product in a studio, in nature, in a luxury venue or in any setting you can imagine."),
    ("Editing, music and sound", "Rhythm, transitions, on-screen text, music and voice-over when needed."),
    ("Formats for every channel", "Vertical or horizontal delivery for Reels, Stories, TikTok, YouTube and your website."),
]))}
{section("SAMPLE WORK", "AI ad film examples", '<div class="bd-pg">' +
    video("/assets/media/kozmetik/cerave-nemlendirici-losyon.mp4", "/assets/posters/cerave-nemlendirici-losyon-kapak.jpg", "CeraVe | A Moisture Break in the Snow — AI ad film", "Cosmetics · Personal care", "CeraVe | A Moisture Break in the Snow", stamp=False) +
    video("/assets/media/gida-icecek/dr-oetker-kabartma-tozu.mp4", "/assets/posters/dr-oetker-kabartma-tozu-kapak.jpg", "Dr. Oetker | Powdered-Sugar Home Cake — AI ad film", "Food", "Dr. Oetker | Powdered-Sugar Home Cake") +
    video("/assets/media/isletme-tanitimi/%C4%B0%C5%9Fletme%20Tan%C4%B1t%C4%B1m%C4%B1%20(2).mp4", "/assets/posters/01e577d66c6126f478.jpg", "Luxury Hotel Experience — AI ad film", "Hotels & Tourism", "Luxury Hotel Experience") +
    '</div><p class="bd-sv-more"><a href="/portfoy.html#/calismalarim?tab=ai" data-set-lang="en">See all my ad film work →</a></p>', "Tap a video to play it.")}
{section("PROCESS", "Your AI ad film in four steps", steps([
    ("Free quote", "Fill in the form or message me on Instagram. We talk about your product, goal and where the video will run, and I prepare a quote for your scope."),
    ("Concept and scene plan", "I prepare the ad idea, script and scene-by-scene flow in your brand’s voice and send it for your approval before production."),
    ("Production", "Using your product photos as reference, I produce the scenes with AI and check packaging, logo and colors in every scene."),
    ("Editing and delivery", "I add editing, music, sound and on-screen text and deliver in the formats you need. One revision is included; delivery averages 2–7 days."),
]))}
<section class="bd-sv-sec bd-sv-proof"><div class="bd-sv-proof-copy"><p class="eyebrow">REAL COLLABORATION</p><h2>raHun — “Kelebek” music video</h2><p>For the band raHun’s song “Kelebek”, I created an AI-assisted music video, turning the feeling of the song into a scene-by-scene visual story.</p><p>{PROOF}</p></div>
<figure class="bd-pg-item bd-sv-proof-media"><div class="bd-pg-media"><video src="/assets/media/gercek-isbirlikleri/collaboration-rahun.mp4" poster="/assets/posters/f5dfd7d339d8c2aec7.jpg" controls playsinline preload="none" aria-label="raHun Kelebek AI music video"></video>{STAMP}</div></figure></section>
{section("FAQ", "Questions about AI ad films", faq(ad_faq))}
{end_cta("Let’s plan your brand’s AI ad film together", "Tell me about your product and goal, and I will prepare a free quote for your scope.")}'''
PAGES["ai-advertising-films.html"] = ("ai-advertising-films.html", "AI Ad Films & AI Video Ads for Brands | Buse Digital AI Creative Studio",
    "Brand-specific AI ad videos and ad films: concept, script, cinematic scenes, editing and sound. No shoot and no set. Free quote.",
    ads, [faq_ld(ad_faq)], [("Home", "/en/"), ("Services", "/en/services.html"), ("AI Ad Films & Video", "/en/ai-advertising-films.html")])

# ---------------------------------------------------------------- ÜRÜN GÖRSELLERİ
pv_faq = [
    ("Will my product, packaging and logo look correct?", "I work from your product photos. Packaging, logo, color and product details are checked in every image; images with wrong details are fixed or regenerated before delivery."),
    ("Is a phone photo enough?", "Yes, most of the time. A clear phone photo taken in good light is enough to start. If different sides of the product will show, I may ask for photos from a few angles."),
    ("How many images do you create?", "The number depends on your needs. I can work on anything from a single campaign image to every product in a collection."),
    ("Which formats do you deliver?", "E-commerce sites and marketplaces, Instagram posts (1:1, 4:5), Stories and Reels (9:16), and any size you need for websites and ad placements."),
    ("How long does delivery take?", "On average 2–7 days, depending on the number of images and the scope. The exact time is stated in the quote."),
    ("Do I get a revision?", "Yes, one revision is included in every project. Additional revisions are priced separately, depending on the request."),
    ("How much does it cost?", "Every project is different, so I have no fixed price list. Pricing depends on the number of images, the scope of the concept and the AI tools used. I prepare a free quote for your brand."),
    ("Is this an AI product photo app?", "No. I do not offer a ready-made app or automatic tool. I define a concept for your product, produce each image individually and check packaging, logo and color accuracy before delivery. You are buying an AI product photography service."),
]
pv = f'''<section class="bd-sv-hero"><div class="bd-sv-hero-copy"><p class="eyebrow">BUSE DIGITAL · AI PRODUCT &amp; CAMPAIGN VISUALS</p>
<h1>AI product photography: your product stays the same, its presentation goes up a level.</h1>
<p class="bd-service-lead">No studio rental, no photographer, no set. I turn a product photo you took on your phone into professional visuals for e-commerce, social media and campaigns. Packaging, logo and colors are preserved, and every image is prepared one by one in your brand’s language.</p>
{facts([("2–7 days", "average delivery"), ("1:1 · 4:5 · 9:16", "for every channel"), ("1 revision included", "in every project"), ("No shoot needed", "no studio, set or crew")])}
{ctas()}</div>
<div class="bd-sv-hero-media"><figure class="bd-pg-item"><div class="bd-pg-media"><img src="/assets/matara-sonra.webp" alt="Water bottle — campaign visual created with AI" loading="eager">{STAMP}</div><figcaption><span class="bd-pg-sector">From phone to campaign</span><strong>A single photo shot in dim home light becomes a studio-quality campaign visual.</strong><small>{DISCLAIMER}</small></figcaption></figure></div></section>
{section("WHAT I DELIVER", "What the AI product photography service includes", cards([
    ("E-commerce product visuals", "Clean backgrounds and sharp details for marketplaces and your website."),
    ("Campaign and lifestyle scenes", "I show your product in the right atmosphere, in your audience’s own world."),
    ("Collections, launches and virtual try-on", "Multiple product visuals in one light and one visual language; for clothing, product try-on with AI models."),
    ("Social media formats", "1:1, 4:5 and 9:16 for Instagram posts, Stories, ads and cover images."),
]))}
{section("SAMPLE WORK", "AI product photo examples", '<div class="bd-pg">' +
    image("/assets/media/hizmet/urun/coca.webp", "Coca-Cola | A Sip of Cinema — AI product visual", "Food & Beverage", "Coca-Cola | A Sip of Cinema") +
    image("/assets/media/hizmet/urun/parfum.webp", "Golden Touch | Perfume Collection — AI product visual", "Cosmetics · Perfume", "Golden Touch | Perfume Collection") +
    image("/assets/media/hizmet/urun/zen.webp", "Zen Diamond | Ring Collection — AI product visual", "Jewelry", "Zen Diamond | Ring Collection") +
    image("/assets/media/hizmet/urun/canta.webp", "Bag Collection | Digital Showcase — AI product visual", "E-commerce · Fashion", "Bag Collection | Digital Showcase") +
    image("/assets/media/hizmet/urun/ulker.webp", "Ülker | Pistachio Chocolate — AI product visual", "Food", "Ülker | Pistachio Chocolate") +
    image("/assets/media/hizmet/urun/kiko.webp", "KIKO Milano | The Effect of Color — AI product visual", "Cosmetics · Illustration", "KIKO Milano | The Effect of Color") +
    '</div><p class="bd-sv-more"><a href="/portfoy.html" data-set-lang="en">See all my visual work →</a></p>')}
{section("PROCESS", "Your AI product visuals in four steps", steps([
    ("Free quote", "We talk about your product, how many images you want and where they will be used, and I prepare a quote for your scope."),
    ("Concept", "I define the scene, light and color concept that fits your product and brand, and send it for your approval."),
    ("Production", "Using your product photos as reference, I produce the images and check packaging, logo, color and details one by one."),
    ("Revision and delivery", "One revision is included in every project. I deliver the images in the formats you need, on average within 2–7 days."),
]))}
{section("WHY ME", "Realism, product accuracy and speed", '<p>The biggest worry brands have about AI visuals is a distorted product. That is why I compare packaging, logo and colors with the real product in every image. My goal is for people to ask, “Is this a real shoot?”</p><p>' + PROOF + '</p>')}
{section("FAQ", "Questions about AI product photography", faq(pv_faq))}
{end_cta("Let’s plan the first visual for your product", "Send me a photo and tell me your goal, and I will prepare a free quote for your scope.")}'''
PAGES["ai-product-visuals.html"] = ("ai-product-visuals.html", "AI Product Photography & Campaign Visuals | Buse Digital AI Creative Studio",
    "Turn a phone photo into studio-quality product and campaign visuals with AI. Packaging, logo and colors stay accurate. Free quote.",
    pv, [faq_ld(pv_faq)], [("Home", "/en/"), ("Services", "/en/services.html"), ("AI Product & Campaign Visuals", "/en/ai-product-visuals.html")])

# ---------------------------------------------------------------- ANİMASYON & MASKOT
an_faq = [
    ("What is a brand animation?", "A short 3D animated ad that places your product inside a story, made for social media. The viewer follows the story instead of skipping an ad."),
    ("Can I buy a ready-made mascot?", "Yes. You can buy one of my ready-made mascots exclusively for your brand, or have a new character designed for you."),
    ("Can you put my product in the Muse & Cembo series?", "Yes. I can place your product naturally into an episode of my own animation series, so your brand reaches an existing audience."),
    ("How long does delivery take?", "On average 2–7 days after one revision, depending on the scope. The exact time is stated in the quote."),
    ("How much does it cost?", "Every project is different, so I have no fixed price list. I prepare a free quote based on the scope."),
]
anim = f'''<section class="bd-sv-hero"><div class="bd-sv-hero-copy"><p class="eyebrow">BUSE DIGITAL · BRAND ANIMATION &amp; MASCOTS</p>
<h1>Your brand deserves more than a logo: a character people remember.</h1>
<p class="bd-service-lead">I create 3D animated ads that place your product inside a fun story, and mascots made for your brand. People don’t watch ads; they watch stories.</p>
{facts([("2–7 days", "average delivery"), ("With sound & music", "ready to publish"), ("1 revision included", "in every project"), ("9:16 · 16:9", "Reels, TikTok, YouTube")])}
{ctas()}</div>
<div class="bd-sv-hero-media">{video("/assets/media/animasyon/cilek-cocuk-odasi.mp4", "/assets/posters/cilek-cocuk-odasi-kapak.jpg", "Çilek | Baby Room Animated Ad — AI brand animation", "Mother & Baby · Furniture", "Çilek | Baby Room Animated Ad")}</div></section>
{section("WHAT I DELIVER", "What the brand animation service includes", cards([
    ("Brand animation ads", "Short animated ads that place your product in a story and get watched on social media."),
    ("Mascot and character design", "An original character that suits your brand’s personality and works in different poses and expressions."),
    ("Script and story", "A hook that grabs the viewer in the first second, a clear flow and natural product placement."),
    ("Series content and product placement", "Short ad series, or placing your product in my Muse & Cembo series."),
]))}
{section("SAMPLE WORK", "Selected brand animations", '<div class="bd-pg">' +
    video("/assets/media/animasyon/robot-reklam-konsepti.mp4", "/assets/posters/robot-reklam-konsepti-kapak.jpg", "The Tired Robot Vacuum | AI ad concept — AI brand animation", "Home & Living · Concept piece", "The Tired Robot Vacuum | AI Ad Concept", note="Not made for a specific brand: a sample concept showing that a product can be a character. AI portfolio piece.", stamp=False) +
    video("/assets/media/hizmet/animasyon/prodoctor.mp4", "/assets/posters/ee5dac4643e0cef264.jpg", "Prodoctor | The Brand Inside the Story — AI brand animation", "Health · Pregnancy test", "Prodoctor | The Brand Inside the Story") +
    video("/assets/media/animasyon/IMG_4575.MP4", "/assets/posters/b6dac1b73d0f8c991d.jpg", "Atasay | Brand Story with Characters — AI brand animation", "Jewelry", "Atasay | Brand Story with Characters") +
    video("/assets/media/muse-cembo/muse-cembo.mp4", "/assets/media/muse-cembo/muse-cembo.webp", "Muse & Cembo | Original Animation Series", "My own series · @evreninanimasyonu", "Muse & Cembo | Original Animation Series", note="An original animation series whose characters and story are mine.", stamp=False) +
    '</div><p class="bd-sv-more"><a href="/portfoy.html" data-set-lang="en">See all my animations →</a></p>', "Tap a video to play it.")}
{section("MASCOTS", "Characters that become the face of your brand", '<p>You can buy one of my ready-made mascots exclusively for your brand, or have a new character designed for you.</p><div class="bd-pg">' +
    "".join(f'<figure class="bd-pg-item"><div class="bd-pg-media"><img src="/assets/media/hizmet/animasyon/{f}.webp" alt="{n} mascot" loading="lazy">{STAMP}</div><figcaption><strong>{n}</strong><small>{d}</small></figcaption></figure>'
            for f, n, d in [("zensu", "Zensu", "Buse Digital’s own mascot"), ("lila", "Lila", "For beauty and cosmetics brands"), ("moko", "Moko", "For cafés and coffee brands"), ("leo", "Leo", "For finance and banking brands")]) +
    '</div><p class="bd-sv-more"><a href="/maskotlar.html" data-set-lang="en">See all mascots →</a></p>')}
{section("PROCESS", "Your brand animation in four steps", steps([
    ("Free quote", "We talk about your brand, your product and where the animation will run, and I prepare a quote for your scope."),
    ("Character and story", "I design the character or mascot and send the story and script for your approval."),
    ("Animation production", "I produce the scenes as AI-assisted 3D animation, keeping your product’s packaging, logo and colors accurate."),
    ("Sound, editing and delivery", "I add music, sound and on-screen text, and deliver on average within 2–7 days after one revision."),
]))}
<section class="bd-sv-sec"><p class="eyebrow">MY OWN ANIMATION SERIES</p><h2>Your brand in the story, with Muse &amp; Cembo</h2><p>The Muse &amp; Cembo series, whose characters and story I create myself, is published on <a href="https://www.instagram.com/evreninanimasyonu/" target="_blank" rel="noopener">@evreninanimasyonu</a>. In the last 30 days it reached <strong>3,800,085 views</strong> and <strong>1,911,394 viewers</strong>, mostly from Reels <small>({STATS_NOTE})</small>.</p><p>I can place your product in an episode of this series and bring your brand to a ready-made audience. There is also a new character: Devo, Muse &amp; Cembo’s baby, who is already eager to collaborate with brands. Baby and kids’ products, toys, baby care, clothing and mother-and-baby brands can become part of the story with Devo.</p><p class="bd-sv-more"><a href="/assets/muse-cembo-medya-kiti.pdf">Download the media kit (PDF, Turkish) →</a></p></section>
{section("FAQ", "Good to know", faq(an_faq))}
{end_cta("Let’s create your brand’s character together", "Tell me about your brand and your goal, and I will prepare a free quote for your scope.")}'''
PAGES["brand-animation-mascots.html"] = ("brand-animation-mascots.html", "Brand Animation & Custom Mascots | Buse Digital AI Creative Studio",
    "3D animated ads and custom brand mascots made with AI. Place your product inside a story. Free quote.",
    anim, [faq_ld(an_faq)], [("Home", "/en/"), ("Services", "/en/services.html"), ("Animation & Mascots", "/en/brand-animation-mascots.html")])

# ---------------------------------------------------------------- SOSYAL MEDYA
sm_faq = [
    ("Which platforms do you manage?", "Instagram, TikTok and YouTube. We agree on the platforms and posting frequency when planning."),
    ("Do I need to shoot anything?", "No. I produce the content with AI, so no shoot, studio or model is needed."),
    ("Do I approve content before it is posted?", "Yes. I produce the monthly content and send it for your approval before it goes live."),
    ("What is AI UGC?", "Natural, UGC-style product videos where an AI character speaks to the camera."),
    ("How much does it cost?", "Every brand is different, so I have no fixed price list. I prepare a free quote based on the platforms, content types and frequency."),
]
sm = f'''<section class="bd-sv-hero"><div class="bd-sv-hero-copy"><p class="eyebrow">BUSE DIGITAL · SOCIAL MEDIA MANAGEMENT</p>
<h1>Not just posts: a sustainable content routine that fits your brand.</h1>
<p class="bd-service-lead">From the content plan to Reels, from AI UGC videos to animation series, I plan, produce and prepare your social media content for posting. Because I produce it with AI, no shoot, studio or model is needed.</p>
{facts([("Instagram · TikTok · YouTube", "all platforms"), ("Reels · Post · Story", "every format"), ("Produced with AI", "no shoot needed"), ("Scope to your needs", "individual plan")])}
{ctas(("Get a Free Quote", "/en/contact.html"), ("Message on Instagram", IG))}</div>
<div class="bd-sv-hero-media">{video("/assets/media/muse-cembo/muse-cembo.mp4", "/assets/media/muse-cembo/muse-cembo.webp", "Muse & Cembo | Original Animation Series", "Reels · animation series", "Muse & Cembo | @evreninanimasyonu", note="An original animation series I publish on my own account.", stamp=False)}</div></section>
{section("WHAT I DELIVER", "What the service includes", cards([
    ("Content planning", "A monthly content calendar that fits your goals and your brand’s voice."),
    ("Reels and visual production", "Posts, carousels, Stories and Reels produced with AI."),
    ("Captions", "Descriptions, hashtag suggestions and short texts in your brand’s voice."),
    ("Account management", "Scheduling and running the posting process on the agreed platforms."),
    ("AI UGC and avatar content", "Natural product explanations from AI characters speaking to the camera."),
    ("Animation series", "Short animated content with characters made for your brand."),
    ("Visual consistency", "All content matches your colors, style and brand identity."),
    ("Monthly review", "I check which content gets watched most and update next month’s plan."),
]))}
{section("ACCOUNTS I MANAGE", "My own accounts, last 30 days", f'''<p>I plan, produce and post for both of my Instagram accounts myself. The figures come straight from Instagram’s Professional Dashboard.</p><div class="bd-sv-grid4"><div class="bd-sv-card"><h3>@busedigitalstudio</h3><p><strong>211,035 views · 144,536 viewers</strong><br>The account where I share my AI work. Most views come from Reels.</p></div><div class="bd-sv-card"><h3>@evreninanimasyonu</h3><p><strong>3,800,085 views · 1,911,394 viewers</strong><br>The account where my Muse &amp; Cembo animation series is published. 3.8 million views came from Reels.</p></div></div><p><small>Source: {STATS_NOTE}.</small></p>''')}
{section("PROCESS", "Your content routine in four steps", steps([
    ("Request form", "You fill in a short form, and I learn about your brand, your accounts and your goals."),
    ("Plan and quote", "I plan which platforms, how often and which content types we use, and prepare a quote for your scope."),
    ("Production and approval", "I produce the monthly content and send it for your approval before posting."),
    ("Posting and review", "I publish on the planned calendar and update the plan at the end of the month based on results."),
]))}
{section("FAQ", "Good to know", faq(sm_faq))}
{end_cta("Let’s plan your brand’s social media together", "Tell me about your brand and your accounts, and I will prepare a free quote for your scope.")}'''
PAGES["social-media-management.html"] = ("social-media-management.html", "Social Media Management with AI Content | Buse Digital AI Creative Studio",
    "Content plan, AI-produced Reels, UGC and animation, and posting for Instagram, TikTok and YouTube. No shoot needed. Free quote.",
    sm, [faq_ld(sm_faq)], [("Home", "/en/"), ("Services", "/en/services.html"), ("Social Media Management", "/en/social-media-management.html")])

# ---------------------------------------------------------------- META REKLAM
mt_faq = [
    ("What do you set up and manage?", "I define the goal of the ad (sales, messages, followers or visits) and who it is shown to, produce the creatives, set up the campaign, and follow results with improvement suggestions."),
    ("Are ad creatives included?", "Yes. I produce the image and video ad creatives with AI."),
    ("Can you guarantee results?", "No one can guarantee ad results, because they depend on the product, the audience, competition and budget. I work to improve them through creatives and targeting."),
    ("How much does it cost?", "Every brand is different, so I have no fixed price list. I prepare a free quote based on your goal and scope."),
]
mt = f'''<section class="bd-sv-hero"><div class="bd-sv-hero-copy"><p class="eyebrow">BUSE DIGITAL · META ADS MANAGEMENT</p>
<h1>Good content earns its value when it reaches the right audience.</h1>
<p class="bd-service-lead">I produce scroll-stopping ad creatives for your Instagram and Facebook ads with AI, and plan the audience, campaign structure and ad process around your goal.</p>
{facts([("Instagram · Facebook", "Meta ads"), ("Creatives included", "image and video"), ("Audience", "built around your brand"), ("Scope to your needs", "individual plan")])}
{ctas()}</div>
<div class="bd-sv-hero-media">{video("/assets/ruffles-reklam-filmi.mp4", "/assets/ruffles-kapak.jpg", "Ruffles | Ketchup — ad creative", "Ad creative · strong opening", "Ruffles | Ketchup", stamp=False)}</div></section>
{section("WHAT I DELIVER", "What the service includes", cards([
    ("Goal and audience analysis", "Clarifying the ad’s goal (sales, messages, followers, visits) and who will see it."),
    ("Ad creatives", "Image and video ads that grab attention in the first second, produced with AI."),
    ("Campaign setup", "Structuring the campaign, ad sets and ads to match your goal."),
    ("Follow-up and improvement", "Improving ads with creative and targeting suggestions based on results."),
]))}
{section("AD CREATIVES", "Creatives that stop the scroll", '<p>An ad’s success is largely decided in the first seconds.</p><div class="bd-pg">' +
    video("/assets/media/animasyon/cilek-cocuk-odasi.mp4", "/assets/posters/cilek-cocuk-odasi-kapak.jpg", "Çilek | Baby Room", "Animated ad creative", "Çilek | Baby Room") +
    video("/assets/media/kozmetik/cerave-nemlendirici-losyon.mp4", "/assets/posters/cerave-nemlendirici-losyon-kapak.jpg", "CeraVe | A Moisture Break in the Snow", "Product-focused ad creative", "CeraVe | A Moisture Break in the Snow", stamp=False) +
    video("/assets/media/kozmetik/Ki%C5%9Fisel%20Bak%C4%B1m.mp4", "/assets/posters/3bf58c43112525f910.jpg", "Personal Care | Daily Ritual", "AI UGC · character speaking to camera", "Personal Care | Daily Ritual", stamp=False) +
    '</div><p class="bd-sv-more"><a href="/en/ai-advertising-films.html">Explore the AI ad film service →</a> · <a href="/portfoy.html" data-set-lang="en">All my work →</a></p>', "Tap a video to play it.")}
{section("PROCESS", "Your ad live in four steps", steps([
    ("Free quote", "We talk about the ad’s goal, your audience and your budget expectations, and I prepare a quote for your scope."),
    ("Creative production", "I produce the images and videos for the ad with AI and send them for your approval."),
    ("Campaign setup", "I structure the campaign for your goal and audience and prepare it to go live."),
    ("Follow-up and improvement", "I follow the results and suggest creatives and targeting that work better."),
]))}
{section("FAQ", "Good to know", faq(mt_faq))}
{end_cta("Let’s plan your Meta ads together", "Tell me about your goal and your audience, and I will prepare a free quote for your scope.")}'''
PAGES["meta-ads-management.html"] = ("meta-ads-management.html", "Meta Ads Management & AI Ad Creatives | Buse Digital AI Creative Studio",
    "Instagram and Facebook ads: AI-produced creatives, audience and campaign setup, follow-up and improvement. Free quote.",
    mt, [faq_ld(mt_faq)], [("Home", "/en/"), ("Services", "/en/services.html"), ("Meta Ads Management", "/en/meta-ads-management.html")])

# ---------------------------------------------------------------- WEB TASARIMI
wd_faq = [
    ("Are the domain and hosting included in the price?", "No. Domain purchase and renewal fees are not included in the website design fee and are charged separately. Hosting and any third-party service fees are also stated separately in the quote."),
    ("Will my site look right on a phone?", "Yes. Every site I build is checked separately on phone, tablet and desktop, so menus, buttons and forms work on every screen."),
    ("Will my site show up on Google?", "I register your site with Google Search Console, submit the sitemap and set up page titles and descriptions, so Google can find and crawl it. Search ranking depends on competition and time, so it cannot be guaranteed."),
    ("Who prepares the images and text?", "If you like, I produce brand-specific images with AI, or I use your real photos of your business and brand; it can also be a mix of both. I prepare the text from the information you give me and send it for your approval."),
    ("How long does a site take?", "It varies by request; building a website takes at least 5 days. The exact time is stated in the quote, depending on the number of pages and features."),
    ("Do I get a revision?", "Yes, one revision is included in every project. Additional revisions are priced separately, depending on the request."),
    ("How much does it cost?", "Every site is different, so I have no fixed price list. Pricing depends on the number of pages, features and scope. I prepare a free quote for your business."),
]
wd = f'''<section class="bd-sv-hero bd-sv-hero-wide"><div class="bd-sv-hero-copy"><p class="eyebrow">BUSE DIGITAL · WEBSITE DESIGN</p>
<h1>Let your brand’s digital storefront build trust at first glance.</h1>
<p class="bd-service-lead">I build websites that explain your brand well, look flawless on a phone and lead visitors to ask for a quote. For images, I can produce brand-specific visuals with AI or use your own real photos.</p>
{facts([("Mobile-friendly", "right on every screen"), ("Google-ready", "Search Console + sitemap"), ("AI or real images", "to suit your brand"), ("At least 5 days", "depends on the request"), ("1 revision included", "in every project")])}
{ctas()}</div>
<div class="bd-sv-hero-media"><figure class="bd-pg-item"><div class="bd-pg-media"><img src="/assets/media/hizmet/web/anasayfa-masaustu.webp" alt="busedigitalstudio.com — desktop view" loading="eager"></div><figcaption><strong>busedigitalstudio.com</strong><small>I designed this site from start to finish myself, and I keep developing it.</small></figcaption></figure></div></section>
{section("WHAT I DELIVER", "What this service includes", cards([
    ("Design that fits your brand identity", "A custom interface built around your logo, colors and tone of voice; no template look."),
    ("Mobile-friendly structure", "Fast-loading pages that look right on phone, tablet and computer."),
    ("Original AI images or real photos", "I produce brand-specific images with AI, or use your real photos of your business and brand."),
    ("Google-ready foundation", "Page titles, descriptions, a sitemap and Google Search Console registration."),
    ("Contact and quote form", "A form that sends enquiries to your email, plus Instagram and email buttons."),
    ("Service, portfolio and blog pages", "A page flow that explains your business and leads customers to ask for a quote."),
    ("Visitor tracking", "Google Analytics set up with cookie consent, so you can see who visits your site."),
    ("Domain connection", "I connect the domain you bought to the site and publish it securely over https."),
]))}
{section("LIVE REFERENCE", "The site you are browsing is my own work", '<p>I designed the Buse Digital AI Creative Studio site from start to finish myself, and I keep developing it.</p><div class="bd-pg">' +
    "".join(f'<figure class="bd-pg-item"><div class="bd-pg-media"><img src="/assets/media/hizmet/web/{f}-masaustu.webp" alt="{esc(t)} — desktop view" loading="lazy"></div><figcaption><strong>{esc(t)}</strong><small>{esc(d)}</small></figcaption></figure>'
            for f, t, d in [("portfoy", "Portfolio organized by industry", "Brands pick their own industry and see the relevant work in one tap."),
                            ("hizmet", "Sales-focused service page", "Examples, process, FAQ and a quote button on the same page."),
                            ("blog", "SEO-friendly blog", "Table of contents, structured data for Google and internal links.")]) + '</div>')}
<section class="bd-sv-sec"><p class="eyebrow">FOR RESTAURANTS &amp; CAFÉS</p><h2>QR digital menu</h2><p>Customers scan the QR code on the table, and the menu opens on their phone with no app to download. The QR code stays the same when a price changes, and the menu is updated within minutes.</p><ul><li>Turkish and English language options</li><li>Fast switching between categories and product search</li><li>Product photo, description and allergen information</li><li>Designed with your business’s logo and colors</li></ul><p class="bd-sv-more"><a href="/qr-menu/luna-coffee/">See the sample menu →</a><br><small>Luna Coffee &amp; Bistro in the sample is a fictional business; the products and prices are demo content.</small></p></section>
{section("PROCESS", "Your website live in four steps", steps([
    ("Free quote", "We talk about your business, your audience and the pages you want on the site, and I settle the scope and price."),
    ("Page plan and design", "I plan the menus, page order and the path a visitor will follow, and send the design for your approval."),
    ("Development and content", "I code the site, place the text and produce brand-specific images with AI."),
    ("Testing and launch", "I test mobile and desktop views, forms and links, publish the site and introduce it to Google."),
]))}
{section("FAQ", "Good to know", faq(wd_faq))}
{end_cta("Let’s plan your website together", "Tell me about your business, and I will prepare a free quote for your scope.")}'''
PAGES["web-design.html"] = ("web-design.html", "Website Design for Brands, AI or Real Images | Buse Digital AI Creative Studio",
    "Custom, mobile-friendly, Google-ready websites with AI-produced or real images, contact forms and analytics. Free quote.",
    wd, [faq_ld(wd_faq)], [("Home", "/en/"), ("Services", "/en/services.html"), ("Website Design", "/en/web-design.html")])

# ---------------------------------------------------------------- HAKKIMDA
about = f'''<section class="bd-sv-hero"><div class="bd-sv-hero-copy"><p class="eyebrow">ABOUT</p><h1>Who is Buse Vatansever?</h1>
<p class="bd-service-lead">Buse Vatansever is an AI creator based in Edirne, Türkiye, and the founder of Buse Digital AI Creative Studio. She creates AI-powered ad films, product visuals, AI avatars, 3D animation and UGC-style content, and does digital marketing and web design for brands. She is also the creator of Evren’s Animation (@evreninanimasyonu), where the Muse &amp; Cembo series is published.</p>
{ctas(("Work with Me", "/en/contact.html"), ("Message on Instagram", IG))}</div>
<div class="bd-sv-hero-media"><figure class="bd-pg-item"><div class="bd-pg-media"><img src="/assets/media/hakkimda/about.webp?v=20261120-2" alt="Buse Vatansever, founder of Buse Digital AI Creative Studio" loading="eager"></div></figure></div></section>
<section class="bd-sv-sec"><p>I turn brands’ stories into content that gets watched and remembered with AI. Ad film, product visual, UGC or animation: I produce all of it myself, from start to finish. You talk to me directly about your idea, and I share the process with you step by step.</p><p>I use AI not as a shortcut, but as a tool that expands creativity. My aim is always the same: content that sets your brand apart and actually works.</p></section>
{section("EXPERTISE", "What I do", cards([
    ("AI advertising", "Ad films, campaign videos and product visuals that need no shoot or set."),
    ("AI avatars", "Photorealistic digital characters and digital models made for brands."),
    ("3D animation", "Brand mascots, story-driven animated ads and custom animations."),
    ("UGC", "Product videos in the language of user content, made for social media."),
    ("Digital marketing", "Social media content planning and Meta ads management."),
    ("Web design", "Mobile-friendly websites that reflect your brand’s identity."),
]))}
<section class="bd-sv-sec"><p class="eyebrow">EVREN’S ANIMATION</p><h2>My own animation project</h2><p>Evren’s Animation is my 3D animation project, with characters and scripts I create myself. The Muse &amp; Cembo series is published on this account and reached <strong>3,800,085 views</strong> in the last 30 days (as of December 8, 2026). The series’ newest character is Devo, Muse &amp; Cembo’s baby.</p></section>
{section("EXPERIENCE", "Selected experience", cards([
    ("AI music video", "I created an AI-assisted music video for the band raHun’s song “Kelebek”."),
    ("Social media management", "I run the @busedigitalstudio Instagram account, where I share my AI work, myself: from content plan to production and posting."),
    ("My own animation series", "I produce and manage the Muse & Cembo series on @evreninanimasyonu myself, from character design to script."),
]))}
{section("WHERE AND HOW I WORK", "Based in Edirne, working online", '<p>I am based in Edirne, Türkiye. Because I run projects online, we can work together wherever you are. I follow every project personally, one to one, from idea to delivery.</p><ul><li><strong>Name:</strong> Buse Vatansever</li><li><strong>Title:</strong> AI creator · founder of Buse Digital AI Creative Studio</li><li><strong>Location:</strong> Edirne / Merkez, Türkiye</li><li><strong>Projects:</strong> Buse Digital AI Creative Studio, Evren’s Animation (Muse &amp; Cembo)</li><li><strong>Links:</strong> <a href="https://www.instagram.com/busedigitalstudio/" target="_blank" rel="noopener">@busedigitalstudio</a> · <a href="https://www.instagram.com/evreninanimasyonu/" target="_blank" rel="noopener">@evreninanimasyonu</a> · <a href="https://youtube.com/@hicfarketmedinmi" target="_blank" rel="noopener">YouTube</a></li></ul>')}
{end_cta("Let’s work together", "One-to-one communication, one hand from idea to delivery, and fast revisions.")}'''
PAGES["about.html"] = ("about.html", "About Buse Vatansever | Buse Digital AI Creative Studio",
    "Buse Vatansever is an AI creator in Edirne, Türkiye, and founder of Buse Digital AI Creative Studio: ad films, product visuals, avatars, animation and web design.",
    about, [{"@context": "https://schema.org", "@type": "Person", "name": "Buse Vatansever",
             "jobTitle": "AI Creator, Founder of Buse Digital AI Creative Studio",
             "url": SITE + "/en/about.html",
             "address": {"@type": "PostalAddress", "addressLocality": "Edirne", "addressCountry": "TR"},
             "sameAs": ["https://www.instagram.com/busedigitalstudio/", "https://www.instagram.com/evreninanimasyonu/", "https://youtube.com/@hicfarketmedinmi"]}],
    [("Home", "/en/"), ("About", "/en/about.html")])

# ---------------------------------------------------------------- İLETİŞİM
contact = f'''<section class="bd-sv-hero"><div class="bd-sv-hero-copy"><p class="eyebrow">CONTACT</p><h1>Let’s create together.</h1>
<p class="bd-service-lead">Tell me about your brand, your product or the story you want to tell. A short brief is enough to begin; we will shape the scope together. I reply within one business day, and the quote is free.</p></div></section>
<section class="bd-sv-sec"><h2>Choose how to reach me</h2><div class="bd-contact-grid">
<a class="bd-contact-card" href="{IG}" target="_blank" rel="noopener"><strong>Instagram</strong><span>Message @busedigitalstudio directly. The fastest way to show me your product or references.</span></a>
<a class="bd-contact-card" href="{MAIL}"><strong>Email</strong><span>info@busedigitalstudio.com<br>Send your brief, product photos and questions.</span></a>
<a class="bd-contact-card" href="{WA}" target="_blank" rel="noopener"><strong>WhatsApp (messages only)</strong><span>0543 642 76 94<br>Please write a message; I do not take calls on this number.</span></a>
<a class="bd-contact-card" href="/#/iletisim" data-set-lang="en"><strong>Project enquiry form</strong><span>The detailed form takes about 2 minutes. Reply within one business day.</span></a>
</div></section>
{section("WHAT TO INCLUDE", "A short brief is enough", '<ul><li>Your brand or company name, and a website or Instagram link</li><li>What you need: ad film, product visuals, animation, social media, Meta ads or a website</li><li>Where the content will be used and when you need it</li><li>A few product photos or examples you like, if you have them</li></ul><p>I do not have fixed public prices. I prepare an individual quote for every project based on its scope.</p>')}
{end_cta("Ready when you are", "Send me a message, and I will come back with a quote for your specific scope.", ("Message on Instagram", IG))}'''
PAGES["contact.html"] = ("contact.html", "Contact & Free Quote | Buse Digital AI Creative Studio",
    "Contact Buse Digital AI Creative Studio for a free quote: Instagram, email, WhatsApp or the project enquiry form.",
    contact, None, [("Home", "/en/"), ("Contact", "/en/contact.html")])


def main():
    os.makedirs(OUT, exist_ok=True)
    for fname, (slug, title, desc, body, ld, crumbs) in PAGES.items():
        with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
            f.write(page(slug, title, desc, body, ld, crumbs))
        print("yazıldı:", os.path.join("en", fname))


if __name__ == "__main__":
    main()
