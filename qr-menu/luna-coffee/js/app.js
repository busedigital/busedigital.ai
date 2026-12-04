/* ======================================================================
   QR MENÜ — uygulama kodu (tüm müşterilerde aynı kalır)
   Veriyi data/menu-data.js dosyasından okur ve sayfayı oluşturur.
   İleride yönetim paneli eklenince yalnızca loadMenuData() değişecek.
   ====================================================================== */
(function () {
  "use strict";

  /* ---------- 1) VERİ KAYNAĞI ----------
     Şimdilik: data/menu-data.js içindeki window.MENU_DATA
     İleride (panel): return fetch("/api/menu/luna").then(r => r.json());  */
  function loadMenuData() {
    return Promise.resolve(window.MENU_DATA);
  }

  /* ---------- 2) ARAYÜZ METİNLERİ ---------- */
  var UI = {
    tr: {
      search: "Menüde ara… (ör. latte, tatlı)",
      empty: "Aramanızla eşleşen ürün bulunamadı.",
      items: "ürün", item: "ürün",
      demo: "Demo menü — ürünler, fiyatlar ve iletişim bilgileri örnek içeriktir.",
      allergensTitle: "Alerjen bilgisi",
      allergensText: "Ürünlerdeki kısaltmalar aşağıdaki alerjenleri gösterir. Alerjiniz varsa lütfen sipariş öncesi personelimize danışın.",
      allergens: "Alerjenler",
      noAllergens: "Bilinen alerjen içermez.",
      soldOut: "Tükendi",
      instagram: "Instagram", call: "Ara", whatsapp: "WhatsApp", location: "Konum",
      getDirections: "Yol tarifi al",
      credit: "Buse Digital AI Creative Studio tarafından tasarlanmıştır.",
      close: "Kapat", clear: "Temizle", categories: "Kategoriler",
      title: "Menü"
    },
    en: {
      search: "Search the menu… (e.g. latte, dessert)",
      empty: "No items match your search.",
      items: "items", item: "item",
      demo: "Demo menu — items, prices and contact details are sample content.",
      allergensTitle: "Allergen information",
      allergensText: "The abbreviations on each item show the allergens below. If you have an allergy, please ask our staff before ordering.",
      allergens: "Allergens",
      noAllergens: "No known allergens.",
      soldOut: "Sold out",
      instagram: "Instagram", call: "Call", whatsapp: "WhatsApp", location: "Location",
      getDirections: "Get directions",
      credit: "Designed by Buse Digital AI Creative Studio.",
      close: "Close", clear: "Clear", categories: "Categories",
      title: "Menu"
    }
  };

  var ICON = {
    clock: '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    wifi: '<svg viewBox="0 0 24 24"><path d="M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19.5" r="1"/></svg>',
    pin: '<svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    insta: '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8"/></svg>',
    phone: '<svg viewBox="0 0 24 24"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2"/></svg>',
    wa: '<svg viewBox="0 0 24 24"><path d="M3.5 20.5 5 16a8.5 8.5 0 1 1 3 3Z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 .8a4 4 0 0 1-2-2l.8-1-1-2Z"/></svg>'
  };

  /* ---------- 3) YARDIMCILAR ---------- */
  var $ = function (id) { return document.getElementById(id); };
  function esc(v) {
    return String(v == null ? "" : v).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  // Türkçe karakterleri sadeleştir: "Çay" ≈ "cay", "Şeker" ≈ "seker"
  function norm(s) {
    return String(s || "").toLocaleLowerCase("tr")
      .replace(/ı/g, "i").replace(/ğ/g, "g").replace(/ü/g, "u")
      .replace(/ş/g, "s").replace(/ö/g, "o").replace(/ç/g, "c")
      .normalize("NFD").replace(/[̀-ͯ]/g, "");
  }
  function store(key, val) {
    try { if (val === undefined) return localStorage.getItem(key); localStorage.setItem(key, val); } catch (e) { return null; }
  }

  var D, lang, query = "";

  function t(obj) { return obj && typeof obj === "object" ? (obj[lang] || obj[D.defaultLanguage] || "") : (obj || ""); }
  function u(key) { return (UI[lang] || UI.tr)[key]; }
  function price(n) {
    var num = Number(n).toLocaleString(lang === "tr" ? "tr-TR" : "en-GB", { minimumFractionDigits: 0, maximumFractionDigits: 2 });
    var sym = D.currency.symbol;
    return D.currency.position === "before" ? sym + num : num + " " + sym;
  }
  function highlight(text) {
    var safe = esc(text);
    if (!query) return safe;
    // Vurgulama: sadeleştirilmiş metinde eşleşen kısmı bul, orijinal metinde işaretle
    var n = norm(text), q = norm(query), i = n.indexOf(q);
    if (i < 0 || n.length !== String(text).length) return safe;
    return esc(text.slice(0, i)) + "<mark>" + esc(text.slice(i, i + q.length)) + "</mark>" + esc(text.slice(i + q.length));
  }
  function abbr(code) {
    var a = D.allergens[code] || {};
    return a.short ? t(a.short) : t(a).slice(0, 2).toLocaleUpperCase(lang === "tr" ? "tr" : "en");
  }

  /* ---------- 4) TEMA ---------- */
  function applyTheme() {
    var r = document.documentElement.style, th = D.theme || {};
    if (th.cream) r.setProperty("--brand-cream", th.cream);
    if (th.brown) r.setProperty("--brand-brown", th.brown);
    if (th.olive) r.setProperty("--brand-olive", th.olive);
    if (th.accent) r.setProperty("--brand-accent", th.accent);
    if (th.followDarkMode === false) document.documentElement.setAttribute("data-theme", "light");
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta && th.brown) meta.setAttribute("content", th.brown);
  }

  /* ---------- 5) ÇİZİM ---------- */
  function renderStatic() {
    var b = D.business;
    document.documentElement.lang = lang;
    document.title = b.name + " · " + u("title");
    $("logo").src = b.logo; $("logo").alt = b.name;
    $("cover").src = b.cover;
    $("bizName").textContent = b.name;
    $("bizTag").textContent = t(b.tagline);

    var info = '<li>' + ICON.clock + esc(t(b.hours)) + '</li>';
    if (b.wifi) info += '<li>' + ICON.wifi + 'Wi-Fi: ' + esc(b.wifi) + '</li>';
    $("bizInfo").innerHTML = info;

    $("lang").innerHTML = D.languages.map(function (l) {
      return '<button type="button" data-lang="' + esc(l) + '" aria-pressed="' + (l === lang) + '">' + esc(l.toUpperCase()) + '</button>';
    }).join("");

    $("q").placeholder = u("search");
    $("q").setAttribute("aria-label", u("search"));
    $("qClear").setAttribute("aria-label", u("clear"));
    $("cats").setAttribute("aria-label", u("categories"));
    $("emptyText").textContent = u("empty");
    $("demo").hidden = !b.demoNotice;
    $("demo").textContent = u("demo");
    document.querySelectorAll(".sheet__close").forEach(function (el) { el.setAttribute("aria-label", u("close")); });

    // Alerjen açıklaması
    var used = {};
    D.categories.forEach(function (c) { c.items.forEach(function (i) { (i.allergens || []).forEach(function (a) { used[a] = 1; }); }); });
    $("legend").innerHTML = '<h2>' + esc(u("allergensTitle")) + '</h2><p>' + esc(u("allergensText")) + '</p><ul>' +
      Object.keys(D.allergens).filter(function (k) { return used[k]; }).map(function (k) {
        return '<li><span class="allg"><span>' + esc(abbr(k)) + '</span></span>' + esc(t(D.allergens[k])) + '</li>';
      }).join("") + '</ul>';

    renderFooter();
  }

  function renderFooter() {
    var b = D.business, links = "";
    if (b.instagram) links += link("https://instagram.com/" + encodeURIComponent(b.instagram), ICON.insta, u("instagram"), "@" + b.instagram);
    if (b.phoneLink) links += link("tel:" + b.phoneLink, ICON.phone, u("call"), b.phone);
    if (b.whatsapp) links += link("https://wa.me/" + encodeURIComponent(b.whatsapp), ICON.wa, u("whatsapp"), b.phone);
    if (b.mapsUrl) links += link(b.mapsUrl, ICON.pin, u("location"), u("getDirections"));
    $("foot").innerHTML =
      '<div class="foot__inner">' +
        '<div class="foot__brand"><img src="' + esc(b.logo) + '" alt="" width="52" height="52" loading="lazy">' +
          '<div><h2>' + esc(b.name) + '</h2><p>' + esc(t(b.tagline)) + '</p></div></div>' +
        '<nav class="links">' + links + '</nav>' +
        '<div class="foot__meta"><span>' + esc(t(b.address)) + '</span><span>' + esc(t(b.hours)) + '</span></div>' +
        '<p class="credit">' + esc(u("credit")) + '<br><a href="https://busedigitalstudio.com" target="_blank" rel="noopener">busedigitalstudio.com</a></p>' +
      '</div>';
  }
  function link(href, icon, title, sub) {
    var ext = /^https?:/.test(href) ? ' target="_blank" rel="noopener"' : "";
    return '<a href="' + esc(href) + '"' + ext + '>' + icon + '<span><b>' + esc(title) + '</b><small>' + esc(sub) + '</small></span></a>';
  }

  function visibleItems(cat) {
    var q = norm(query);
    return cat.items.filter(function (i) {
      if (i.hidden) return false;
      if (!q) return true;
      var hay = norm([i.name.tr, i.name.en, i.desc.tr, i.desc.en, cat.name.tr, cat.name.en].join(" "));
      return hay.indexOf(q) > -1;
    });
  }

  function renderMenu() {
    var total = 0, html = "", chips = "";
    D.categories.forEach(function (c) {
      var items = visibleItems(c);
      chips += '<a href="#' + esc(c.id) + '" data-cat="' + esc(c.id) + '">' + esc(t(c.name)) + '</a>';
      if (!items.length) return;
      total += items.length;
      html += '<section class="cat" id="' + esc(c.id) + '" aria-labelledby="h-' + esc(c.id) + '">' +
        '<div class="cat__head"><h2 class="cat__title" id="h-' + esc(c.id) + '">' + esc(t(c.name)) + '</h2>' +
        '<span class="cat__rule"></span><span class="cat__count">' + items.length + ' ' + esc(u(items.length === 1 ? "item" : "items")) + '</span></div>' +
        (c.note ? '<p class="cat__note">' + esc(t(c.note)) + '</p>' : "") +
        '<div class="grid">' + items.map(card).join("") + '</div></section>';
    });
    $("sections").innerHTML = html;
    $("empty").hidden = total > 0;
    if (!$("cats").children.length || $("cats").dataset.lang !== lang) {
      $("cats").innerHTML = chips; $("cats").dataset.lang = lang;
    }
    $("cats").classList.toggle("is-dim", !!query);
    spy();
  }

  function card(i) {
    var out = i.available === false;
    var badges = (i.badges || []).map(function (k) {
      return D.badges[k] ? '<span class="tag tag--' + esc(k) + '">' + esc(t(D.badges[k])) + '</span>' : "";
    }).join("");
    if (out) badges = '<span class="tag tag--out">' + esc(u("soldOut")) + '</span>' + badges;
    var al = (i.allergens || []).map(function (a) {
      return '<span title="' + esc(t(D.allergens[a])) + '">' + esc(abbr(a)) + '</span>';
    }).join("");
    return '<button type="button" class="item' + (out ? " is-out" : "") + '" data-id="' + esc(i.id) + '">' +
      '<span class="item__text">' +
        (badges ? '<span class="tags">' + badges + '</span>' : "") +
        '<span class="item__name">' + highlight(t(i.name)) + '</span>' +
        '<span class="item__desc">' + highlight(t(i.desc)) + '</span>' +
        '<span class="item__foot"><span class="price">' + esc(price(i.price)) + '</span>' +
          (al ? '<span class="allg" aria-label="' + esc(u("allergens")) + '">' + al + '</span>' : "") + '</span>' +
      '</span>' +
      '<img class="item__img" src="' + esc(i.image) + '" alt="' + esc(t(i.name)) + '" width="128" height="128" loading="lazy" decoding="async">' +
    '</button>';
  }

  /* ---------- 6) ÜRÜN DETAYI ---------- */
  var lastFocus = null;
  function findItem(id) {
    for (var c = 0; c < D.categories.length; c++)
      for (var i = 0; i < D.categories[c].items.length; i++)
        if (D.categories[c].items[i].id === id) return D.categories[c].items[i];
  }
  function openSheet(id) {
    var i = findItem(id); if (!i) return;
    var badges = (i.badges || []).map(function (k) { return D.badges[k] ? '<span class="tag tag--' + esc(k) + '">' + esc(t(D.badges[k])) + '</span>' : ""; }).join("");
    if (i.available === false) badges = '<span class="tag tag--out">' + esc(u("soldOut")) + '</span>' + badges;
    var al = (i.allergens || []);
    $("sheetBody").innerHTML =
      '<img class="sheet__img" src="' + esc(i.image) + '" alt="' + esc(t(i.name)) + '">' +
      '<div class="sheet__content">' +
        (badges ? '<div class="tags" style="margin-bottom:10px">' + badges + '</div>' : "") +
        '<h2 id="sheetTitle">' + esc(t(i.name)) + '</h2>' +
        '<p>' + esc(t(i.desc)) + '</p>' +
        '<div class="sheet__row"><span class="price">' + esc(price(i.price)) + '</span></div>' +
        '<div class="sheet__allg"><h3>' + esc(u("allergens")) + '</h3>' +
          (al.length ? '<ul>' + al.map(function (a) { return '<li>' + esc(t(D.allergens[a])) + '</li>'; }).join("") + '</ul>'
                     : '<p class="sheet__none">' + esc(u("noAllergens")) + '</p>') +
        '</div>' +
      '</div>';
    lastFocus = document.activeElement;
    $("sheet").hidden = false;
    document.body.classList.add("is-locked");
    $("sheet").querySelector(".sheet__panel").scrollTop = 0;
    $("sheet").querySelector(".sheet__close").focus();
  }
  function closeSheet() {
    if ($("sheet").hidden) return;
    $("sheet").hidden = true;
    document.body.classList.remove("is-locked");
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  /* ---------- 7) AKTİF KATEGORİ TAKİBİ ---------- */
  var ticking = false;
  function spy() {
    var barH = $("bar").offsetHeight + 12, current = null;
    document.querySelectorAll(".cat").forEach(function (s) {
      if (s.getBoundingClientRect().top - barH <= 0) current = s.id;
    });
    if (!current) { var f = document.querySelector(".cat"); current = f && f.id; }
    if (window.innerHeight + window.scrollY >= document.body.scrollHeight - 4) {
      var all = document.querySelectorAll(".cat"); if (all.length) current = all[all.length - 1].id;
    }
    document.querySelectorAll("#cats a").forEach(function (a) {
      var on = a.dataset.cat === current;
      if (on && a.getAttribute("aria-current") !== "true") {
        var nav = $("cats");
        nav.scrollTo({ left: a.offsetLeft - nav.clientWidth / 2 + a.offsetWidth / 2, behavior: "smooth" });
      }
      a.setAttribute("aria-current", on ? "true" : "false");
    });
    ticking = false;
  }

  /* ---------- 8) DİL ---------- */
  function pickLang() {
    var p = null;
    try { p = new URLSearchParams(location.search).get("lang"); } catch (e) {}
    var saved = store("qrmenu-lang");
    var nav = (navigator.language || "").slice(0, 2);
    var opts = [p, saved, D.defaultLanguage === "tr" && nav !== "tr" && D.languages.indexOf(nav) > -1 ? nav : null, D.defaultLanguage];
    for (var i = 0; i < opts.length; i++) if (opts[i] && D.languages.indexOf(opts[i]) > -1) return opts[i];
    return D.languages[0];
  }
  function setLang(l) {
    lang = l; store("qrmenu-lang", l);
    renderStatic(); renderMenu();
  }

  /* ---------- 9) OLAYLAR ---------- */
  function bind() {
    $("lang").addEventListener("click", function (e) {
      var b = e.target.closest("button[data-lang]"); if (b) setLang(b.dataset.lang);
    });
    var timer;
    $("q").addEventListener("input", function (e) {
      clearTimeout(timer);
      var v = e.target.value;
      $("qClear").hidden = !v;
      timer = setTimeout(function () {
        query = v.trim(); renderMenu();
        var start = document.querySelector(".hero").offsetHeight;
        if (query && window.scrollY > start) window.scrollTo({ top: start, behavior: "smooth" });
      }, 120);
    });
    $("qClear").addEventListener("click", function () {
      $("q").value = ""; query = ""; $("qClear").hidden = true; renderMenu(); $("q").focus();
    });
    $("cats").addEventListener("click", function (e) {
      var a = e.target.closest("a[data-cat]"); if (!a) return;
      e.preventDefault();
      if (query) { $("q").value = ""; query = ""; $("qClear").hidden = true; renderMenu(); }
      var sec = $(a.dataset.cat);
      if (sec) {
        var y = sec.getBoundingClientRect().top + window.scrollY - $("bar").offsetHeight + 1;
        var smooth = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        window.scrollTo({ top: y, behavior: smooth ? "smooth" : "auto" });
      }
    });
    $("sections").addEventListener("click", function (e) {
      var c = e.target.closest(".item"); if (c) openSheet(c.dataset.id);
    });
    $("sheet").addEventListener("click", function (e) { if (e.target.closest("[data-close]")) closeSheet(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeSheet(); });
    window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(spy); } }, { passive: true });
    window.addEventListener("resize", spy);
  }

  /* ---------- 10) BAŞLAT ---------- */
  loadMenuData().then(function (data) {
    if (!data) { document.body.insertAdjacentHTML("afterbegin", '<p style="padding:24px">Menü verisi bulunamadı (data/menu-data.js).</p>'); return; }
    D = data;
    applyTheme();
    lang = pickLang();
    bind();
    renderStatic();
    renderMenu();
  });
})();
