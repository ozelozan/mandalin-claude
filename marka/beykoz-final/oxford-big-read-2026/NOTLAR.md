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
