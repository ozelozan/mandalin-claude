# Beykoz Final — Oxford 17th Big Read Instagram postu

- Referans: `kaynak/referans.jpg` (Ozan'ın gönderdiği afiş; karartılmış alanlar ve "Stand Day" kutusu çıkarıldı).
- Görsel: ChatGPT (referans yüklendi, logo/okul adı olmadan, altta boş açık bant istendi) → `kaynak/chatgpt-v1.png` (1092x1440).
- Logo: orijinal yatay logo (`kaynak/logo-yatay.png`, Final Okulları/Beykoz Final Okulları/beykoz final bina ve logo), plakasız, alt orta, genişliğin %50'si.
- Çıktı: `cikti/beykoz-final-oxford-big-read-v1.jpg` — 1080x1440 (Instagram 3:4).
- Üretim: `python3 kaynak/logo_yerlestir.py kaynak/chatgpt-v1.png cikti/...jpg 0.50 55`
- Metinler: Read • Explore • Discover / Oxford 17th Big Read / A Global Reading Project! / Let’s read, let’s grow together! / Project Deadline 31 March.

## v2 (1 Aralık 2026)
- Ozan: logo dikey kullanılmalı (amblem üstte, yazı altta); alt alan yetmeyebilir.
- Çözüm: ChatGPT görseli Magnific Expand ile 1232x1640'a genişletildi (`kaynak/genisletilmis-v2.png`, 130 kredi). Expand yazıları yeniden çizdiği için orijinal ChatGPT görseli (70,1) ofsetiyle yumuşak kenarla geri yapıştırıldı → yazılar birebir ChatGPT çıktısı.
- Logo: `kaynak/logo-dikey.png` (kurum_logolar/beykoz logo.png, orijinal), 337x290, alttan 50 px, plakasız.
- Üretim: `python3 kaynak/uret_v2.py 290 50` → `cikti/beykoz-final-oxford-big-read-v2.jpg` (1080x1440).

## v3 (1 Aralık 2026)
- Ozan: amblem yazıya göre çok büyük, küçült; kurum logolarında bu logo olmalı.
- `kaynak/logo_dikey_duzenle.py`: orijinal dikey logodan amblem ve yazıyı saydam satır bandından ayırır, amblemi yazı genişliğinin %38'ine indirir (boşluk = yazı yüksekliğinin %12'si). Yeniden çizim/renk değişimi yok.
- Yeni logo: `kaynak/logo-dikey-kucuk-amblem.png` → kurum logolarına da `marka/kurum_logolar/beykoz logo dikey.png` olarak kopyalandı (orijinal `beykoz logo.png` duruyor).
- Üretim: `python3 kaynak/uret_v2.py 280 55 logo-dikey-kucuk-amblem.png beykoz-final-oxford-big-read-v3.jpg` (logo 419x280).

## v4 (1 Aralık 2026)
- Ozan: v3'te logo hâlâ çok büyük; ölçü olarak Beykoz Final Instagram gönderisi https://www.instagram.com/p/DgHNs5dCurc/ (24 Kasım Öğretmenler Günü) verildi.
- Ölçüm (1638x2048, renkli piksel): amblem/yazı genişliği 0.40, amblem-yazı boşluğu = yazı yüksekliğinin 0.41'i, yazı genişliği = görsel genişliğinin %23,8'i, alt boşluk %3,6.
- `kaynak/logo_ig_olcu.py` → `kaynak/logo-dikey-ig.png` (kurum logolarındaki `beykoz logo dikey.png` bununla değiştirildi).
- Üretim: `python3 kaynak/uret_v2.py 206 52 logo-dikey-ig.png beykoz-final-oxford-big-read-v4.jpg` (logo 258x206, yazı genişliği 257 px).

## v5 (1 Aralık 2026)
- Ozan: "31 March" kartı üstteki kapaklara yapışık, logo ile arası çok açık; boşluklarda eşitlik/denge her tasarımda korunmalı.
- `kaynak/uret_v5.py`: kart orijinal pikselleriyle kesilip aşağı taşındı, eski yeri yandaki zeminden yatay geçişle dolduruldu. Kapak altı → kart üstü = kart altı → logo üstü = 68 px (kapak_alt 869, kart 938-1114, logo 1182-1388, alt boşluk 52).
- Çıktı: `cikti/beykoz-final-oxford-big-read-v5.jpg`.
