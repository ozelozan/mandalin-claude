# Yerli Malı Haftası — Yakacık Final İlkokulu, "Yedi Bölge, Tek Ülke: Türkiye!" (Aralık 2026)

Ham: Ozan'ın Mac'indeki `marka/yakacik-final/Yerli malı haftası - Yakacık Final/` (7 adet 4K iPhone videosu, 14 Ara 2026).
`kaynak/ham-kes.sh` bunları tam uzunlukta 1600×900 / 30 fps olarak `ham/` içine kopyalar.

Çıktı: `cikti/Yakacik-Final-Yerli-Mali-Haftasi-Reels-v1.mp4` (1080×1920, 30 fps, 2:34, −14 LUFS, ~84 MB; GitHub 100 MB
sınırı için en çok 4,8 Mbit/s).

Müzik: Ozan'ın verdiği YouTube derlemesi "Instrumental Turkish Lounge Music – Kanun & Guitar" (61 dk, ~5:34'lük ayrı
parçalar). İlk parçadan 0:00.6'dan başlayan kesintisiz kesit `kaynak/muzik.m4a`; parça geçişi yok, sonu 3 sn fade.
Derleme telifli olabilir, Instagram sesi kısabilir; o durumda Instagram müzik kütüphanesinden parça eklenir.

Ozan'ın isteği: videolar kesilmeden tam kullanılır, yalnız bozuk anlar çıkarılır; yatay video çerçeve içinde, zemin
videoya uyumlu; üstte "Yerli Malı Haftası" ve videoya göre değişen bölge adı; logo görünür.

Düzen: üstte kırmızı "YERLİ MALI HAFTASI" etiketi + bölge adı + kısa satır, ortada beyaz çerçeveli 16:9 panel, zemin aynı
görüntünün bulanık hali, altta "Yedi Bölge, Tek Ülke: Türkiye!" ve logo (amblem renkli, yazı beyaz). Açılışta kırmızı
"YEDİ BÖLGE, TEK ÜLKE: TÜRKİYE!" kartı (ilk kare donuk bekler), her bölge değişiminde kırmızı perde kartı. Son 4,6 sn'de
"Üreten, paylaşan ve değerlerini tanıyan nesiller için…", ardından Yakacık STANDART KAPANIŞ.

Sıra: Ege (6984) > Akdeniz (6983) > Güneydoğu Anadolu (6987) > İç Anadolu (6988) > Karadeniz (6985) > Marmara (6989) >
Marmara/İstanbul (6990). Doğu Anadolu standının videosu gelmedi.

Çıkarılan bozuk anlar (savrulma / yere dönen kamera, toplam ~5,7 sn): 6983 15,0–15,95; 6985 0,95–1,55 ve 19,55–20,15;
6988 1,0–2,05; 6989 5,3–6,05 ve 17,05–18,8. Liste `kaynak/build.py` içindeki VIDEO tablosunda.

Düzeltme: metin, sıra, çıkarılan aralıklar `kaynak/build.py` başındaki VIDEO tablosunda. `python3 kaynak/build.py` yeniden
üretir; `--kare 3,50` ile tek kare önizleme.

Reels kapağı: `cikti/Yakacik-Final-Yerli-Mali-Haftasi-Reels-Kapak.jpg` (1080×1920), `python3 kaynak/kapak.py` ile üretilir.
Kırmızı zemin, "YERLİ MALI HAFTASI" etiketi, "YEDİ BÖLGE, TEK ÜLKE: TÜRKİYE!", 6 bölgeden birer kare (4K kaynaktan,
`ham/kapak-kareleri/`), logo. Tümü profil ızgarasının gösterdiği ortadaki 3:4 alanda (y 240–1680), boşluklar eşit.

## v2 (18 Ara 2026)

`cikti/Yakacik-Final-Yerli-Mali-Haftasi-Reels-v2.mp4` (2:49, −13,6 LUFS, 93 MB). v1 aynı yerde duruyor.
- Başa Doğu Anadolu (IMG_6976, dikey çekim, 15,8 sn) eklendi: panelsiz tam ekran, üstte aynı etiket + "DOĞU ANADOLU
  BÖLGESİ", altta slogan ve logo; ardından Ege'ye geçerken yatay çerçeveli düzene çözülür. Böylece 7 bölge tamam.
  `ham/IMG_6976.mp4` 1080×1920 (`ham-kes.sh`), build.py'de `DIKEY` kümesi.
- Müzik daha hareketli: "Turkish Instrumental Music – 3 Minutes of Happy Turkish Dance Music | No Vocals"
  (YouTube 0pVkOzK1lmY, ~122 BPM, 2:54) → `kaynak/muzik.m4a`, baştan tek parça, sonu 3 sn fade.
  v1'in kanun-gitar müziği `kaynak/muzik-v1-kanun-gitar.m4a`.
- Diğer adaylar (Ozan'a 30 sn örnek gönderildi): "Festive Saz Dance – Upbeat Turkish Folk Instrumental"
  (YouTube m293shtdDWc, ~120 BPM) ve "Happy Turkish Instrumental Music – Darbuka & Bağlama" (YouTube HnT5BmUd3wI).
  Müzik değişecekse dosyayı `kaynak/muzik.m4a` yapıp `python3 kaynak/build.py` yeterli.
