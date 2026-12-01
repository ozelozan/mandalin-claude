# Yakacık Final · Altın Yıl Reels · üretim notları

**Tarih:** 1 Aralık 2026
**Çıktı:** `cikti/Yakacik-Final-Altin-Yil-reels-v3.mp4` (1080×1920, 30 fps, 35,5 sn, −14 LUFS). v1 ve v2 aynı klasörde.

## Kurallar (Ozan, 1 Aralık 2026)
- Tek video. Kategoriler öne çıkar, öğrenciler tek tek vurgulanmaz. Dönem ya da yıl yazılmaz.
- Sahneler ChatGPT'de üretildi. Firefly bu sürümde kullanılmadı.
- Gerçek öğrenciler dekupe edilmez, altın çerçeveli fotoğraf karesi içinde gösterilir.
- Yazılarda yalnız iki font var:
  - **Cinzel 900:** başlıklar, altın degrade ve parlama ile.
  - **Montserrat 600-800:** etiket, hap, alt yazı ve iletişim.
- Logo orijinal dosyadan: amblem kendi renginde, yazı beyaz, plaka yok.
  - 2. sahnede büyük, 3-9. sahnelerde üstte sabit, kapanışta büyük.
- Geçişler:
  - Giden sahne büyüyüp bulanıklaşarak çıkar, gelen sahne yakından netleşerek girer.
  - Her kesimde altın ışık patlaması ve yatay ışık çizgisi var.
  - Kalıcı payet ve parıltı katmanı tüm sahnelerden kesintisiz akar.
  - Her geçişte whoosh sesi var.

## Kaynaklar
- **AI sahneler:** `kaynak/ai/`. ChatGPT'deki "Create Celebration Image" sohbetinde üretildi.
  - b1 açılış spotu
  - b2 bina: gerçek fotoğraftan gece ve havai fişek düzenlemesi, tabela korundu
  - b3 akademik
  - b4 olimpiyat küresi
  - b5 havuz
  - b6 sanat sahnesi
  - b7 Avrupa rotaları; ayrıca b7-yurtdisi-alt varyantı
  - b9 kürsü
- **Gerçek fotoğraflar** (`uretim/hf/assets/`):
  - bora.jpg: okul sporları kürsüsü
  - koro.jpg ve kursu.jpg: 29 Ekim videosundan kare
  - AMO madalya PNG'leri
- **Ses:**
  - Seslendirme `kaynak/ses/vo-emre-v1.mp3`: Emre Aydın, eleven_v3, stabilite 0.3, hız 1.05.
  - Müzik `kaynak/ses/muzik-v1.mp3`: ElevenLabs v2, 40 sn, sözsüz.
  - Magnific harcaması 888 kredi, yaklaşık 4.600 kredi kaldı.
- **Zamanlama:** Seslendirme 0,6 sn gecikmeyle giriyor. Kesimler: 5,3 · 8,3 · 12,75 · 16,45 · 19,45 · 22,4 · 25,5 · 28,0 · 31,7.
  - Çapalar silencedetect ile doğrulandı. "Şampiyonların" 28,2'de, "sıradaki" 29,97'de.

## Yeniden üretim
```
cd uretim/hf && PATH=$HOME/tools/bin:$PATH npx --yes hyperframes@0.8.216 render . -o ../goruntu-v1.mp4 -f 30 -q delivery
zsh uretim/miks.sh
ffmpeg -i uretim/goruntu-v1.mp4 -i uretim/ses/miks.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest cikti/...mp4
```

## Teyit
- "Yurt dışı üniversite kabulleri" çoğul yazılı; Instagram'da tek kabul görünüyor.
- "Dünya Finali" hapı TIMO'ya katılım hakkına dayanıyor.
- Bora, koro ve kürsü karelerindeki öğrenci yüzleri için reklam izni.

## v2 (1 Aralık 2026, Ozan'ın revizesi)
- **S8 "Hiçbir başarı tesadüf değildir":** üç kare Instagram afişi oldu. Koro karesi yerinde kaldı.
  - Satranç çifte birincilik (DfSQ7eqIgtO)
  - Fermat altın madalya (DfPZICSuTSq)
  - Bora çifte Türkiye birinciliği (DfPNcErOimM)
  - Afişler `kaynak/instagram/` klasöründe, 1600×2000.
- **S9 "Şampiyonların okulunda":** kürsü arka planı korundu. LGS kupaları basamaklara iniyor:
  - 2026 ortada, 2024 solda, 2025 ("3") sağda.
  - Altında Montserrat etiketler var.
  - Kupalar DZurKiIjGLx afişinden `kaynak/kupa-dekupe.py` ile kesildi.
- **Ses:** kupa inişlerinde 28,6 / 28,9 / 29,2 sn'de vuruş sesi var.
- **İndirme yöntemi:** Chrome çoklu indirmeyi engelliyor. Görseller IndexedDB'de toplanıp tek bir yığın JPEG olarak indirildi, sonra ffmpeg ile parçalandı.

## v3 (1 Aralık 2026)
- S8 dördüncü kare: koro çıkarıldı, yerine havuz sahnesindeki okul sporları kürsüsü fotoğrafı (bora.jpg) kondu.
