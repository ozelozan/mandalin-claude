# Çengelköy Final VIP — Bursluluk Sınavı A5 broşür (16-17 Ocak 2027)

Instagram afişinden (ChatGPT, `kaynak/on-yuz-chatgpt-ham.png`) uyarlanan çift yüz A5 broşür.

## Çıktılar (`cikti/`)
- `cengelkoy-vip-bursluluk-a5-on-arka-baski.pdf` — matbaa dosyası: 2 sayfa (1 ön, 2 arka), 154x216 mm = A5 + her kenarda 3 mm taşma, TrimBox A5. RGB.
- `bursluluk-a5-on-300dpi.png`, `bursluluk-a5-arka-300dpi.png` — 300 dpi önizleme.

## Ön yüz
- ONLINE KAYIT hapı, site satırı ve alttaki kırmızı şerit çıkarıldı; yerine "BAŞVURU İÇİN 3 KOLAY YOL": 1 karekod, 2 WhatsApp 0545 365 04 04, 3 telefon 0216 310 00 88. Altta yalnız Çengelköy Final VIP logosu.
- Karekod statik, doğrudan https://skskurs.finalegitim.com.tr/ (aracı/yönlendirme/reklam yok), Q hata düzeltme, 19 mm. OpenCV ile okutma testi geçti.

## Arka yüz
- Zemin+başlık+iki kart ChatGPT'de üretildi (ön yüz referans verilerek, alt %30 boş istendi), `kaynak/arka-yuz-chatgpt-ham.png`.
- Altı HTML: BİLGİ VE KAYIT, WhatsApp ve telefon, adres + web, logo.
- Adres (Ozan, 14 Ara): Bahçelievler Mah., Natoyolu Cad., Bosna Bulvarı No: 144 Üsküdar / İstanbul (Doğuş Üniversitesi Yanı).

## Üretim
`kaynak/uret.sh` → `hazirla.py` (ChatGPT görsellerini 300 dpi genişliğe büyütür, logonun lacivert yazısını beyaz yapar, karekod SVG) → headless Chromium ile PDF/PNG → `birlestir.py`.
ChatGPT görselleri 1024-1092 px; Magnific kredisi bittiği için Lanczos + keskinleştirme ile ~1,7x büyütüldü (yazı/karekod/logo vektör veya yüksek çözünürlüklü).
