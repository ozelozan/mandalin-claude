# Mandalin yönetim paneli (ortak çekirdek)

`cekirdek/` her sitede aynıdır, müşteriye özel hiçbir şey içermez. Sitenin `/yonetim/` klasörüne kopyalanır; yanına o siteye ait `ayar.php` konur (ad, renk, veri klasörü, formlar). İlk kullanım: Takip Prime, `marka/takip-ozel-prime/web-sitesi/ana-sayfa-tasarimi/kaynak/panel-kur.py`.

- `basvuru.php`: sitedeki formların gönderildiği adres. `index.php`: panel ekranı. `cekirdek.php`: ortak işlevler.
- Veri klasörü web dışında, her site için ayrıdır (ör. `/home/ajansman/takip-veri`): `basvurular.json`, `giris.json`, `yedek/` (30 gün). Kişisel veri içerir, git'e konmaz.
- İlk açılış: panel açılınca veri klasöründe `kurulum-kodu.txt` oluşur. Kodu cPanel dosya yöneticisinden okuyan kişi yönetici hesabını kurar, kod silinir. Şifre unutulursa `giris.json` silinir.
- `icerik.php`: site bilgileri modülü. `ayar.php` içindeki `icerik` grupları panelde form olur; kaydedince `yonetim/sablon/s--*.html` (yol ayracı `--`) yer tutucuları doldurulup site sayfalarına yazılır. Yer tutucular dosyanın başında. Değerler `site.json`da, her değişiklikte yedeği alınır.
- `sinav.php`: bursluluk sınavı modülü. `sinav_*` alanlarından tarih yazısı, seans seçimi ve form seçeneklerini üretir; formda `'sinav' => true` olması yeterli. Alan türleri: metin, uzun, telefon, eposta, baglanti, acik, tarih, saatler, sayi, secim, coklu. Gruplar `sekme` adına göre ayrı sayfada görünür.
- Gerekli: PHP 8.1 veya üstü.
- Sıradaki modüller: manşet, bildirim. Plan: `marka/takip-ozel-prime/web-sitesi/PANEL-PLANI.md`.
