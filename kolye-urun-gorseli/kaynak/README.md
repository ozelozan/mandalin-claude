# Kolye ürün görseli — beyaz fon

Çalıştır: `python3 kaynak/duzenle.py girdi/kolye-orijinal.webp cikti/kolye-beyaz-fon.jpg 30`

- Fonun ışık haritası çıkarılıp görüntü ona bölünür (flat-field): kağıt saf beyaz, taşlar yalnız ışık düzeltmesi alır.
- Doygunluk/ton ayarı yok. Ölçüm: mavi taşlarda ton farkı ~3°, doygunluk 0,231→0,236, parlaklık +%6; altında ton farkı 0,7°.
- Renksiz gri gölgeler fona sayılıp beyazlatılır; kolye 2000×2000 kareye %12 boşlukla ortalanır.
