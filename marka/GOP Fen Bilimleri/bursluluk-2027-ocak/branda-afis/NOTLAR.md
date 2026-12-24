# GOP Fen Bilimleri — Bursluluk branda (160x90 cm) + afiş (70x90 cm)

24 Aralık 2026. Bursluluk postunun (hediyeli v4) iki büyük baskı uyarlaması.

- `cikti/GOP_bursluluk_branda_160x90cm_baski.pdf`: 160x90 cm net ölçü, taşmasız. Yazı ve logo kenardan yaklaşık 7 cm içeride (kıvırma/kuşgözü payı).
- `cikti/GOP_bursluluk_afis_70x90cm_baski.pdf`: 70x90 cm + her kenarda 2 mm taşma (sayfa 70,4x90,4; kesim kutusu PDF'te tanımlı). Yazılar kesimden en az 4 cm içeride.
- Telefon ve "Gaziosmanpaşa Meydan" hardal bantta kömür yazı. Telefon harf yüksekliği: branda ~7 cm, afiş ~2,8 cm.
- Karekod (afiş): `https://gopfenbilimleri.com/bursluluk?kaynak=afis`, okutma testi geçti. "kaynak=afis" etiketinin sitede ayrı raporlandığı doğrulanmadı; sayfa açılıyor.
- Görsel: ChatGPT ile yazısız sahne (`chatgpt/sahne-ham.png`), Real-ESRGAN 4x. Branda 130 dpi, afiş 236 dpi. Yazı, logo, ikon, karekod vektör; font gömülü. Renk RGB.
- Posttan farklar: hedef tahtası ve "Hemen Başvur" butonu yok; ürün okları yerine hediye satırı.
- Kaynak: `kaynak/zemin.py <x4.png>` → `kaynak/build.js` → `kaynak/bitir.py`.

## v2 (24 Aralık)
Ozan: "Sınıf seviyeleri, ödüller, tarih ön planda olsun". Sınıflar hardal kutuda, tarih en büyük yazı, ödüller çerçeveli kutuda büyük; "Tanışma ve Bursluluk Sınavı" tek satır üst başlık. Afişte karekod kutusu 9,8 cm. v1 önizlemeleri `cikti/alternatif/`.

## v3 (24 Aralık)
Brandada logo ~%40 büyütüldü (32 → 44 cm); yazı boyutları aynı, satır araları ve kutu içleri daraltıldı.
