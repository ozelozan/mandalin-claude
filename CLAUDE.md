# Çalışma kuralları

- Bu depo (`mandalin-claude`) kullanıcının ana çalışma klasörüdür. Tüm işler burada yapılır ve saklanır.
- Her iş kendi klasöründe tutulur (ör. `omer-asaf/`). Depo köküne dağınık dosya bırakılmaz.
- Teslim edilen dosyalar, onları üreten betikler ve kullanılan girdiler (görsel, video vb.) aynı iş klasöründe durur; üretim betikleri `<iş-klasörü>/kaynak/` altına konur.
- Geçici (scratchpad / /tmp) klasörler yalnızca ara işlem içindir; kalıcı her şey bu depoya kopyalanır, commit edilir ve push edilir.
- **Her iş bitince değişiklikler `main` dalına birleştirilir ve push edilir.** Kullanıcı bunu 23 Kasım 2026'da açıkça onayladı. Oturum yan dalda (`claude/...`) çalışsa bile iş sonunda `main`'e merge edilir; kullanıcının Mac'i (`~/Mini_MAN/mandalin-claude`) yalnızca `main`'i çeker, yan dalda kalan iş görünmez.
- `node_modules/`, dönüştürme sırasında oluşan PDF/JPG önizlemeleri gibi yeniden üretilebilir dosyalar commit edilmez.

## İşler

- `gunluk-ozet/` — günlük takvim özetleri.
- `cam-kumlama-dalga-desen/` — 120 cm cam kumlama dalga deseni (yatayda kesintisiz vektör).
- `omer-asaf/` — RKR207 Eğitsel Oyunlar ödevi (PowerPoint sunumu, Word belgesi, ana oyun videosu). `omer-asaf/sporda-fair-play-final/` — Sporda Fair Play 2. sınıf final ezber notu (56 konu + son gece tablosu), `kaynak/final-ezber.html` + `pdf-uret.sh`. `omer-asaf/iletisim-becerileri-final/` — İletişim Becerileri final çalışma dosyası (15 sunumdan; vize sonrası yeni konular ayrıntılı + vize tekrarı + soru bankası), `kaynak/final-calisma.html` + `pdf-uret.sh`.
- `portre-duzenleme/` — beyaz ceketli kadın portresi: omuz tamamlama, ortalama, renk ayarı (post için).
- `lakeside-site-davasi/` — Lakeside Garden 11.07.2026 genel kurul davası (2026/772) değerlendirmesi ve site grubuna bilgilendirme mesajı.
- `terapotik-rekreasyon-alzheimer/` — Terapötik Rekreasyon dersi, Yaşlılarda Alzheimer örnek çalışma: uzun sunum (24 s., sonda “Topla Atasözü” oyunu), kısa sunum (13 s.) ve anlatım metni PDF; kaynak HTML + pdf-uret.sh.
- `fatma-kahve-fali/` — Fatma Hanım (51) kahve falı yorumu: metin + yaşlı bilge kadın/erkek seslendirme (Magnific TTS), `ses/` altında m4a.
- `yakacik-final-video/` — Yakacık Final Okulları, kurucu Ertuğ Ertaş röportaj videosu (sosyal medya, 1080×1920): sondaki teşekkür kesildi, ses temizlendi/dengelendi, zeminsiz beyaz yazılı logo (efektsiz), üstte sabit isim bandı, renkli altyazı, beyaz logolu kapanış; `kaynak/uret.py`.
- `kolye-urun-gorseli/` — boncuklu kolye ürün fotoğrafı: düz beyaz fon, ışık/beyaz dengesi, taş renkleri korunarak (flat-field), 2000×2000. v1 (`kaynak/duzenle.py`, eşikle kesim) pürüzlü bulundu; geçerli sürüm v2: Photoshop (Adobe) fon silme maskesi + kağıda göre ışık/beyaz dengesi, `kaynak/birlestir.py`. v3: ChatGPT ile stüdyo ışığı, 3:4 (`cikti/kolye-studyo-v3.jpg`).
- `marka/yakacik-final/fikirler-yaristi-2026/` — İngilizce münazara (Debate Contest) dikey Reels v1, `kaynak/build.py`; `marka/yakacik-final/standart-kapanis/` — Yakacık Final'in tüm videolarında kullanılan standart logo kapanışı. `marka/yakacik-final/yerli-mali-haftasi-2026/` — Yerli Malı Haftası (Yedi Bölge, Tek Ülke) tam videolu çerçeveli Reels; v2: başta dikey Doğu Anadolu, hareketli "Happy Turkish Dance" müziği; Reels kapağı, `kaynak/build.py`.
- `marka/GOP Fen Bilimleri/sosyal-medya-seri-1-aralik-2026/` — bursluluk öncesi 4 post (Maarif Deneme Kulübü, 5-6-7 kayıt, 1,5 yıllık kurs, 2028 LGS), hardal-krem-kömür sırası, `kaynak/build.js`.
- `marka/GOP Fen Bilimleri/bursluluk-2027-ocak/brosur-a5/` — bursluluk A5 önlü arkalı broşür (2 mm taşma), arka yüzde şube fotoğrafları + online başvuru karekodu, `kaynak/brosur.js`.
- `marka/GOP Fen Bilimleri/bursluluk-2027-ocak/odul-postu/` — bursluluk ödül postu (kulaklık / karaoke hediye), ChatGPT zemin hardal-krem-kömür seçenekleri + vektör logo bandı, `kaynak/zemin.py` + `kaynak/build.js`.
- `marka/yds academy/bursluluk-2027-ocak/brosur-a5/` — YDS Academy Gaziosmanpaşa bursluluk A5 broşürü, GOP broşürüyle aynı düzen (sarı-siyah); ön yüz Ozan'ın görselinden `kaynak/on_a5.py`, arka `kaynak/brosur.js`.
- `marka/GOP Fen Bilimleri/maarif-premium-lig-brosur-a5/` — Maarif Deneme Kulübü (ön, posttan A5 uyarlama `kaynak/on.js`) + LGS Premium Lig (arka, Ozan'ın AI dosyası vektör, `kaynak/brosur.py`) A5 broşür, 2 mm taşma.
- `marka/GOP Fen Bilimleri/karton-dosya/` — cepli karton dosya dış yüz baskısı (örnek şablonun bıçağı birebir, 463×395 mm, vektör), Instagram karekodlu, `kaynak/karton.js`.
- `marka/GOP Fen Bilimleri/kup-blok/` — küp blok dış kutu (80 mm küp, örnek bıçak birebir) + 85×85 bloknot sayfası, karton dosyayla aynı içerik, Instagram karekodlu, vektör; `kaynak/kup.js`.
- `marka/cengelkoy-final/siir-dinletisi-2026/` — Çengelköy Final Şiir Dinletisi (17 Aralık 2026) dikey Reels v1 (80 sn): başlık + afiş + portre sergisi + okuyucular, iki ses anı, alt ortada beyaz yazılı logo, siyah logo kapanışı; YouTube "First Love" piyano müziği; `kaynak/build.py`. v2 (58 sn): 5 iyi okuyucunun kendi sesi + altyazı (Whisper `kaynak/transkript.py` → `transkript.json`), alçak "duygusal şiir fon müziği"; `kaynak/build_v2.py`. v3 (84 sn): v2 + kalan 16 öğrenci müzikli ara bölümlerde, ses↔montaj geçişleri 0,8 sn; `kaynak/build_v3.py`. Ham klipler ve çıktı Mini_MAN'daki "Şiir Dinletisi - Çengelköy Final 2026/" klasöründe (git dışı).
- `marka/cengelkoy-final/Yerli Malı Haftası - Çengelköy Final/` — Yerli Malı Haftası 3 karelik hikâye (1080×1920): "Yerli Malı, Yurdun Malı" kapak, yöresel lezzetler, kapanış; lacivert-kırmızı bayrak şeritli, altta logo; `kaynak/hikaye-N.html` + `png-al.sh`.
- `marka/sanse-kariyer/seo-teklif-2026-12/` — SANSE SEO hizmet teklifi, fiyatsız tek sayfa A4 PNG (kurum içi; iletişim bilgisi yok): Standart SEO Paketi şeridi (6 ay, ayda 4 içerik 2 TR + 2 EN, aylık rapor), 6 ay hedefleri, 6 çalışma alanı, yol haritası; SANSE lacivert-mavi-yeşil, Inter; `kaynak/teklif.html` + `png-al.sh`.
- `marka/sanse-kariyer/seminer-paketi/` — SANSE "Dünya senin elinde" okul semineri paketi (Word notlarından): 24 slaytlık 16:9 sunum PPTX+PDF (tıklamalı animasyon, konuşmacı notu, 16 iğneli dünya + Avrupa haritası), `sunum/kaynak/uret.js`; ortak harita/üniversite verisi `ortak/` (video ve broşür de bunu kullanacak). Portre ve QR geçici.
- `marka/takip-ozel-prime/teklif-2026-12/` — Takip Özel Prime (eski adı Takip Özel Öğretim Kursu) 2 aylık ajans hizmet teklifi, A4 PNG: aylık paket 20.000 TL, logo 5.000, web 30.000, domain+sunucu+SSL 14.700/yıl (web ve sunucu site yayına alındıktan sonra tahsil, yeşille vurgulu); `kaynak/teklif.html` + `png-al.sh`.
