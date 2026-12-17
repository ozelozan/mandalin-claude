# Yakacık Final Okulları — Standart video kapanışı

Ozan, 17 Aralık 2026: "Tüm bitiş videolarında kurum logosu olsun ve standart olsun." Bundan sonra Yakacık Final'in
**her** videosu (Reels, hikâye, yatay etkinlik videosu) bu kapanışla biter. Farklı logo kurulumu, telefon/adres pili,
slogan eklenmez.

- Beyaz zemin, orijinal renkli `logo-tam.png` (yeniden çizim, renk değişimi, plaka yok).
- Logo genişliği ekranın ~1/3'ü (dikeyde 360 px), ortada; altında kısa kırmızı (#CB3631) çizgi.
- Logo 0,6 sn'de hafifçe büyüyerek (0,94 → 1) belirir, çizgi ortadan açılır. Süre 3,0 sn, sessiz (müzik üstünden söner).
- Bağlantı: son sahneden 0,5 sn `fadewhite` xfade. Sahnelerdeki alt logo bu geçişte söner.

Dosyalar: `kapanis-dikey.mp4` (1080×1920), `kapanis-yatay.mp4` (1920×1080), 30 fps. Yeniden üretmek ya da 25 fps kopya:
```
python3 kapanis.py            # 30 fps
python3 kapanis.py --fps 25   # 25 fps (yatay etkinlik hattı kur.js 25 fps)
```
İlk kullanım: `fikirler-yaristi-2026/kaynak/build.py` (KAPANIS sabiti).
