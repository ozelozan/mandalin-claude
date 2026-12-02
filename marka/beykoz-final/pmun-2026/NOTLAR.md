# Beykoz Final · Primary Model United Nations (PMUN) Reels

Klasör eşleşmesi: Mac’teki çalışma klasörü `marka/beykoz-final/Primary Model United Nations - Beykoz Final/` (git dışı); depoda kopyası `marka/beykoz-final/pmun-2026/`. Ara dosyalar (parca/, taban.mp4, goruntu-v1.mp4, miks-ham.wav) depoya alınmadı, betiklerle yeniden üretilir.

2 Aralık 2026. Kaynak: aynı klasördeki 11 WhatsApp videosu (her öğrenci tek İngilizce cümle) + 1 grup fotoğrafı.

## Akış (52,4 sn, 1080x1920, 30 fps)
- 0–3,0 sn başlık: grup fotoğrafı tam kadraj, "PMUN" harfleri düşer (tokmak vuruşu + sarsıntı), kırmızı çizgi, PRIMARY MODEL UNITED NATIONS, BEYKOZ FİNAL OKULLARI. Zoom-through ile videoya geçiş.
- 3,0–45,9 sn: 11 konuşmacı, sıra = hikâye: PMUN nedir → dünya → diplomat → sorunlar → dinlemek → fikir paylaşmak → birlikte çözmek → gurur → hazırız → delegeleriz → See you at PMUN.
- 45,9–48,9 sn köprü: grup fotoğrafı tam + "Think globally, act diplomatically!" (açıklama metninden).
- 48,9–52,4 sn kapanış: beyaz perde aşağıdan, renkli dikey Beykoz logosu (360 px), kırmızı çizgi, PRIMARY MODEL UNITED NATIONS.
- Beyaz yazılı logo (220 px) alt ortada 1,6–48,8 sn sabit.

## Ses
- Her klip: gürültü azaltma (afftdn), 100 Hz–9,5 kHz bant, 3,2 kHz +4 dB anlaşılırlık, kompresör, iki geçişli loudnorm -16 LUFS (klipler arası seviye eşit).
- Konuşmalar üst üste binmez; geçişler (xfade 0,4 sn) konuşmacılar arasındaki boşluğa ortalanır, kelime kesilmez.
- Fon müziği: kaynak/fon-muzik-magnific.mp3 (Magnific, ElevenLabs Music v2, sözsüz, 70 sn). Konuşma altında 0.085 (~20 dB altta), başlık/köprü/kapanışta 0.30.
- Teslim -14 LUFS, TP -1,5.

## Hat
uretim/parca.sh → uretim/taban.py → uretim/altyazi.py → uretim/hf (HyperFrames) render → uretim/miks.sh → birleştirme (NOTLAR sonundaki komut).

## Doğrulanamayanlar
- Whisper kesin değil: 02 "We/I want", 03 "act like diplomats", 08 "We/They will represent", 10 başındaki "Hand off/Hands up" (kesildi). Altyazılar düzeltilmiş metindir.
- Kulakla dinlenmedi.
# Birleştirme: goruntu-v1.mp4 + ses/miks-ham.wav → iki geçişli loudnorm -14 LUFS, TP -1.5 → cikti/Beykoz-Final-PMUN-reels-v1.mp4

## v2 (2 Aralık 2026, Ozan revizyonu)
- Altyazı küçültüldü: 58 → 46 px, kutu taşması 13 → 11 px.
- Yüz tespiti (yunet) ile altyazı bandına (1210–1300 px) yüzü düşen 4 sahne bulundu: 1. (PMUN means), 4. (talk about), 6. (share our ideas), 9. (excited/ready). Bu sahnelerde altyazı üstte, kelimeler alt alta; 1. ve 6. sahnede tabelanın altında (top 660), 4. ve 9.'da üstte (top 300).
- Teyit edilemeyen kelimeler Ozan'ın kararıyla olduğu gibi kaldı.
- Çıktı: cikti/Beykoz-Final-PMUN-reels-v2.mp4 (v1 duruyor).
