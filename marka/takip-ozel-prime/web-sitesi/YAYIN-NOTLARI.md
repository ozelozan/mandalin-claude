# Takip Prime: yayına kadar yapılacaklar

24 Aralık 2026 itibarıyla. Kurumdan istenecekler ayrı dosyada: `kurum-bilgi-dosyasi/`.

## Kararlar (Ozan)
- Kurum adı şimdilik her yerde "Takip Prime"; resmî unvan en son kurum sahibinden alınacak.
- E-posta: info@takipprime.com. WhatsApp şimdilik 0543 608 57 37.
- Bursluluk formu kendi sitemizde; her yıl `ana-sayfa-tasarimi/kaynak/sinav.json` değişir.
- Formlar en son yönetim paneline bağlanacak.
- Harita Google Haritalar'dan.

## En son yapılacaklar
- [ ] Kurum bilgi dosyasını kurum sahibine doldurt, siteye işle
- [ ] Yasal metinleri hukukçuya kontrol ettir. Saklama süresi (1 yıl / 10 yıl) bizim önerimiz
- [ ] info@takipprime.com posta kutusunu aç ve dene
- [ ] Formları panele bağla, yeni başvuru bildirimi kur, deneme başvurusu gönder
- [ ] Meta Pikseli ve dönüşüm olayları (ön kayıt, bursluluk, telefon, WhatsApp)
- [ ] Google Analytics 4, Google etiketi, Search Console
- [ ] Çerez izin penceresi; ölçüm ve harita çerezleri izne bağlanacak
- [ ] Google İşletme profili ("Takip Özel Öğretim Kursu", Ozan yönetici):
  - [x] 24 Aralık: adres ve birincil telefon (0543 608 57 37) yenilendi, Google incelemesine girdi; yayına yansıdı mı bak
  - [ ] Ad: Takip Prime (yeni tabela asılınca, tabelayla aynı olmalı)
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
