# GOP Fen Bilimleri — Bursluluk A5 broşür (ön + arka)

18 Aralık 2026. Ön yüz bursluluk postunun (hediyeli v4) A5 uyarlaması; arka yüz kurum tanıtımı + online başvuru karekodu.

- Ölçü: A5 148x210 mm + 2 mm taşma = 152x214 mm. Yazılar kesimden en az 6 mm içeride (ölçüm betikte).
- Baskı dosyası: `cikti/GOP_bursluluk_brosur_A5_baski.pdf` (2 sayfa, yazılar vektör). Önizlemeler 300 dpi PNG.
- Ön yüz görseli: ChatGPT ile 2:3 yeniden yerleşim (`chatgpt/on-ham.png`, 1024x1536 ≈ 171 dpi). Logo, Bluetooth/Karaoke etiketleri, telefon, web, adres vektör.
- Arka yüz: renkli logo, site başlığı "Hedefe giden yolda premium eğitim", site tanıtım metni, şube fotoğrafları (bina, danışma, Atatürk köşesi), 6 madde (siteden), kömür panelde karekod + iletişim.
- Karekod: Ozan'ın PDF'iyle aynı adres (`https://gopfenbilimleri.com/bursluluk?kaynak=brosur`), segno ile vektör olarak yeniden üretildi, okutma testi geçti.
- Adres/telefon siteden: Merkez Mah. Ali Galip Bey Cd. No:21E Kat:5 Gaziosmanpaşa / İstanbul · 0535 103 61 65.
- Bina fotoğrafı sağdaki başka kurum tabelası görünmesin diye GOP tabelasına kırpıldı.
- Kaynak: `kaynak/brosur.js` (Node + playwright-core + @fontsource/urbanist).
