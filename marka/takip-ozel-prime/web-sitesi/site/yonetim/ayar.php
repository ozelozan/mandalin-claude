<?php
// panel-kur.py üretir, elle düzenlenmez.
return json_decode(<<<'AYAR'
{
 "ad": "Takip Prime",
 "icerik": [
  {
   "ad": "İletişim",
   "alanlar": {
    "telefon": {
     "ad": "Telefon",
     "tur": "telefon",
     "zorunlu": true,
     "deger": "5436085737",
     "yardim": "Üst çubukta, iletişim sayfasında ve Ara düğmelerinde görünür."
    },
    "whatsapp": {
     "ad": "WhatsApp numarası",
     "tur": "telefon",
     "deger": "5436085737",
     "yardim": "Boş bırakırsanız WhatsApp düğmeleri siteden kalkar."
    },
    "eposta": {
     "ad": "E-posta",
     "tur": "eposta",
     "zorunlu": true,
     "deger": "info@takipprime.com"
    },
    "saat": {
     "ad": "Çalışma saatleri",
     "tur": "metin",
     "deger": "",
     "yardim": "Örnek: Her gün 09.00-20.00. Boş bırakırsanız sitede görünmez."
    }
   }
  },
  {
   "ad": "Adres",
   "alanlar": {
    "bina": {
     "ad": "Bina adı",
     "tur": "metin",
     "zorunlu": true,
     "deger": "Karat Bakırköy"
    },
    "adres1": {
     "ad": "Mahalle ve cadde",
     "tur": "metin",
     "zorunlu": true,
     "deger": "Yenimahalle Mah. İstanbul Cad."
    },
    "adres2": {
     "ad": "Sokak, numara, kat",
     "tur": "metin",
     "zorunlu": true,
     "deger": "General Kani Elitez Sok. No:1 Kat:5 Ofis:83"
    },
    "posta": {
     "ad": "Posta kodu",
     "tur": "metin",
     "zorunlu": true,
     "deger": "34142",
     "desen": "/^\\d{5}$/",
     "hata": "Posta kodu 5 rakam olmalı."
    },
    "harita": {
     "ad": "Haritada aranacak adres",
     "tur": "metin",
     "zorunlu": true,
     "deger": "Karat Bakırköy, General Kani Elitez Sokak No:1, Bakırköy",
     "yardim": "Google Haritalar bu metni arar. Adres değişirse bunu da değiştirin."
    },
    "gelis": {
     "ad": "Nasıl gelinir?",
     "tur": "uzun",
     "deger": "Bize en yakın istasyon Yenimahalle Marmaray. Karat Bakırköy binasına geldiğinizde 5. kata çıkmanız yeterli.",
     "yardim": "İletişim sayfasında görünür."
    }
   }
  },
  {
   "ad": "Sosyal medya",
   "not": "Kullanıcı adını ya da hesabın bağlantısını yazın. Boş bıraktığınız hesap sitede görünmez.",
   "alanlar": {
    "instagram": {
     "ad": "Instagram",
     "tur": "baglanti",
     "site": "instagram.com",
     "kalip": "https://www.instagram.com/%s/",
     "deger": "https://www.instagram.com/takipozelogretim/"
    },
    "facebook": {
     "ad": "Facebook",
     "tur": "baglanti",
     "site": "facebook.com",
     "kalip": "https://www.facebook.com/%s",
     "deger": "https://www.facebook.com/takipozelogretim"
    },
    "youtube": {
     "ad": "YouTube",
     "tur": "baglanti",
     "site": "youtube.com",
     "kalip": "https://www.youtube.com/@%s",
     "deger": ""
    },
    "tiktok": {
     "ad": "TikTok",
     "tur": "baglanti",
     "site": "tiktok.com",
     "kalip": "https://www.tiktok.com/@%s",
     "deger": ""
    },
    "linkedin": {
     "ad": "LinkedIn",
     "tur": "baglanti",
     "site": "linkedin.com",
     "kalip": "https://www.linkedin.com/company/%s/",
     "deger": ""
    }
   }
  }
 ],
 "renk": [
  "#152E4C",
  "#F3C94F"
 ],
 "veri": "/home/ajansman/takip-veri",
 "kvkk": "taslak 2026-12-25",
 "formlar": {
  "bursluluk": {
   "ad": "Bursluluk",
   "donem": "2027",
   "bitis": "2027-01-09T10:00:00+03:00",
   "kontenjan": {
    "alan": "seans",
    "sayi": 50
   },
   "alanlar": {
    "seans": {
     "ad": "Sınav günü ve seansı",
     "tur": "secim",
     "zorunlu": true,
     "secenek": [
      "9 Ocak Cumartesi, 10.00",
      "9 Ocak Cumartesi, 14.00",
      "9 Ocak Cumartesi, 17.00",
      "10 Ocak Pazar, 10.00",
      "10 Ocak Pazar, 14.00",
      "10 Ocak Pazar, 17.00"
     ]
    },
    "ogrenci": {
     "ad": "Öğrenci adı soyadı",
     "tur": "ad",
     "zorunlu": true
    },
    "veli": {
     "ad": "Veli adı soyadı",
     "tur": "ad",
     "zorunlu": true
    },
    "telefon": {
     "ad": "Veli telefonu",
     "tur": "telefon",
     "zorunlu": true
    },
    "sinif": {
     "ad": "Sınıf",
     "tur": "secim",
     "zorunlu": true,
     "secenek": [
      "9. sınıf",
      "10. sınıf",
      "11. sınıf"
     ]
    },
    "okul": {
     "ad": "Okulu",
     "tur": "metin",
     "zorunlu": true
    }
   }
  },
  "on-kayit": {
   "ad": "Ön kayıt",
   "donem": "",
   "alanlar": {
    "ogrenci": {
     "ad": "Öğrenci adı soyadı",
     "tur": "ad",
     "zorunlu": true
    },
    "veli": {
     "ad": "Veli adı soyadı",
     "tur": "ad",
     "zorunlu": false
    },
    "telefon": {
     "ad": "Veli telefonu",
     "tur": "telefon",
     "zorunlu": true
    },
    "sinif": {
     "ad": "Sınıf",
     "tur": "secim",
     "zorunlu": true,
     "secenek": [
      "9. sınıf",
      "10. sınıf",
      "11. sınıf",
      "12. sınıf",
      "Mezun"
     ]
    },
    "hizmet": {
     "ad": "İlgilendiği hizmet",
     "tur": "secim",
     "zorunlu": true,
     "secenek": [
      "Kararsızım",
      "Koçluk",
      "Özel ders",
      "8 kişilik sınıf"
     ]
    },
    "mesaj": {
     "ad": "Eklemek istedikleri",
     "tur": "uzun",
     "zorunlu": false
    }
   }
  }
 }
}
AYAR, true, 512, JSON_THROW_ON_ERROR);
