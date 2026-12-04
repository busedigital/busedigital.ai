/* =====================================================================
   MENÜ VERİ DOSYASI  —  Bir işletmenin TÜM bilgileri yalnızca burada.
   ---------------------------------------------------------------------
   Yeni müşteri için: bu dosyayı kopyala, değerleri değiştir,
   img/ klasörüne müşterinin logo / kapak / ürün fotoğraflarını koy.
   Diğer dosyalara (index.html, css, js) dokunmana gerek yok.

   FİYAT GÜNCELLEMEK: ilgili ürünün "price" değerini değiştir, kaydet,
   dosyayı sunucuya tekrar yükle. QR kod aynı kalır.

   ÜRÜNÜ GEÇİCİ KAPATMAK: "available: false" yap (menüde "Tükendi" yazar).
   ÜRÜNÜ GİZLEMEK: "hidden: true" yap.

   NOT: Bu dosyadaki işletme, ürünler ve fiyatlar DEMO içeriktir.
   ===================================================================== */

window.MENU_DATA = {
  /* --- İŞLETME BİLGİLERİ --------------------------------------------- */
  business: {
    name: "Luna Coffee & Bistro",
    tagline: {
      tr: "Ay ışığında kahve, gün boyu lezzet.",
      en: "Moonlit coffee, all-day flavour."
    },
    logo: "img/logo.svg",
    cover: "img/cover.svg",
    address: { tr: "Moda Cad. No: 12, Kadıköy / İstanbul", en: "Moda St. No: 12, Kadıköy / Istanbul" },
    hours: { tr: "Her gün 08:00 – 23:00", en: "Every day 08:00 – 23:00" },
    wifi: "Luna-Guest",               // istemiyorsan "" bırak
    phone: "+90 555 000 00 00",       // ekranda görünen
    phoneLink: "+905550000000",       // arama linki (boşluksuz)
    whatsapp: "905550000000",         // istemiyorsan "" bırak
    instagram: "lunacoffeebistro",    // @ olmadan kullanıcı adı
    mapsUrl: "https://maps.google.com/?q=Moda+Kadikoy+Istanbul",
    demoNotice: true                  // gerçek müşteride false yap
  },

  /* --- MARKA RENKLERİ (her müşteri için değiştir) -------------------- */
  theme: {
    cream: "#f6efe3",   // arka plan
    brown: "#5b3a24",   // ana yazı / başlıklar
    olive: "#6b7046",   // vurgu rengi (butonlar, aktif kategori)
    accent: "#b8864f",  // fiyat ve küçük detaylar
    followDarkMode: true // telefon koyu moddaysa menü de koyu görünsün mü?
  },

  /* --- PARA BİRİMİ ve DİLLER ----------------------------------------- */
  currency: { symbol: "₺", position: "after" },  // "before" → ₺120 , "after" → 120 ₺
  languages: ["tr", "en"],
  defaultLanguage: "tr",

  /* --- ALERJENLER (kod → isim ve ürün kartında görünen kısaltma) ------ */
  allergens: {
    gluten:  { tr: "Gluten",        en: "Gluten", short: { tr: "GL", en: "GL" } },
    milk:    { tr: "Süt",           en: "Milk", short: { tr: "SÜ", en: "MK" } },
    egg:     { tr: "Yumurta",       en: "Egg", short: { tr: "YM", en: "EG" } },
    nuts:    { tr: "Kuruyemiş",     en: "Tree nuts", short: { tr: "KY", en: "NT" } },
    soy:     { tr: "Soya",          en: "Soy", short: { tr: "SY", en: "SY" } },
    sesame:  { tr: "Susam",         en: "Sesame", short: { tr: "SS", en: "SE" } },
    fish:    { tr: "Balık",         en: "Fish", short: { tr: "BL", en: "FI" } },
    mustard: { tr: "Hardal",        en: "Mustard", short: { tr: "HR", en: "MU" } }
  },

  /* --- ROZETLER ------------------------------------------------------ */
  badges: {
    signature: { tr: "İmza lezzet", en: "Signature" },
    new:       { tr: "Yeni",        en: "New" },
    vegan:     { tr: "Vegan",       en: "Vegan" },
    veg:       { tr: "Vejetaryen",  en: "Vegetarian" }
  },

  /* --- KATEGORİLER ve ÜRÜNLER ---------------------------------------- */
  categories: [
    {
      id: "kahveler",
      name: { tr: "Kahveler", en: "Coffees" },
      items: [
        { id: "espresso", price: 120, image: "img/products/espresso.svg", allergens: [], badges: ["vegan"],
          name: { tr: "Espresso", en: "Espresso" },
          desc: { tr: "Orta kavrum, çikolata ve fındık notalı tek shot.", en: "Medium roast single shot with notes of chocolate and hazelnut." } },
        { id: "cappuccino", price: 155, image: "img/products/cappuccino.svg", allergens: ["milk"], badges: [],
          name: { tr: "Cappuccino", en: "Cappuccino" },
          desc: { tr: "Çift shot espresso, kadifemsi süt köpüğü, kakao serpme.", en: "Double espresso, velvety milk foam and a dusting of cocoa." } },
        { id: "luna-latte", price: 175, image: "img/products/luna-latte.svg", allergens: ["milk"], badges: ["signature"],
          name: { tr: "Luna Latte", en: "Luna Latte" },
          desc: { tr: "Ev yapımı vanilya ve bal şurubu ile yumuşak içimli latte.", en: "Smooth latte with house-made vanilla and honey syrup." } },
        { id: "turk-kahvesi", price: 110, image: "img/products/turk-kahvesi.svg", allergens: [], badges: [],
          name: { tr: "Türk Kahvesi", en: "Turkish Coffee" },
          desc: { tr: "Bakır cezvede pişer; yanında lokum ve su ile.", en: "Brewed in a copper pot, served with Turkish delight and water." } }
      ]
    },
    {
      id: "soguk-icecekler",
      name: { tr: "Soğuk İçecekler", en: "Cold Drinks" },
      items: [
        { id: "iced-latte", price: 170, image: "img/products/iced-latte.svg", allergens: ["milk"], badges: [],
          name: { tr: "Iced Latte", en: "Iced Latte" },
          desc: { tr: "Buz üzerine soğuk süt ve çift shot espresso.", en: "Cold milk and a double shot of espresso over ice." } },
        { id: "cold-brew", price: 180, image: "img/products/cold-brew.svg", allergens: [], badges: ["vegan"],
          name: { tr: "Cold Brew", en: "Cold Brew" },
          desc: { tr: "18 saat soğuk demleme, portakal kabuğu ile.", en: "Steeped cold for 18 hours, finished with orange peel." } },
        { id: "iced-matcha", price: 190, image: "img/products/iced-matcha.svg", allergens: ["milk"], badges: ["new"],
          name: { tr: "Iced Matcha Latte", en: "Iced Matcha Latte" },
          desc: { tr: "Seremoni sınıfı matcha, soğuk süt ve buz.", en: "Ceremonial-grade matcha with cold milk and ice." } },
        { id: "cool-lime", price: 150, image: "img/products/cool-lime.svg", allergens: [], badges: ["vegan"],
          name: { tr: "Naneli Limonata", en: "Mint Lemonade" },
          desc: { tr: "Taze sıkım limon, nane ve az şeker.", en: "Freshly squeezed lemon, mint and a touch of sugar." } }
      ]
    },
    {
      id: "kahvaltilar",
      name: { tr: "Kahvaltılar", en: "Breakfast" },
      note: { tr: "Kahvaltılar 08:00 – 14:00 arası servis edilir.", en: "Breakfast is served 08:00 – 14:00." },
      items: [
        { id: "luna-kahvalti", price: 450, image: "img/products/luna-kahvalti.svg", allergens: ["milk", "egg", "gluten"], badges: ["signature", "veg"],
          name: { tr: "Luna Kahvaltı Tabağı", en: "Luna Breakfast Plate" },
          desc: { tr: "Ezine peyniri, zeytin, bal-kaymak, haşlanmış yumurta, domates, salatalık ve sıcak ekşi maya ekmek.", en: "White cheese, olives, honey & clotted cream, boiled egg, tomato, cucumber and warm sourdough." } },
        { id: "menemen", price: 260, image: "img/products/menemen.svg", allergens: ["egg"], badges: ["veg"],
          name: { tr: "Sahanda Menemen", en: "Menemen" },
          desc: { tr: "Közlenmiş biber, domates ve köy yumurtası; bakır sahanda.", en: "Roasted peppers, tomato and free-range eggs in a copper pan." } },
        { id: "avokado-tost", price: 320, image: "img/products/avokado-tost.svg", allergens: ["gluten", "egg"], badges: ["new"],
          name: { tr: "Avokadolu Ekşi Maya Tost", en: "Avocado Sourdough Toast" },
          desc: { tr: "Ekşi maya ekmek, avokado, poşe yumurta ve pul biber.", en: "Sourdough, avocado, poached egg and chilli flakes." } },
        { id: "pankek", price: 290, image: "img/products/pankek.svg", allergens: ["gluten", "milk", "egg"], badges: [],
          name: { tr: "Orman Meyveli Pankek", en: "Berry Pancakes" },
          desc: { tr: "Üç kat pankek, yaban mersini, çilek, tereyağı ve akçaağaç şurubu.", en: "Three fluffy pancakes, blueberries, strawberries, butter and maple syrup." } }
      ]
    },
    {
      id: "ana-yemekler",
      name: { tr: "Ana Yemekler", en: "Mains" },
      items: [
        { id: "mantarli-pasta", price: 420, image: "img/products/mantarli-pasta.svg", allergens: ["gluten", "milk"], badges: ["veg"],
          name: { tr: "Trüflü Mantarlı Fettuccine", en: "Truffle Mushroom Fettuccine" },
          desc: { tr: "Kremalı mantar sos, trüf yağı, parmesan ve maydanoz.", en: "Creamy mushroom sauce, truffle oil, parmesan and parsley." } },
        { id: "tavuk-bowl", price: 380, image: "img/products/tavuk-bowl.svg", allergens: ["mustard", "sesame"], badges: [],
          name: { tr: "Izgara Tavuklu Bowl", en: "Grilled Chicken Bowl" },
          desc: { tr: "Izgara tavuk, mevsim yeşillikleri, kinoa, cherry domates, hardallı sos.", en: "Grilled chicken, seasonal greens, quinoa, cherry tomatoes, mustard dressing." } },
        { id: "luna-burger", price: 480, image: "img/products/luna-burger.svg", allergens: ["gluten", "milk", "sesame", "mustard"], badges: ["signature"],
          name: { tr: "Luna Burger", en: "Luna Burger" },
          desc: { tr: "180 g dana köfte, cheddar, karamelize soğan, ev yapımı sos ve patates.", en: "180 g beef patty, cheddar, caramelised onion, house sauce and fries." } },
        { id: "firin-somon", price: 560, image: "img/products/firin-somon.svg", allergens: ["fish"], badges: [],
          name: { tr: "Fırın Somon", en: "Oven-Baked Salmon" },
          desc: { tr: "Limonlu tereyağı, ızgara kuşkonmaz ve taze otlar.", en: "Lemon butter, grilled asparagus and fresh herbs." } }
      ]
    },
    {
      id: "tatlilar",
      name: { tr: "Tatlılar", en: "Desserts" },
      items: [
        { id: "san-sebastian", price: 260, image: "img/products/san-sebastian.svg", allergens: ["milk", "egg", "gluten"], badges: ["signature"],
          name: { tr: "San Sebastian Cheesecake", en: "San Sebastian Cheesecake" },
          desc: { tr: "Yanık üst, akışkan iç; yanında frambuaz sos.", en: "Burnt top, creamy centre, served with raspberry sauce." } },
        { id: "tiramisu", price: 240, image: "img/products/tiramisu.svg", allergens: ["milk", "egg", "gluten"], badges: [],
          name: { tr: "Tiramisu", en: "Tiramisu" },
          desc: { tr: "Espressoya batırılmış kedidili, mascarpone ve kakao.", en: "Espresso-soaked ladyfingers, mascarpone and cocoa." } },
        { id: "brownie", price: 230, image: "img/products/brownie.svg", allergens: ["milk", "egg", "gluten", "nuts"], badges: [],
          name: { tr: "Sıcak Brownie & Dondurma", en: "Warm Brownie & Ice Cream" },
          desc: { tr: "Bitter çikolatalı sıcak brownie, vanilyalı dondurma.", en: "Warm dark-chocolate brownie with vanilla ice cream." } },
        { id: "fistikli-baklava", price: 280, image: "img/products/fistikli-baklava.svg", allergens: ["gluten", "milk", "nuts"], badges: [],
          name: { tr: "Fıstıklı Baklava", en: "Pistachio Baklava" },
          desc: { tr: "Antep fıstıklı, ince yufkalı 4 dilim.", en: "Four pieces of thin-layered baklava with Antep pistachio." } }
      ]
    }
  ]
};
