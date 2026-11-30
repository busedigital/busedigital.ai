# Video proje sayfaları

- Veri: `_kaynak/projeler.json` — her kayıt bir video projesi (başlık, SEO başlığı/açıklaması, video, kapak, sektör, hizmet, konsept).
- Üretim: depo kök dizininde `python3 _kaynak/build_projeler.py`
- Çıktılar: `projeler/*.html`, `projeler/index.html`, `assets/projeler-map.js`, `video-sitemap.xml`, `sitemap.xml`
- Portföydeki "Detay" düğmesi, `work_id` eşleşen çalışmalarda otomatik olarak proje sayfasına bağlanır.
- Kural: Marka içeren konsept çalışmalarda `"marka_notu": true` olmalı. Gerçek olmayan müşteri, sonuç veya performans verisi yazılmaz.
