# Shumi Atelier açılış sayfası

- Yayın adresi: `shumiatelier.com` (Turhost, ad sunucuları cpns1/cpns2.turhost.com). `site/` klasörünün içi yüklenir.
- Logo: `../shumi-kurumsal-kimlik.pdf` 1. sayfasından `logo_cikar.py` ile birebir vektör. Panel + daire düzeni PDF 3. sayfadaki etiketin oranları.
- Üretim: `python3 -I kaynak/logo_cikar.py ../shumi-kurumsal-kimlik.pdf site/logo.svg kaynak/logo-parcalar.json`, sonra `~/tools/venv-img/bin/python kaynak/kur.py`.
- Kontrol: `PLAYWRIGHT_BROWSERS_PATH=~/tools/chromium/browsers node kaynak/kontrol.js <klasör>` (7 ekran boyu, animasyon kareleri, paylaşım görseli ve ikonlar).
- **22 Aralık 2026: canlıda**, sunucu klasörü `/home/ajansman/shumiatelier.com`. www ve http, `https://shumiatelier.com` adresine yönlenir (`site/.htaccess`). `logo.svg` sunucuya yüklenmedi, sayfa kullanmıyor.
- PDF'te iletişim bilgisi ve faaliyet alanı yok; Ozan'dan gelince eklenecek.
