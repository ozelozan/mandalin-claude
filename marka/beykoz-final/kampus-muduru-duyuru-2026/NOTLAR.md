# Beykoz Final — Kampüs Müdürü duyuru postu (7 Aralık 2026)

- Konu: Damla Güven Kenarlı, Beykoz Final Okulları Kampüs Müdürü olarak başladı.
- Portre: `portre-duzenleme/` işinden 1920x2400 düzenlenmiş foto → `girdi/portre.jpg`; dekupe `kaynak/dekupe.py` (rembg isnet, `~/tools/venv-rembg`).
- Arka plan: ChatGPT (Claude in Chrome, Ozan'ın hesabı, sohbet "Arka Plan Görseli"); logo yalnız renk referansı olarak yüklendi, metinsiz lacivert zemin + köşelerde kırmızı/beyaz ipek kurdele → `kaynak/arka-plan.png` (1122x1402).
- Tasarım: kemer (arch) çerçeve içinde portre, ince beyaz dış çizgi + altta kırmızı vurgu; "AİLEMİZE HOŞ GELDİNİZ" (Montserrat), isim Playfair Display, "KAMPÜS MÜDÜRÜ" kırmızı çizgiler arasında.
- Logo: kurum_logolar/beykoz logo dikey.png, yazı beyaza çevrildi, amblem kendi renginde, genişlik %23,8, alt boşluk %3,6, plakasız.
- Boşluk ölçümü (v1): çerçeve altı → başlık 56 px, unvan altı → logo 55 px.
- Üretim: `python3 kaynak/uret.py v1` → `cikti/beykoz-final-kampus-muduru-v1.jpg` (1080x1350).
- Açıklama: `aciklama.txt`.
