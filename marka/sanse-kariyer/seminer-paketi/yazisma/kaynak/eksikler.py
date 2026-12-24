"""SANSE'ye iletilecek 'eksikler ve dikkat edilecekler' Word dosyası (python-docx)."""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
K = os.path.dirname(os.path.abspath(__file__))
LAC, MAVI = RGBColor(0x0E, 0x2D, 0x5C), RGBColor(0x05, 0x56, 0xA3)
d = Document()
s = d.sections[0]
s.page_width, s.page_height = Cm(21), Cm(29.7)
s.left_margin = s.right_margin = Cm(2); s.top_margin = Cm(1.8); s.bottom_margin = Cm(1.6)
def stil(ad, pt, renk=None, kalin=None, once=0, sonra=0):
    st = d.styles[ad]; st.font.name = "Arial"; st.font.size = Pt(pt)
    rf = st.element.get_or_add_rPr().get_or_add_rFonts()
    for a in list(rf.attrib):
        if "heme" in a: del rf.attrib[a]
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), "Arial")
    if renk is not None: st.font.color.rgb = renk
    if kalin is not None: st.font.bold = kalin
    st.paragraph_format.space_before, st.paragraph_format.space_after = Pt(once), Pt(sonra)
stil("Normal", 10, sonra=5); d.styles["Normal"].paragraph_format.line_spacing = 1.12
stil("Title", 19, LAC, True, 4, 6); stil("Heading 1", 13, MAVI, True, 13, 5); stil("List Bullet", 10, sonra=4)
b = d.styles["Title"].element.pPr.find(qn("w:pBdr"))
if b is not None: d.styles["Title"].element.pPr.remove(b)

def yaz(p, m):  # **kalın**
    for i, t in enumerate(m.split("**")):
        if t: p.add_run(t).bold = bool(i % 2) or None
    return p
def zemin(h, renk):
    e = OxmlElement("w:shd"); e.set(qn("w:val"), "clear"); e.set(qn("w:color"), "auto"); e.set(qn("w:fill"), renk); h._tc.get_or_add_tcPr().append(e)
def tablo(bas, satirlar, en):
    t = d.add_table(rows=1, cols=len(bas)); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    br = t._tbl.tblPr; k = OxmlElement("w:tblBorders")
    for y in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:" + y); [e.set(qn("w:" + a), v) for a, v in (("val", "single"), ("sz", "4"), ("color", "C9D5E4"))]; k.append(e)
    m = OxmlElement("w:tblCellMar")
    for y, v in (("top", 70), ("left", 100), ("bottom", 70), ("right", 100)):
        e = OxmlElement("w:" + y); e.set(qn("w:w"), str(v)); e.set(qn("w:type"), "dxa"); m.append(e)
    lay = br.find(qn("w:tblLayout")); lay.addprevious(k); lay.addnext(m)
    for i, b in enumerate(bas):
        h = t.rows[0].cells[i]; zemin(h, "0E2D5C"); r = h.paragraphs[0].add_run(b); r.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
    e = OxmlElement("w:tblHeader"); t.rows[0]._tr.get_or_add_trPr().append(e)
    for sat in satirlar:
        row = t.add_row(); c = OxmlElement("w:cantSplit"); row._tr.get_or_add_trPr().append(c)
        for i, m_ in enumerate(sat): yaz(row.cells[i].paragraphs[0], m_)
    for row in t.rows:
        for i, w in enumerate(en):
            row.cells[i].width = Cm(w); row.cells[i].paragraphs[0].paragraph_format.space_after = Pt(0)
    for i, w in enumerate(en): t.columns[i].width = Cm(w)

d.add_paragraph().add_run().add_picture(os.path.join(K, "../../ortak/sanse-logo.png"), width=Cm(2.3))
d.add_paragraph("Seminer sunumu: eksikler ve dikkat edilecekler", style="Title")
yaz(d.add_paragraph(), "Melisa Hanım merhaba,")
yaz(d.add_paragraph(), "Revizyon notlarınızı inceledik, elinize sağlık. Sunumu, siz tıkladıkça ilerleyen yeni akışa göre düzenleyeceğiz. "
    "Başlamadan önce sizden birkaç dosya ve karar rica ediyoruz. Yanıtlarınızı tablolardaki boş sütuna yazabilirsiniz.")

d.add_heading("1. Sizden beklediklerimiz", 1)
tablo(["Eksik", "Ayrıntı", "Yanıtınız"], [
    ["**Fotoğrafınız**\n3. slayt", "Göndereceğinizi belirttiğiniz yeni fotoğraf. Mümkünse orijinal, yüksek çözünürlüklü dosya. WhatsApp yerine e-posta veya bağlantıyla iletirseniz kalitesi düşmez.", ""],
    ["**Ön görüşme formu bağlantısı**\n24. slayt ve broşür", "QR kod şu an sansekariyer.com/tr adresine gidiyor. Yanında “Ücretsiz ön görüşme” yazdığı için doğrudan forma açılması daha doğru olur.", ""],
    ["**İlk seminer**\n1. slayt", "Okulun adı, seminer tarihi, sınıf düzeyleri ve size ayrılan süre.", ""],
    ["**Broşür baskısı**", "Baskı adedi ve çalışılacak matbaa. Taşma payı, renk ve kat yönünü matbaayla netleştireceğiz.", ""],
], [4.2, 8.3, 4.5])

d.add_heading("2. Kararınızı rica ettiklerimiz", 1)
tablo(["Soru", "Önerimiz", "Yanıtınız"], [
    ["**Slayt başlıkları.** 4, 5, 6, 9 ve 10. slaytların başlıkları “Ekrana gelecek metin” sütununda yok. Ekranda kalsın mı?", "Kaldıralım. Ekranda yalnızca konuştuğunuz soru kalsın.", ""],
    ["**Milano.** 20. slayttaki İstanbul–Milano örneği için Milano, haritadaki 16 üniversite arasında yer almıyor. Bu şekilde kalsın mı?", "Yalnızca örnek olarak kalsın, harita ve numaralar değişmesin. Haritayla eşleşsin isterseniz Bologna kullanabiliriz.", ""],
    ["**Konuşma notları.** Sunumdaki notlar ilk metne göre yazılmıştı. Yeni akış için metin iletecek misiniz?", "Sayfa başındaki açıklamalarınızı ve tıklama sırasını notlara biz ekleyelim, siz üzerinden geçin.", ""],
    ["**Kampüs filmi.** Video notlarınıza göre hazırlanan güncel sürüm (v4) sunuma eklensin mi?", "Onayınızdan sonra v4’ü yerleştirelim. MP4 dosyasını da ayrıca iletelim.", ""],
    ["**Broşürde yazı alanı.** 18. slayt “haritanın yanına yaz” diyor, ancak taslakta harita yüzünde yazı alanı yok.", "Harita yüzüne kısa bir yazı satırı ekleyelim.", ""],
    ["**Broşürdeki ilk adım.** 23. slayttaki “Bu hafta … günü … yapacağım.” cümlesi arka kapaktaki satırlardan farklı.", "Arka kapağa aynı cümleyi koyalım. Öğrenci ekranda gördüğünü kâğıdında da bulsun.", ""],
], [6.6, 6.2, 4.2])

d.add_heading("3. Dikkat edilmesi gerekenler", 1)
for m in [
    "**Süre.** Yeni akışta yaklaşık 120 tıklama var. Öğrenci cevapları da eklenince sunum uzayabilir. Örneği aldığınızda bir kez süre tutarak denemenizi öneririz. Zaman azsa 11–14. slaytlar gizlenebilir.",
    "**Yazı tipleri.** Harf aralıklarındaki farkın bir nedeni, Montserrat ve Open Sans’ın dosyaya gömülü olmaması olabilir. Yeni sürümde fontları gömmeyi deneyeceğiz, font dosyalarını da ayrıca göndereceğiz. Etiketlerdeki harf aralığını “Normal” yapacağız.",
    "**Filmin açılması.** Film dosyanın içinde, ancak slaytta tek tıkla oynatma ayarı eksik. Bunu düzelteceğiz. Sunumun sizin bilgisayarınızda, internet kapalıyken de denenmesi gerekiyor.",
    "**Dosya boyutu.** Film eklenince sunum yaklaşık 90 MB oluyor. E-posta ekine sığmayabilir, indirme bağlantısıyla ileteceğiz. Seminerde dosyayı bilgisayara kaydedip oradan açın.",
    "**Fotoğraflar.** Yeni akış için yaklaşık 25–30 yeni kare gerekiyor. Lisanslı stok fotoğraflardan seçeceğiz. Elinizde kullanım izni alınmış gerçek görüşme veya öğrenci fotoğrafı varsa öncelikle onları kullanmak isteriz.",
    "**Örnek belgeler.** 9 ve 22. slaytlardaki ders planı, iş ilanı, bölüm listesi ve takvimi örnek olarak biz hazırlayacağız. Gerçek kişi veya kurum bilgisi yer almayacak. İçeriklerini sizin kontrol etmenizi rica ederiz.",
]: yaz(d.add_paragraph(style="List Bullet"), m)

d.add_heading("4. Nasıl ilerleyelim?", 1)
for i, m in enumerate([
    "Önce 1–4. slaytları yeni akışla, 17. slaytı da çalışan filmle örnek olarak göndeririz.",
    "Siz kendi bilgisayarınızda sunum modunda yazıları, geçişleri ve filmi denersiniz.",
    "Onayınızdan sonra kalan slaytları tamamlar, broşürü yeni metinlerle eşleştiririz.",
], 1): yaz(d.add_paragraph(), f"**{i}.** {m}")
yaz(d.add_paragraph(), "İlk örneğe başlamak için fotoğrafınız, başlık kararı ve film onayı yeterli. Diğer yanıtlar sonradan gelebilir.")
yaz(d.add_paragraph(), "Teşekkür ederiz.\n**MandalinAjans**")
d.core_properties.author = "MandalinAjans"; d.core_properties.title = "SANSE seminer sunumu: eksikler ve dikkat edilecekler"
d.save(os.path.join(K, "../SANSE seminer - eksikler ve dikkat edilecekler.docx"))
