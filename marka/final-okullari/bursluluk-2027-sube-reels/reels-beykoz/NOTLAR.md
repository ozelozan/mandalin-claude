# Beykoz Final'in Bursluluk Sınavı Reels

Çengelköy v5'in (`../reels-cengelkoy/`) birebir uyarlaması. Ses: Deniz Altaş, `../reels-cengelkoy/deniz_altas seslendirme/Beykoz Final Okulları_3.wav`.

## v1 (30 Kas 2026): `cikti/beykoz-final-bursluluk-reels-v1-deniz.mp4`
- Ses `kaynak/ses_duzenle.py` ile boşlukları kesildi, hızlandırma yok → `ses/vo-deniz.wav` (24,9 sn). Kelime zamanları `kaynak/kelime.py` (faster_whisper) → `ses/vo-deniz-kelime.json`.
- Görüntü zamanları Çengelköy v4 sesine göre yazılı; `ses/zaman-esleme-v4-beykoz.json` (44 kelime) ile Beykoz sesine kaydırılıyor (index.html başındaki T() ve ses_miks.py).
- Telefon 0216 322 60 50: rakamlar ve pop efektleri eşlemesiz, Beykoz sesine doğrudan bağlı (17.72 / 19.06 / 20.02 / 20.52).
- Şube adı `sube-beykoz.png` (daha yüksek, top 326); sol üst dalganın oku "b" harfinin soluna alındı.
- Logo: `marka/beykoz-final/logo/logo-tam.png`, yazı kısmı beyaza çevrildi (amblem aynı) → `hf/assets/logo.png`.
- Süre 26 sn, -14 LUFS.

Yeniden üretmek: `kaynak/ses_miks.py` → `hf` içinde `npx hyperframes@0.8.216 render` → ffmpeg ile ses ekle (komut Çengelköy NOTLAR.md'de).
