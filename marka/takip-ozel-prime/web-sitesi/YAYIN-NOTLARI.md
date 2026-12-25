# Takip Prime: yayına kadar yapılacaklar

24 Aralık 2026 itibarıyla. Kurumdan istenecekler ayrı dosyada: `kurum-bilgi-dosyasi/`.

## Kararlar (Ozan)
- Kurum adı şimdilik her yerde "Takip Prime"; resmî unvan en son kurum sahibinden alınacak.
- E-posta: info@takipprime.com. WhatsApp şimdilik 0543 608 57 37.
- Bursluluk formu kendi sitemizde; her yıl `ana-sayfa-tasarimi/kaynak/sinav.json` değişir.
- Formlar en son yönetim paneline bağlanacak.
- Bursluluk duyurusu sınav bitince manşetten kendiliğinden kalkar (2027 için 11 Ocak 00.00), menü bağlantısı ve başvuru formu da kapanır. Yeni sınav zamanı **yönetim panelinden** güncellenip yeniden açılacak (Ozan, 24 Aralık).
- Harita Google Haritalar'dan.

## En son yapılacaklar
- [ ] Kurum bilgi dosyasını kurum sahibine doldurt, siteye işle
- [ ] Yasal metinleri hukukçuya kontrol ettir. Saklama süresi (1 yıl / 10 yıl) bizim önerimiz
- [x] info@takipprime.com posta kutusunu aç ve dene (25 Aralık: kutu açıldı)
- [ ] Formları panele bağla, yeni başvuru bildirimi kur, deneme başvurusu gönder
- [ ] Meta Pikseli ve dönüşüm olayları (ön kayıt, bursluluk, telefon, WhatsApp)
- [ ] Google Analytics 4, Google etiketi, Search Console
- [ ] Çerez izin penceresi; ölçüm ve harita çerezleri izne bağlanacak
- [ ] Google İşletme profili ("Takip Özel Öğretim Kursu", Ozan yönetici):
  - [x] 24 Aralık: adres ve birincil telefon (0543 608 57 37) yenilendi, Google incelemesine girdi; yayına yansıdı mı bak
  - [ ] **Ad değişecek (Ozan kararı, 24 Aralık):** "Takip Özel Öğretim Kursu" → "Takip Prime". Yeni tabela asılınca yapılır, ad tabelayla aynı olmalı; Google yeniden doğrulama isteyebilir, 26 Aralık'ta tabela varsa fotoğrafı çekilsin. Kaydetmeden önce Ozan'a sor
  - [ ] Site: takipprime.com (site yayına alınınca)
  - [ ] Ek numaralar 0532 657 49 96 ve (0212) 570 48 68 kalsın mı, kurumdan sor. Google'ın eklediği sohbet bağlantısı eski numaraya (0532 367 39 93) gidiyor
  - [ ] Saatler, fotoğraflar, açıklamadaki "11 yıl" ifadesi (site 12 yıl diyor), ilgisiz görünen LinkedIn bağlantısı
- [ ] Instagram ve Facebook: şu an eski sitedeki `takipozelogretim` hesapları bağlı, ad değişirse güncelle
- [ ] 26 Aralık çekiminin fotoğraflarını yerleştir
- [ ] Eski site takipozelogretim.com'dan yönlendirme

## Google altyapısı (SEO)
Yayına gidecek sürüm `web-sitesi/site/` klasörüdür; elle değiştirilmez, `ana-sayfa-tasarimi/kaynak/site-kur.py` üretir. Sayfa başlıkları, açıklamaları ve adresleri `kaynak/seo.json` içindedir.
- Şu an bütün sayfalar Google'a kapalı (bilinçli). Yayın günü `seo.json` içinde `yayinda: true` yapılır; betik form adresi, taslak yasal metin ve boş kadro gibi eksikleri bulursa durup listeler.
- [ ] `google_dogrulama` (Search Console kodu) ve `blog_yayin_tarihi` doldurulacak
- [ ] Yayından sonra Search Console'a `sitemap.xml` gönder, zengin sonuç testini yap
- [ ] Yeni site açıldıktan SONRA `kaynak/eski-site-yonlendirme.htaccess` eski siteye konacak
- [ ] Kadro ve galeri gerçek içerikle dolunca `index:false` satırları silinecek
- Mandalin imzası standardı: `marka/mandalin-ajans/site-imzasi/`

## Sıradaki adımlar (24 Aralık akşamı, Ozan)
- Önce her şey tamamlanacak, 25 Aralık'ta birlikte incelenecek; kuruma sunum için test yayını **mandalinajans.com/takipprime** adresinde açılacak (yüklemeden önce Ozan'ın onayı).
- Test yayını için site alt klasörde çalışacak biçimde üretilmeli (şu an bağlantılar `/assets/` gibi kökten başlıyor) ve Google'a kapalı kalmalı.
- [ ] Form bildirimi: başvuru panele kaydolur, kuruma anında haber gider. Öneri Telegram + e-posta (kanal kararı bekliyor). Turhost'ta PHP mail() iletileri sessizce düşürüyor, e-posta SMTP ile gönderilmeli. Bildirime öğrencinin kişisel bilgisi yazılmasın, panel bağlantısı yeterli.
- [ ] Alan adı bağlanırken PHP 8.3 veya üstü seçilecek.
- [ ] Panelde "Bursluluk sınavı" bölümü: `sinav.json` alanları (tarih, gün, seans, sınıf, kontenjan, burs oranı, bitiş) ve "Manşette göster" aç/kapat anahtarı. Bitiş tarihi geçince kapanma otomatik kalsın. Kayıt; manşeti, menüyü, bursluluk sayfasını, sayfa başlığını/açıklamasını ve Google sınav etiketini birlikte güncellemeli. Eski yılın başvuruları silinmeden yıl olarak ayrılsın.

## 25 Aralık kararları (Ozan)
- Ana hatlar beğenildi. Koçluk bölümünün düz mavisi yakın tonlu gradyana çevrildi, altındaki lacivert bölüm kalıyor.
- Başarılarımız: 11 öğrencinin adı ve fotoğrafı yayımlanıyor; Ozan izin konusunda sorun olmadığını söyledi. Portreler eski sitedeki görsellerden (110 px) `kaynak/dereceler.py` ile ayrıldı.
- [ ] Mümkünse öğrencilerin büyük boy fotoğraflarını, yerleştikleri bölümü ve 2023 sonrası dereceleri iste
- Site denetimi: `kaynak/denetim.js` (kırık bağlantı, taşma, kod hatası; ekran görüntüsü de alır)
- Çağdaş konusu bu işte takip edilmiyor.

## Geçici "yapım aşamasında" sayfası (25 Aralık 2026)
Sayfa `web-sitesi/yapim-asamasinda/site/`, üretimi `kaynak/kur.py`. Sıra: eski siteyi yedekle → takipprime.com'u hostinge ekle → sayfayı yükle, SSL'i doğrula → takipozelogretim.com'u yönlendir.
- takipozelogretim.com zaten bizim sunucuya bağlı (cpns1/cpns2.turhost.com); karşı taraf ad sunucusu değiştirmeyecek, alan adını yenilemeye devam edecek (bitiş 11 Aralık 2027).
- Yönlendirme şimdilik geçici (302), asıl site yayına girince kalıcı (301) yapılır.
- [x] Eski WordPress yedeği alındı: `/Volumes/Mini_MAN/Yedekler/takipozelogretim.com-2026-12-25/` (şifre ve form kaydı içerebilir, git'e konmaz)
- [x] takipprime.com hostinge eklendi, SSL çalışıyor (25 Aralık)
- [x] takipozelogretim.com yönlendirildi (25 Aralık, geçici 302)
- [x] info@takipprime.com kutusu açıldı (250 MB), tarayıcıdan giriş: https://webmail.takipprime.com. Şifre Ozan'da.
- [ ] Kutuya deneme e-postası; kurum isterse gelenleri Gmail adresine yönlendir
- [ ] Eski WordPress dosyaları ve veritabanı sunucuda duruyor, ziyarete kapalı; silmek için Ozan'a sorulacak
- [ ] Asıl site yüklenirken bu geçici sayfanın dosyaları değiştirilir

## Onay sunumu (25 Aralık 2026)
- [x] Site https://www.mandalinajans.com/takipprime/ adresinde, Google'a kapalı. Üretim: `site-kur.py` → `onizleme-kur.py` → `onizleme/` (git dışı); denetim `onizleme-denetim.js [adres]`.
- [x] Bursluluk ve ön kayıt sitedeki kendi formumuzla alınıyor, panel: /takipprime/yonetim/ (deneme verisi).
- [ ] Kurum Google formunda beş yerde "TAKİP PREMIUM" yazısını "Takip Prime" yapacak
- [ ] Onay gelince ön izleme klasörü sunucudan kaldırılır (Ozan'a sorularak)
- Panel planı: `PANEL-PLANI.md`
