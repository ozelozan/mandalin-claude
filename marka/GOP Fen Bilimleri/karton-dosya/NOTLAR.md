# GOP Fen Bilimleri — cepli karton dosya (dış yüz)

19 Aralık 2026. Ozan'ın örnek şablonundaki (`girdi/ornek-sablon.pdf`, Bahat tasarımı) bıçak hattı birebir korunarak GOP Fen Bilimleri Premium kimliğine uyarlandı.

- Kalıp: kapaklar 220x310 mm (arka sol, ön sağ, sırt kırımı ortada), arka kapağa bağlı 80 mm cep (2 kartvizit yuvası), 18 mm yapıştırma kulağı, 2,5 mm taşma. Sayfa 463x395 mm = bıçak hattının dış sınırı.
- Renkler: kömür #1F1B18, hardal #E3A41A, krem #F4ECDF; yazı Urbanist (PDF'e gömülü). Logolar `logo-premium-v4-G-hedefin-merkezi/svg` orijinal dosyaları.
- Ön kapak: krem zemin, dikey renkli logo, "Hedefe giden yolda premium eğitim", sağ üstte hedef halkaları; altta kömür bant (LGS hazırlık 5-6-7-8, telefon, web, Instagram).
- Arka kapak: kömür zemin, silik G amblemi, ters yatay logo, adres/telefon/web/Instagram, Instagram karekodu.
- Cep: içe katlandığı için ters basılır (katlanınca düz okunur); yatay renkli logo + web/telefon, kartvizit yuvalarından uzakta.
- Karekod: https://www.instagram.com/gopfenbilimleripremium/ (segno, vektör), okutma testi geçti. Hesap Google'da "Gaziosmanpaşa Fen Bilimleri | Premium | LGS Hazırlık Kursu" olarak doğrulandı.
- Güvenli alan: tüm yazılar kesim/kırım çizgisine en az 11-12 mm (betik ölçüp yazar).
- Çıktılar (`cikti/`): `GOP_karton_dosya_baski.pdf` (bıçak çizgili), `GOP_karton_dosya_baski_bicaksiz.pdf`, `GOP_karton_dosya_bicak.svg` (yalnız bıçak), önizleme PNG. PDF'te raster görsel yok, tamamı vektör. Renkler RGB; matbaa CMYK'ya çevirir.
- Üretim: `NODE_PATH=<playwright-core + @fontsource/urbanist> node kaynak/karton.js`.
