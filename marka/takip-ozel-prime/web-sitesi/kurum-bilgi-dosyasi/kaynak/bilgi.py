# kurumdan istenecekler -> bilgi.html ; pdf-uret.sh PDF yapar
import pathlib
k=pathlib.Path(__file__).resolve().parent
css=(k.parents[1]/'icerik-taslagi/kaynak/icerik.html').read_text().split('<style>')[1].split('</style>')[0].replace('Site yapısı ve içerik taslağı · v1','Site için kurum bilgi dosyası')
B=[('Kurum bilgileri','KVKK metni ve iletişim sayfası için.',[
('Resmî unvan','Vergi levhasındaki tam ad. Şimdilik “Takip Prime” yazıyoruz.'),('Vergi dairesi ve numarası',''),('MERSİS numarası','Varsa.'),('MEB kurum kodu ve ruhsattaki ad','Varsa.'),
('Kullanılacak marka adı','☐ Takip Prime   ☐ Takip Özel Prime'),('Çalışma saatleri','Hafta içi ve hafta sonu.')]),
('İletişim ve sosyal medya','Sitede şu an yazanlar. Yanlış olanı düzeltin.',[
('Telefon','0543 608 57 37'),('Bu numara WhatsApp’ta mı?','☐ Evet   ☐ Hayır, WhatsApp hattı:'),('E-posta','info@takipprime.com. Kim okuyacak?'),('Adres','Yenimahalle Mah. İstanbul Cad. General Kani Elitez Sok. No:1 Kat:5 Ofis:83, Karat Bakırköy'),
('Instagram','instagram.com/takipozelogretim (eski sitedeki hesap). Adı değişecek mi?'),('Facebook','facebook.com/takipozelogretim (eski sitedeki hesap). Adı değişecek mi?')]),
('Sitede onay bekleyen sözler','Doğruysa “evet”, değilse doğrusunu yazın.',[
('“12 yıldır aynı ekip”','Yıl sayısı hâlâ doğru mu?'),('“En fazla 8 öğrenci”','Tüm sınıflar için geçerli mi?'),('Haftalık takip','Hedef, tekrar, deneme, birebir etüt ve koçluk görüşmesi her hafta yapılıyor mu?'),('Veli bilgilendirmesi','Ne sıklıkta ve nasıl yapılıyor?'),('Gece Modu','Sürüyor mu? Hangi gün ve saatlerde?'),('Dereceler','2016: 37 · 2017: 52, 61, 919 · 2018: 30, 97 · 2019: 919 · 2020: 397 · 2021: 818 · 2022: 926, 959'),('2023: 40 öğrenciden 11’i Tıp','Doğru mu?'),('2023–2026 sonuçları','Eklenecek derece ve yerleştirmeler.')]),
('Eğitim kadrosu','Her öğretmen için bir satır. Fotoğraflar 26 Aralık’ta çekilecek.',[(f'{i}. öğretmen','Ad soyad, branş, kurumdaki yılı') for i in range(1,9)]),
('Bursluluk sınavı','9-10 Ocak 2027.',[
('Tarih, seans, kontenjan','10.00, 14.00 ve 17.00. Her seansta 50 öğrenci.'),('Sınıflar','9, 10 ve 11. sınıf. Mezun ya da 12. sınıf var mı?'),('Sınavın içeriği ve süresi','Hangi dersler, kaç soru, kaç dakika?'),('Sonuç ne zaman, nasıl bildirilecek?',''),('Google formundaki ad','“TAKİP PREMIUM” yazıyor, “Takip Prime” olarak düzeltilmeli.')]),
('Başvurular ve izinler','Formlar yönetim paneline bağlanırken gerekecek.',[
('Başvurular kime düşsün?','Ad, telefon ve e-posta.'),('Panele kimler girecek?',''),('Saklama süresi','Taslakta kayda dönüşmeyen başvuru için 1 yıl, kayıtlı öğrenci için sözleşme bitiminden sonra 10 yıl yazıyor. Uygun mu?'),('KVKK metinlerine bakacak hukukçu','Ad ve iletişim.'),('Öğrenci görüntü izinleri','26 Aralık çekiminde görünecek öğrencilerin imzalı izinleri hazır mı?'),('Derecelerde ad ve fotoğraf','Kullanılacaksa öğrencilerin yazılı izni.')]),
('Hesap erişimleri','Şifre yazmayın. Yetkiyi her hesabın kendi ayarından Mandalin Ajans’a tanımlayacaksınız.',[
('Google İşletme profili','Yönetici yetkisi bizde. Ad, adres ve telefonu yenilememize onay veriyor musunuz?   ☐ Evet'),('Meta Business hesabı','Var mı? Sayfa ve reklam hesabı kimin adına?'),('Google Analytics, Google Ads','Mevcut hesap var mı?'),('Eski site yönetimi','Yeni site açılınca eski adresin yönlendirilmesi için.')])]
h='<div class="kap"><div><h1>Web sitesi için<br>kurum bilgi dosyası</h1><p class="g">takipprime.com · 24 Aralık 2026 · Hazırlayan: Mandalin Ajans</p></div><img src="../../icerik-taslagi/kaynak/takip-prime-logo.svg" alt="Takip Prime"></div><p>Siteyi yayına almak için bu bilgilere ihtiyacımız var. Çıktının üstüne yazabilir ya da madde numarasıyla WhatsApp’tan cevaplayabilirsiniz (örnek: “1.1 …”).</p>'
for i,(b,a,L) in enumerate(B,1):
    h+=f'<section><h2>{i}. {b}</h2><p class="g">{a}</p><table><tbody>'+''.join(f'<tr><td class="n">{i}.{j}</td><td class="s"><b>{x}</b>{"<br>"+y if y else ""}</td><td></td></tr>' for j,(x,y) in enumerate(L,1))+'</tbody></table></section>'
h+='<section class="son"><p>Bilgileri veren: ______________________________ &nbsp;&nbsp; Tarih: ____ / ____ / ________</p></section>'
(k/'bilgi.html').write_text(f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Takip Prime – Kurum bilgi dosyası</title><style>{css}section{{margin-top:8mm}}.n{{width:11mm;color:var(--g)}}.s{{width:78mm}}td{{height:11.5mm}}td:last-child{{border-left:1px solid var(--c)}}section>p.g{{break-after:avoid}}</style></head><body>{h}</body></html>')
