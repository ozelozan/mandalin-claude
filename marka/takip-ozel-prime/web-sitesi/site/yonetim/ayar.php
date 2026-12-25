<?php
// panel-kur.py üretir, elle düzenlenmez.
return json_decode(<<<'AYAR'
{
 "ad": "Takip Prime",
 "icerik": [
  {
   "ad": "İletişim",
   "sekme": "İletişim ve adres",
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
   "sekme": "İletişim ve adres",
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
   "sekme": "İletişim ve adres",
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
  },
  {
   "sekme": "Bursluluk sınavı",
   "ad": "Sınav duyurusu",
   "alanlar": {
    "sinav_acik": {
     "ad": "Bursluluk sınavı sitede yayında",
     "tur": "acik",
     "deger": "1",
     "yardim": "Kapattığınızda manşetteki duyuru ve menüdeki bağlantı kalkar, başvuru formu kapanır. Son sınav günü bitince bunlar kendiliğinden olur."
    },
    "sinav_burs": {
     "ad": "Burs oranı",
     "tur": "metin",
     "zorunlu": true,
     "en": 40,
     "deger": "%100’e varan",
     "yardim": "Yazının devamına “eğitim bursu” eklenir. Örnek: %100’e varan"
    }
   }
  },
  {
   "sekme": "Bursluluk sınavı",
   "ad": "Gün ve seanslar",
   "alanlar": {
    "sinav_gun1": {
     "ad": "1. sınav günü",
     "tur": "tarih",
     "zorunlu": true,
     "deger": "2027-01-09"
    },
    "sinav_gun2": {
     "ad": "2. sınav günü",
     "tur": "tarih",
     "deger": "2027-01-10",
     "yardim": "Sınav tek günse boş bırakın."
    },
    "sinav_gun3": {
     "ad": "3. sınav günü",
     "tur": "tarih",
     "deger": ""
    },
    "sinav_seans": {
     "ad": "Seans saatleri",
     "tur": "saatler",
     "zorunlu": true,
     "deger": "10.00, 14.00, 17.00",
     "yardim": "Virgülle ayırın. Her sınav gününde aynı seanslar yapılır."
    }
   }
  },
  {
   "sekme": "Bursluluk sınavı",
   "ad": "Katılım",
   "alanlar": {
    "sinav_sinif": {
     "ad": "Katılabilecek sınıflar",
     "tur": "coklu",
     "zorunlu": true,
     "secenek": [
      "5. sınıf",
      "6. sınıf",
      "7. sınıf",
      "8. sınıf",
      "9. sınıf",
      "10. sınıf",
      "11. sınıf",
      "12. sınıf"
     ],
     "deger": "9. sınıf, 10. sınıf, 11. sınıf"
    },
    "sinav_kontenjan": {
     "ad": "Bir seansın kontenjanı",
     "tur": "sayi",
     "zorunlu": true,
     "en": 4,
     "deger": "50",
     "yardim": "Dolan seans formda “Dolu” görünür ve seçilemez."
    }
   }
  },
  {
   "sekme": "Duyuru",
   "ad": "Duyuru şeridi",
   "not": "Sitenin en üstünde, her sayfada görünen kısa yazı.",
   "alanlar": {
    "duyuru_acik": {
     "ad": "Duyuru sitede görünsün",
     "tur": "acik",
     "deger": ""
    },
    "duyuru_yazi": {
     "ad": "Duyuru yazısı",
     "tur": "metin",
     "en": 110,
     "kosul": "duyuru_acik",
     "deger": "",
     "yardim": "En fazla 110 karakter. Örnek: 2027-2028 ön kayıtlarımız başladı."
    },
    "duyuru_bag": {
     "ad": "Tıklanınca açılacak sayfa",
     "tur": "secim",
     "bos": "Bağlantı olmasın",
     "secenek": {
      "on-kayit/": "Ön kayıt",
      "bursluluk-sinavi/": "Bursluluk sınavı",
      "iletisim/": "İletişim",
      "blog/": "Blog"
     },
     "deger": ""
    }
   }
  },
  {
   "sekme": "Duyuru",
   "ad": "Yayın tarihleri",
   "not": "Boş bırakırsanız duyuru siz kapatana kadar kalır.",
   "alanlar": {
    "duyuru_bas": {
     "ad": "Başlangıç",
     "tur": "tarih",
     "deger": ""
    },
    "duyuru_bit": {
     "ad": "Son gün",
     "tur": "tarih",
     "sonra": "duyuru_bas",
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
   "donem": "",
   "sinav": true,
   "kontenjan": {
    "alan": "seans"
   },
   "alanlar": {
    "seans": {
     "ad": "Sınav günü ve seansı",
     "tur": "secim",
     "zorunlu": true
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
     "zorunlu": true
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
