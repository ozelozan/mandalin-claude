<?php
// panel-kur.py üretir, elle düzenlenmez.
return json_decode(<<<'AYAR'
{
 "ad": "Takip Prime",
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
