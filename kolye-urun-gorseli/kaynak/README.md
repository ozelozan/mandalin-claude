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

## v3 (stüdyo ışığı, yapay zekâ) — ChatGPT görsel düzenleme
v2 görseli + referans (yalnız ışık/sunum için) ChatGPT'ye verildi (Magnific kredisi 33, iş 75 istiyordu).
Komut: kolye birebir aynı kalsın; ışık çadırı ışığı, saf beyaz fon, hafif temas gölgesi, 3:4, kolye genişliğin ~%85'i.
İlk denemede (`cikti/kolye-studyo-v3-ilk-deneme.png`) siyah bölümdeki küçük dalmaçya ara boncuklar altına dönmüş,
mavi taşlar seramik gibi olmuştu; ikinci komutla düzeltildi → `cikti/kolye-studyo-v3.jpg` (1086×1448).
Ölçüm (mavi taşlar): v2 ton 194° / doygunluk 0,24 → v3 ton 196° / doygunluk 0,18 (biraz daha sütlü); parlaklık stüdyo ışığından yükseldi.
