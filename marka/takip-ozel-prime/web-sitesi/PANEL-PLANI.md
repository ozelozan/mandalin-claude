# Mandalin yönetim paneli planı (v2, 25 Aralık 2026) — ilk kullanım: Takip Prime

Adres: takipprime.com/yonetim (Google'a kapalı). Kurum telefondan da rahat kullanabilmeli.

## Temel ilkeler (Ozan, 25 Aralık)
- **Kolay kullanım:** Teknik terim yok, her ekranda tek ana iş. Aç/kapat düğmeleri büyük, kaydetmeden önce sitede nasıl görüneceği gösterilir, yanlış kayıt geri alınır.
- **Telefon ve bilgisayar:** Telefonda alt menü ve başvuru kartları (tek dokunuşla ara / WhatsApp / durum değiştir), bilgisayarda yan menü ve tablo. Telefonun ana ekranına eklenebilir. Her ekran iki boyutta denenir.
- **Ortak çekirdek:** Kod `marka/mandalin-ajans/yonetim-paneli/` altında durur, müşteriye özel hiçbir şey içermez. Her sitenin tek ayar dosyası olur: ad, logo, renkler, açık bölümler, form alanları. Her site kendi klasöründe, kendi verisi ve kullanıcılarıyla ayrı çalışır; müşteriler birbirinin verisini göremez.
- **Gelişime açık:** Her bölüm ayrı bir modüldür (başvuru, manşet, duyuru, sınav, iletişim, sosyal medya). Yeni bölüm çekirdeğe dokunmadan eklenir. Sürüm numarası tutulur, güncelleme verileri silmeden yüklenir.

## 1. sürüm

| Bölüm | Alanlar ve işlevler |
|---|---|
| Özet | Bugünkü ve bekleyen başvuru sayısı, yayındaki manşetler, sınava kalan gün |
| Başvurular | Ön kayıt ve bursluluk ayrı listeler; arama, filtre; durum: yeni / arandı / görüşme / kayıt oldu / vazgeçti; not; Excel'e aktarma; silme |
| Manşet | En çok 5 slayt: başlık, yazı, görsel, düğme yazısı ve bağlantısı, sıra, aktif/pasif, başlangıç-bitiş tarihi |
| Duyuru şeridi | Tek satır yazı, bağlantı, aktif/pasif, başlangıç-bitiş tarihi |
| Bursluluk | Aktif/pasif, "Manşette göster", yıl, gün, seans, sınıf, kontenjan, burs oranı; başvuru yolu: Google formu ya da sitedeki form; dolan seans kendiliğinden kapanır; başvurular yıl yıl ayrı |
| İletişim | Telefon, WhatsApp, e-posta, adres, harita bağlantısı, çalışma saatleri |
| Sosyal medya | Instagram, Facebook, YouTube, TikTok, LinkedIn; boş olan sitede görünmez |
| Kullanıcılar | Yönetici (her şey) ve kurum (başvurular, manşet, duyuru, bursluluk); şifre değiştirme; kim neyi değiştirdi kaydı |

## Sonraki sürüm
Kadro, başarılar, galeri, blog, sık sorulan sorular; bursluluk sonuç sorgulama.

## Teknik kararlar
- PHP + kilitli JSON dosyaları (Mandalin panelinde denenmiş yöntem; bu kayıt sayısı için yeterli). Veriler web klasörünün dışında (`/home/ajansman/takip-veri/`), tarayıcıdan açılamaz. Mandalin panelinin denenmiş giriş düzeni kullanılır: ilk kurulum kodu, şifrelenmiş parola, hatalı deneme sınırı, süreli oturum.
- Sayfalar hazır HTML kalır. Panelde kaydedince değişen yerler HTML'e işlenir; Google yeni metni doğrudan görür, site hızını korur. Son 10 sürüm saklanır, geri alınabilir.
- PHP 8.3 veya üstü (Turhost 1 Ocak 2027 kuralı). Hesapta sürüm değiştirme API'si kapalı, panelden seçilecek.
- Bildirimde öğrenci bilgisi yazılmaz, yalnız "Yeni başvuru var" ve panel bağlantısı.
- E-posta bildirimi info@takipprime.com hesabıyla SMTP üzerinden gönderilir. Bu sunucuda PHP'nin düz `mail()` işlevi Mandalin sitesinde postaları ulaştırmadı. SMTP şifresini Ozan girer.
- Sahte başvuru koruması: gizli alan, süre kontrolü, adres başına gönderim sınırı. Yetmezse Google reCAPTCHA.
- KVKK: onay zamanı ve metin sürümü saklanır; kayda dönüşmeyen başvuru 1 yıl sonunda silinmek üzere uyarılır.
- Reklam kaynağı (utm) başvuruyla kaydedilir. Günlük yedek, 30 gün saklanır.

## Yapım sırası
1. Ortak çekirdek: giriş, veri yapısı, modül ve ayar düzeni, telefon/bilgisayar arayüzü
2. Formlar ve başvuru listesi + bildirim
3. İletişim, sosyal medya, duyuru
4. Bursluluk, manşet
5. Deneme başvuruları, telefon kontrolü, güvenlik kontrolü
Bursluluk başvurusu sitedeki kendi formumuzdan alınır (Ozan, 25 Aralık). Eski Google formu: https://docs.google.com/forms/d/e/1FAIpQLScn9GxUEOwIDrfWFi1xVoH4AIMmE36IhFSzLp3sruyQbXM2xQ/viewform

## Durum (25 Aralık 2026)
- [x] Giriş, kullanıcılar, başvuru listesi, durum, not, arama, Excel, silme, seans doluluğu, günlük yedek yazıldı (`marka/mandalin-ajans/yonetim-paneli/`)
- [x] Bursluluk ve iki ön kayıt formu bağlı; ön izleme adresinde deneme başvurularıyla sınandı (veri: `/home/ajansman/takip-veri-onizleme`)
- [x] Yönetici hesabı kuruldu; liste, durum, not, arama, Excel, silme ve dolan seans canlı ön izlemede denendi (telefon düzeni 375 px genişlikte ölçüldü)
- [ ] Gerçek telefonda deneme; kurum kullanıcısı ve şifre değiştirme denemesi
- [x] İletişim, adres ve sosyal medya ("Site bilgileri"): kaydedince sayfalar `yonetim/sablon/` içindeki şablonlardan yeniden yazılır; ilk değerler ve alanlar `kaynak/panel-alanlari.json`, yer tutucular `yertutucu.py` = `icerik.php`. İlçe (Bakırköy) SEO metinlerinde sabit
- [ ] Bursluluk (gün, seans, sınıf, kontenjan, burs, aç/kapat) ve duyuru şeridi yazıldı, sayfalar Mac'te üç ayrı durumla denendi. **PHP tarafı henüz çalıştırılmadı**, onay adresine yüklenmedi: Turhost ofis IP'sini engelledi (25 Aralık). Engel kalkınca yükle, panelde kaydetmeyi ve formu dene
- [ ] Sıradaki modül: manşet
- [ ] Not: yeni sürüm yüklenince panel bilgileri ilk form isteğinde ya da panel açılınca sayfalara geri işlenir; yüklemeden sonra `basvuru.php?form=on-kayit` bir kez açılmalı
- [ ] En son: yeni başvuru bildirimi (Ozan sona bıraktı, 25 Aralık; kanal o zaman seçilecek, öneri Telegram + e-posta). Bildirim gelene kadar panel elle kontrol edilir
- [ ] takipprime.com'da formu açmadan önce: KVKK metninin eksikleri, Google formunun kapatılması ve oradaki başvuruların aktarılması

## Karar bekleyenler
- [ ] Bildirim: e-posta, Telegram ya da ikisi (öneri: ikisi)
- [ ] Kurumda paneli kimler kullanacak
