# Mac mini'deki iPad: durum ve kullanım değerlendirmesi

İnceleme tarihi: 7 Aralık 2026 (USB üzerinden `ideviceinfo` ile okundu)

## Cihaz

| Bilgi | Değer |
|---|---|
| Ad | Ömer Asaf (ağda `Omer-Asaf-2.home`, 192.168.1.28) |
| Model | iPad 4. nesil, Wi-Fi + Cellular, 32 GB (MD523TU/A, iPad3,6) — 2012 |
| İşlemci | Apple A6, 32 bit (armv7s) |
| İşletim sistemi | iOS 10.3.4 (14G61) — bu cihazın alabileceği son sürüm, 2019'dan beri güncelleme yok |
| Depolama | 28,7 GB kullanılabilir alanın 19,4 GB'ı boş |
| Pil | İncelemede %16, şarjda; Mac mini USB'si yalnız 7,5 W veriyor (iPad 12 W ister) |
| Bağlantı | Lightning, USB 2.0; Mac'e güvenilmiş (eşleşme var); şifre yok; SIM yok |
| Wi-Fi MAC | 98:B8:E3:E1:0C:75 |

## Neyi yapamaz

- **Sidecar / Universal Control** (Mac'in ikinci ekranı): iPadOS 13 ve daha yeni iPad ister. Olmaz.
- **Yeni App Store uygulamaları**: güncel uygulamalar iOS 15-17 ister. Instagram, Meta Business Suite, Canva, ChatGPT, CapCut kurulamaz.
- **Modern web uygulamaları**: Safari 10'da WebRTC yok, yeni JavaScript özelliklerinin bir kısmı yok. Claude artifact'larımız (takvim, kasa) ve Google uygulamaları büyük ihtimalle düzgün açılmaz.
- **Güvenlik**: 2019'dan beri yama almıyor. Meta, banka, e-posta gibi önemli hesaplara bu cihazdan giriş yapılmamalı.

## Neyi iyi yapar

Ekranı (9,7" Retina, 2048×1536) hâlâ iyi; video oynatma (H.264 MP4) ve basit web sayfaları sorunsuz.
Doğru yol: işi **Mac mini yapar, iPad yalnızca gösterir**. Mac mini yerel ağda sade bir sayfa
sunar (eski Safari'ye uygun, kendini yenileyen), iPad tam ekran açar ve Rehberli Erişim ile kiosk olur.

## Ürün önerileri (öncelik sırasıyla)

1. **Mandalin Pano (masa/duvar ekranı)** — önerilen ilk ürün.
   Günün işleri (çalışma takvimi), bekleyen tahsilatlar (kasa), aktif Meta reklamlarının dünkü
   harcama/sonuç özeti, yaklaşan domain/SSL yenilemeleri (Turhost), saat ve tarih.
   Mac mini her 5-10 dakikada veriyi toplar, sade HTML üretir; iPad otomatik yeniler.
   Mevcut sabah bülteni ve gün içi takvim özeti görevlerinin çıktısı buraya da düşer.
2. **Teleprompter (çekim metni okuyucu)** — Ozan'ın yüz+ses çektiği videolar için.
   Metin Mac'ten gönderilir, iPad kameranın yanında kayar; hız/duraklatma Mac'ten veya telefondan.
3. **Ofis/toplantı vitrini** — müşteri toplantısında ya da okul etkinliklerinde Reels ve
   tasarım portföyünün döngüde oynadığı ekran. Videolar Mac'ten otomatik eşitlenir.
4. **Müşteri onay ekranı** — hazır postun/Reels'in telefon akışında nasıl görüneceğini
   toplantıda göstermek için önizleme sayfası.

## Kurulum notları

- Sürekli açık kullanım için 10-12 W Apple adaptörüyle prize bağlanmalı; Mac mini USB'si
  ekran açıkken pili ancak yerinde tutar. Pil 2012'den kalma, yıpranmış olabilir.
- Ayarlar: Otomatik Kilit "Hiçbir Zaman", Rehberli Erişim açık, parlaklık sabit.
- Sayfa Mac mini'den yerel ağda sunulur (internete açılmaz); iPad'de "Ana Ekrana Ekle" ile tam ekran.
- Sunucu Mac mini açılınca otomatik başlar (launchd).

## İkinci ekran denemesi (7 Aralık 2026)

- (İlk deneme, sonra kaldırıldı) BetterDisplay (Homebrew cask) ile "iPad" adlı 4:3 sanal ekran: 1024×768 HiDPI (2048×1536 piksel),
  ana ekran PA279CRV olarak kalır, aynalama kapalı (genişletilmiş masaüstü).
  Dikkat: ilk bağlanışta sanal ekran ana ekran + aynalama oldu; `betterdisplaycli set -tagID=3 -mirror=off`
  ve `-tagID=2 -main=on` ile düzeltildi.
- `kaynak/ekran_yayini.py`: ffmpeg sanal ekranı yakalar (avfoundation, nv12, 12 kare/sn, JPEG q6),
  yerel ağda http://192.168.1.74:8765/ adresinden yayınlar; iPad Safari kareleri sırayla çeker.
  Ölçüm: 12 kare/sn, ~210 KB/kare, ~2,5 MB/sn.
- Kullanım: pencereyi (WhatsApp vb.) fareyle sağdaki iPad ekranına sürükle; yazma/tıklama Mac'ten.
- Otomatik başlatma: `~/Library/LaunchAgents/com.mandalin.ipad-ekran.plist` (kopyası `kaynak/` altında),
  betik `~/tools/ipad-ekran/ekran_yayini.py` kopyasından çalışır, günlük `~/tools/ipad-ekran/gunluk.txt`.
  Arka planda çalışan Python için Ekran Kaydı izni
  (Sistem Ayarları → Gizlilik ve Güvenlik → Ekran ve Sistem Sesi Kaydı → Python) bir kez verilmeli.
  Betik güncellenirse `~/tools/ipad-ekran/` kopyası yenilenip
  `launchctl kickstart -k gui/$(id -u)/com.mandalin.ipad-ekran` ile yeniden başlatılır.

## BetterDisplay yerine kendi sanal ekranımız (7 Aralık 2026)

BetterDisplay 14 günlük Pro denemesiyle geliyor ve ücretsiz sürümü yalnız ticari olmayan kullanım için.
Bu yüzden kaldırıldı; yerine macOS'un kendi CGVirtualDisplay arayüzüyle küçük bir araç yazıldı:

- `kaynak/sanal_ekran.m` → derlenmiş hali `~/tools/ipad-ekran/sanal_ekran`
  (`clang -fobjc-arc -framework Foundation -framework CoreGraphics sanal_ekran.m -o ~/tools/ipad-ekran/sanal_ekran`).
  "iPad" adlı 1024×768 HiDPI ekran açar; aynalamayı kapatır, gerçek monitörü ana ekran bırakır,
  sanal ekranı onun sağına koyar. Süreç kapanınca ekran da kaybolur.
- Başlangıç: `~/Library/LaunchAgents/com.mandalin.ipad-sanal-ekran.plist` (kopyası `kaynak/` altında).
- Ücretsiz, lisans gerektirmez. CGVirtualDisplay Apple'ın belgelenmemiş arayüzü; büyük bir macOS
  güncellemesinden sonra bozulursa ilk bakılacak yer burası.
- Ekranı geçici kapatmak: `launchctl bootout gui/$(id -u)/com.mandalin.ipad-sanal-ekran`
