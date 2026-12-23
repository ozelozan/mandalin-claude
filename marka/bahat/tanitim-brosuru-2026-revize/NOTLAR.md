# Bahat Kurs tanıtım broşürü 2026 revize (v1, 22 Aralık 2026)

- 3 kırım, kesim 445,5×210 mm (panel 148,5), 3 mm taşma. Dış: 7. Sınıf | Deneme kulüpleri + iletişim | Kapak. İç: YKS | LGS | 11. Sınıf.
- Üretim: `~/tools/venv-img/bin/python kaynak/uret.py A` (lobi kapak) veya `B` (sınıf kapak). Yazılar vektör, font Rubik.
- Kapak zeminleri ChatGPT (`chatgpt/`), gerçek şube fotoğrafından; 4 kat büyütme realesrgan. Başlık ve logo vektör.
- Kutu fotoğrafları gerçek mekân: Gaziosmanpaşa ve Sultangazi çekimleri, "BAHAT KURS 2.mp4", Mahsus Kütüphane tanıtım videosu kareleri. Kırpılmış halleri `kaynak/gorsel/kutu/`.
- Logo ve ikonlar 17 Eylül 2026 PDF'inden vektör çıkarıldı (`varlik-cikar.py`), yayınevi logoları `logo-kirp.py`.

## Teyit bekleyenler
- LGS Pro Lig: kutulardaki seri sayıları toplamı 63, metinde 65.
- 11. sınıf ders saati: kurum metni yalnız "hafta sonu sabah", eski broşürde hafta içi de var (korundu).
- 7. ve 8. sınıf için de "Gece 23.00'a kadar açık kütüphane" geçerli mi?
- İçe kıvrılan panel payı matbaaya sorulacak.

## Kapak ve baskı
- Ozan 22 Aralık 2026'da **kapak A (lobi)** seçti; B arşivde.
- Baskı dosyası `cikti/Bahat-Tanitim-Brosuru-BASKI-CMYK.pdf`: önce `uret.py A`, sonra `cmyk.py A` (Coated FOGRA39, koyu metin K100, en yüksek toplam mürekkep %296).
- Teyitlerde metin değişirse iki betik sırayla yeniden çalıştırılır.

# v2 (22 Aralık 2026) — GEÇERLİ SÜRÜM
Ozan v1'i beğenmedi: kapak komple ChatGPT tasarımı olsun, iç sayfalarda eğik/dalgalı desen, renk geçişi ve logo olmasın, deneme kulübü sayfası hiç değişmesin ve telefon eklenmesin, iletişim 7. sınıfta logonun yanında küçük ve zarif dursun, kapak logosu küçük olsun. Renkler: açık gri, turuncu, kırmızı, turkuaz.
- Kapak C (fotoğraf mozaiği) ve D (tek lobi fotoğrafı): promptlar `chatgpt/PROMPTLAR-v2.md`, ham görseller `chatgpt/kapak-C|D-ham.png`. Fotoğraflar ChatGPT'den; blok, başlık ve logo aynı ölçülerle vektör.
- Deneme kulübü sayfası özgün AI dosyasından vektör ve kendi CMYK'sıyla birebir ("120'DEN" binmesi dahil).
- Üretim: `kaynak/uret2.py C`, sonra `kaynak/cmyk2.py C` (D için D). v1 çıktıları `cikti/eski-v1/`.

**23 Aralık 2026:** Ozan kapak C'yi (mozaik) seçti, D silindi (git geçmişinde duruyor). 7. sınıf deneme sayısı 60+ yerine 40 oldu.
