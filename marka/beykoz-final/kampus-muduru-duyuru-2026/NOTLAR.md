# Beykoz Final — Kampüs Müdürü duyuru postu (7 Aralık 2026)

- Konu: Damla Güven Kenarlı, Beykoz Final Okulları Kampüs Müdürü olarak başladı.
- Portre: `portre-duzenleme/` işinden 1920x2400 düzenlenmiş foto → `girdi/portre.jpg`; dekupe `kaynak/dekupe.py` (rembg isnet, `~/tools/venv-rembg`).
- Arka plan: ChatGPT (Claude in Chrome, Ozan'ın hesabı, sohbet "Arka Plan Görseli"); logo yalnız renk referansı olarak yüklendi, metinsiz lacivert zemin + köşelerde kırmızı/beyaz ipek kurdele → `kaynak/arka-plan.png` (1122x1402).
- Tasarım: kemer (arch) çerçeve içinde portre, ince beyaz dış çizgi + altta kırmızı vurgu; "AİLEMİZE HOŞ GELDİNİZ" (Montserrat), isim Playfair Display, "KAMPÜS MÜDÜRÜ" kırmızı çizgiler arasında.
- Logo: kurum_logolar/beykoz logo dikey.png, yazı beyaza çevrildi, amblem kendi renginde, genişlik %23,8, alt boşluk %3,6, plakasız.
- Boşluk ölçümü (v1): çerçeve altı → başlık 56 px, unvan altı → logo 55 px.
- Üretim: `python3 kaynak/uret.py v1` → `cikti/beykoz-final-kampus-muduru-v1.jpg` (1080x1350).
- Açıklama: `aciklama.txt`.

## v2 (7 Aralık 2026) — Ozan revizesi
- Metin: "AİLEMİZE HOŞ GELDİNİZ" / "Sayın DAMLA GÜVEN KENARLI" (isim büyük harf, Sayın italik) / kırmızı ayraç /
  "Beykoz Final Okulları Kampüs Müdürü" + "olarak atanmıştır." (2 satır). Logo yine en altta.
- Kemer 560x660'a küçüldü; metin bloğu çerçeve altı ile logo üstü arasında flex ile ortalanıyor (+11 px optik düzeltme).
- Ölçüm: çerçeve çizgisi 753 → başlık 824 = 71 px; gövde alt 1028 → logo 1098 = 70 px.
- Açıklamaya #EğitimeYönVerenYarımYüzyıl eklendi.

## v3 (7 Aralık 2026) — Ozan revizesi
- İsim Playfair 800 (56 px), başlık 24 px, gövde 29 px.
- #EğitimeYönVerenYarımYüzyıl görselde logonun sağında, iki satır, solunda kısa kırmızı çizgi, logoya dikey ortalı.
- Ölçüm: çerçeve → başlık 62 px; gövde → logo 63 px.
