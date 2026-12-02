# WhatsApp hareketli çıkartmaları: Frutimals

Instagram'daki @frutimals Reels'lerinden kesilmiş hareketli çıkartmalar: mandalina kız ve şapkalı portakal oğlan.
**Yalnızca kendi aramızda kullanım içindir.** Karakterler Frutimals'a aittir. Mandalin hesaplarında ya da müşteri
yazışmalarında kullanılmaz, paket herkese açık bir yere yüklenmez.

## Klasör

- `cikti/`: WhatsApp'a eklenecek dosyalar (512×512 hareketli WebP, her biri 500 KB altı) ve `tray.png` (96×96 paket simgesi)
- `onizleme/`: açık yeşil zemin üstünde GIF önizlemeler
- `ham/`: indirilen Reels videoları (yt-dlp)
- `ara/`: kesitler, Magnific'e gönderilen toplu videolar ve Magnific'ten gelen şeffaf `.webm` dosyaları
- `kaynak/`: `secim.txt` (hangi saniyeler), `hazirla.sh` (kesme), `uret.py` (WebP üretimi)

## Çıkartmalar

| Dosya | Sahne |
|---|---|
| ikili-opucuk | Mandalina portakalı yanağından öpüyor |
| ikili-battaniye | Battaniyenin altından gülerek çıkıyorlar |
| ikili-barisma | Küs mandalina yastığa sarılmış, portakal sarılıp barıştırıyor |
| ikili-selfie | Birlikte telefona bakıyorlar |
| ikili-yaslanma | Mandalina portakalın omzuna yaslanıyor |
| ikili-maske | Mandalina LED maskeli, portakal patlamış mısırla |
| ikili-kalp | Mandalinanın yanakları pembe, kalpler |
| mandalina-utanma | Kıkırdayıp utanıyor |
| mandalina-aglama | Gözleri dolmuş, şaşkın |
| mandalina-kus | Yastığa sarılmış, küs |
| mandalina-gunaydin | Uyanıp gülümsüyor |
| mandalina-maske | LED cilt bakım maskesi |
| mandalina-kurabiye | Kurabiye kavanozuyla utangaç |
| ikili-sarki | Mandalina mikrofonla şarkı söylüyor, portakal kulaklarını kapatıyor |
| mandalina-sarki | Mandalina tek başına şarkı söylüyor |

Şarkı söyleme sahneleri bir fotoğraf gönderisinden (DgbIz_WRO9_) üretildi. Fotoğraftaki yazılar Magnific'te temizlendi (`ham/gorsel/`), Kling 2.5 ile 5 saniyelik video yapıldı (`ham/DgbIz_WRO9_-kling.mp4`), sonra arka planı silindi. Toplam yaklaşık 465 kredi.

## Telefona ekleme

**iPhone**
1. `cikti/` klasöründeki `.webp` dosyalarını telefona at (AirDrop ya da WhatsApp'ta kendine "belge" olarak gönder).
2. App Store'dan **Sticker.ly** ya da **Sticker Maker Studio** uygulamasını indir.
3. Yeni paket aç, dosyaları ekle, simge olarak `tray.png` dosyasını seç, sonra "WhatsApp'a ekle"ye bas.

**Android**
1. Dosyaları telefona at.
2. Play Store'dan **Sticker.ly** ya da **Personal Stickers for WhatsApp** uygulamasını indir.
3. Uygulama `.webp` dosyalarını bulur. Paketi seçip "Add to WhatsApp"a bas.

WhatsApp bir pakette en az 3, en çok 30 çıkartma ister. Hareketli paketlere sabit çıkartma karıştırılmaz.

## Yeniden üretim

1. `kaynak/secim.txt` dosyasını düzenle.
2. `kaynak/hazirla.sh` betiğini çalıştır.
3. Magnific'te `ara/toplu-<tip>.mp4` dosyaları (ikili, tek, sarki) için video arka plan silme aracını çalıştır (General Use Heavy, refine açık). Sonuçları `ara/seffaf-<tip>.webm` olarak kaydet. 2 Aralık 2026'da ikili ve tek için yaklaşık 330 kredi tuttu.
4. Şu komutu çalıştır: `~/tools/venv-rembg/bin/python kaynak/uret.py`

Not: Yalnızca `secim.txt` dosyasındaki son iki sütunu (baştan ya da sondan atılacak süre) değiştirdiysen Magnific adımını tekrarlamana gerek yok.
