# Sanse – Melisa Polat Reels v1 ("Yurt dışında okumak sana ne kazandırır?")

- Çıktı: `cikti/sanse-melisa-polat-reels-v1.mp4`. 1080x1920, 30 fps, 46,5 sn, -14 LUFS.
- Ham çekim (`sanse reel - melisa polat-v1.mp4`, 138,6 sn) sadece Ozan'ın klasöründe duruyor, commit edilmedi.

## Kurgu
- 7 bölüm alındı: kanca, diploma, kariyer, deneyim, dil, maliyet, kapanış. Toplam 43,47 sn. Kesim noktaları `uretim/kesimler.json` dosyasında, kare sınırına oturtuldu.
- Çıkarılanlar: "bir daha alıyorum" denen tekrar çekimler (50,5 / 56,5 / 87,3 / 104,8 sn civarı), ilk dil denemesi (80–86 sn) ve tüm sessiz bekleme yerleri.

## Görüntü
- Zemin: Firefly'da Nano Banana 2 ile üretildi (`uretim/assets/ofis-zemin.png`). Beyaz raflar, kobalt duvar, perdeli pencere ve limon saksı var. Bulanıklık 5 px.
- Dekupe: Robust Video Matting kullanıldı (`~/tools/modeller/rvm_resnet50_fp32.onnx`). En büyük parça tutuluyor. Saç kenarında RVM ön plan rengiyle renk temizliği yapılıyor.
- Dekupe hatası: dil bölümünün sonunda (kaynakta 94,17–94,63 sn) RVM siyah eteği saydamlaştırdı ve arkadaki zemin göründü. `KILIT=94.1,1450` ile 1450 px altındaki maske son temiz kareye kilitlendi; sorun giderildi. QC: `taban/qc*.json`, 1304 kare tarandı.
- Renk: cilt maskesiyle bilateral yumuşatma uygulandı, dokunun %45'i geri katıldı. Yüz ve saç biçimine dokunulmadı. Kontrast %10 artırıldı, orta tonlar sıcak, gölgeler serin tutuldu. Sağdaki pencereden gelen ışığa göre kenar ışığı ve gölge eklendi, üstüne hafif gren verildi.

## Ses
- Kaynak 22 kHz AAC olduğu için 9 kHz üstü yoktu, 150 Hz'te de uğultu vardı.
- Zincir (`kaynak/ses-zinciri.txt`): highpass 75, 150 Hz çentik, afftdn, 300 Hz -3,5 dB, 3,2 ve 6,5 kHz varlık artışı, aexciter, deesser, kompresör.
- `hava_ekle.py` 9 kHz üstüne düşük seviyede harmonik ekliyor.
- Müzik: `muzik.py` ile sentezlendi (D majör, 96 bpm, sözsüz, tek parça). Konuşmanın yaklaşık 13 dB altında (data-volume 0.075).
- Adobe Enhance Speech'e gönderildi ama sonuç alınamadı (poll aracı yok). Yerel zincir kullanıldı.

## Grafik (uretim/index.html, HyperFrames)
- Kanca: "YURT DIŞINDA OKUMAK / SANA NE KAZANDIRIR?" başlığı.
- İmza öğe: üstte 5 pinli noktalı yol haritası rotası. Her madde başında pin limon rengine döner ve rota ilerler. "Yol haritanı" kelimesinde bütün rota parlar.
- Madde kartları: 01 DİPLOMA, 02 KARİYER, 03 DENEYİM, 04 YABANCI DİL, 05 MALİYET / BURS. Ardından "HANGİ ÜNİVERSİTE?" ve "YORUMLARA YAZ" balonu.
- Altyazı göğüs hizasında (1188 px), kelime kelime limon vurgu kutusuyla.
- Alt logo: amblem kendi renginde, yazı beyaz (`logo-alt-beyaz.png`, orijinal logo.png'den).
- Kapanış: Sanse standardı (beyaz zemin, 520 px logo, limon çizgi, outro sesi).

## Yeniden üretim
1. `kaynak/taban_hepsi.sh 0 1 2 3 5 6`, sonra dil bölümü için `KILIT=94.1,1450 kur_taban.py ... 89.7667 94.6333`.
2. Bölümleri concat ile `taban.mp4` olarak birleştir.
3. Kesik sesi ses zinciri ve `hava_ekle.py`'den geçir, `ses-son.wav` elde edilir.
4. `muzik.py assets/muzik.wav 47` ile müziği üret.
5. `hyperframes render -q delivery -f 30`, ardından iki geçişli loudnorm (-14 LUFS, TP -1,5).

## Açık konular
- Video kulakla dinlenmedi. Ses tonu ve müzik seviyesi Ozan'ın onayını bekliyor.
- Maliyet cümlesi kayıttaki haliyle kaldı: "ya ücretsiz ya da düşük harçlı ve bazılarında ise bursla okuyabilirsin". Dil bilgisi biraz ağır ama anlam doğru.
- Kapanışta "hangi üniversitede" deniyor (brifte "hangi ülkede" yazıyordu). Kart buna göre "HANGİ ÜNİVERSİTE?" yapıldı.
