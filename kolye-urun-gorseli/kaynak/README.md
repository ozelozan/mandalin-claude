# Kolye ürün görseli — beyaz fon

Çalıştır: `python3 kaynak/duzenle.py girdi/kolye-orijinal.webp cikti/kolye-beyaz-fon.jpg 30`

- Fonun ışık haritası çıkarılıp görüntü ona bölünür (flat-field): kağıt saf beyaz, taşlar yalnız ışık düzeltmesi alır.
- Doygunluk/ton ayarı yok. Ölçüm: mavi taşlarda ton farkı ~3°, doygunluk 0,231→0,236, parlaklık +%6; altında ton farkı 0,7°.
- Renksiz gri gölgeler fona sayılıp beyazlatılır; kolye 2000×2000 kareye %12 boşlukla ortalanır.

## v2 (geçerli) — Photoshop maskesi
v1 kenarlarda pürüzlü bulundu. v2'de kolye Adobe Photoshop "Remove Background" ile kesildi
(`girdi/kolye-photoshop-maske.png`), ışık/beyaz dengesi yine kağıda göre yapıldı, kenarlar gri fondan arındırıldı,
çok hafif temas gölgesi eklendi.
Çalıştır: `python3 kaynak/birlestir.py girdi/kolye-orijinal.webp girdi/kolye-photoshop-maske.png cikti/kolye-beyaz-fon-v2.jpg`
Ölçüm: mavi taş ton farkı 3,5°, doygunluk 0,327→0,330; altın ton farkı 1,0°. Parlaklık artışı kağıttaki gölgenin giderilmesinden.
