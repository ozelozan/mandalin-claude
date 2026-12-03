# Her elimiz bir iz — Çengelköy Final Okulları (Aralık 2026)

TOGEMDER Özel Eğitim Anaokulu ziyareti; grup fotoğrafı + el izi ağacı panosu tek Instagram hikâyesinde (1080×1920).

- Çıktı: `png/hikaye.png` (ve `png/hikaye.jpg`)
- Metin: "Her elimiz bir iz" / "her izimiz ayrı bir güzellik"; altta renkli Çengelköy Final logosu (`gorseller/logo.png`, kurum_logolar/çengelköy logo.png).
- Öğrenci yüzleri gülen yüz / çiçek çıkartmasıyla kapalı (32 yüz); öğretmenler açık. `kaynak/yuz.py` (YuNet tespit) → `kaynak/yuz-kapat.py`.
- Panodaki logo Magnific retouch (precise, maske) ile kraft kağıt dokusuna çevrildi: `kaynak/el-izi-agac-temiz-ai.png`. `kaynak/logo-temizle.py` OpenCV denemesi (bulanık kaldı, kullanılmadı) ve maskeyi üretir.
- PNG almak: `sh kaynak/png-al.sh`
