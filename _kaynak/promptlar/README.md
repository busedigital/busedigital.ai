# Prompt Kütüphanesi — içerik ekleme

1. `_kaynak/promptlar.json` → `promptlar` listesine yeni bir kayıt ekleyin (mevcut kaydı örnek alın).
   - `slug`: sayfa adresi (`/slug.html`), `kategori`: `kategoriler` listesindeki `id`.
   - `erisim`: `ucretsiz` ya da `premium`.
2. Prompt metnini bu klasöre `<slug>.txt` olarak aynen yapıştırın. Metin değiştirilmeden yayınlanır;
   köşeli parantez içindeki alanlar (`[Bebeğin yaşı]` gibi) sayfada vurgulanır.
3. Depo kökünde `python3 _kaynak/build_projeler.py` çalıştırın. Kütüphane, prompt sayfası,
   paylaşım görseli ve site haritası birlikte güncellenir.

Metin dosyası yoksa ya da boşsa sayfa “metin yakında” olarak, arama motorlarına kapalı üretilir.
Premium koleksiyonlar `paketler` listesinde durur; `durum: "satista"` ve `satin_al_url` dolduğunda satın alma butonu çıkar.
