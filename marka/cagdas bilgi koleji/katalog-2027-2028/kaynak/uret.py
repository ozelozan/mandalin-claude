# Katalog metni (tasarımcıya giden Word). Kullanım: python uret.py   (python-docx gerekir)
import json,os,re
from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.enum.text import WD_COLOR_INDEX,WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
B=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.dirname(B)
D={k.replace(' - ÇBK',''):v for k,v in json.load(open(B+'/ders-saatleri.json')).items()}
LAC,KIR=RGBColor(0x1F,0x2A,0x6B),RGBColor(0xC8,0x1E,0x26)

def shade(c,h):
    s=OxmlElement('w:shd'); s.set(qn('w:val'),'clear'); s.set(qn('w:color'),'auto'); s.set(qn('w:fill'),h); c._tc.get_or_add_tcPr().append(s)
def rich(p,t,size=None,color=None,bold=False):
    for part in re.split(r'(\*\*.+?\*\*|\[\[.+?\]\])',t):
        if not part: continue
        y=part.startswith('[['); b=part.startswith('**')
        r=p.add_run(part[2:-2] if y or b else part); r.bold=bold or b
        if y: r.font.highlight_color=WD_COLOR_INDEX.YELLOW
        if size: r.font.size=Pt(size)
        if color is not None: r.font.color.rgb=color
    return p
def new():
    d=Document(); s=d.sections[0]
    s.page_width,s.page_height=Cm(21),Cm(29.7)
    s.left_margin=s.right_margin=Cm(2); s.top_margin=s.bottom_margin=Cm(1.7)
    st=d.styles['Normal']; st.font.name='Arial'; st.font.size=Pt(10.5)
    st.element.rPr.rFonts.set(qn('w:eastAsia'),'Arial'); st.paragraph_format.space_after=Pt(6); st.paragraph_format.line_spacing=1.12
    lang=OxmlElement('w:lang'); lang.set(qn('w:val'),'tr-TR'); st.element.rPr.append(lang)
    for n,sz,c,bf,af in (('Title',24,LAC,0,4),('Heading 1',20,LAC,0,3),('Heading 2',12.5,KIR,8,3)):
        h=d.styles[n]; h.font.name='Arial'; h.font.size=Pt(sz); h.font.bold=True; h.font.color.rgb=c
        f=h.element.rPr.rFonts
        for a in list(f.attrib): del f.attrib[a]
        for a in ('ascii','hAnsi','cs','eastAsia'): f.set(qn('w:'+a),'Arial')
        h.paragraph_format.space_before=Pt(bf); h.paragraph_format.space_after=Pt(af); h.paragraph_format.keep_with_next=True
    b=d.styles['Title'].element.pPr.find(qn('w:pBdr'))
    if b is not None: d.styles['Title'].element.pPr.remove(b)
    p=s.footer.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=p.add_run('Sayfa '); r.font.size=Pt(8.5)
    r=p.add_run(); r.font.size=Pt(8.5)
    for t,x in (('begin',None),(None,'PAGE'),('end',None)):
        if t: e=OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'),t)
        else: e=OxmlElement('w:instrText'); e.text=x
        r._r.append(e)
    return d
def table(d,rows,w,head='1F2A6B',size=9.5,left=1,lastbold=False):
    t=d.add_table(rows=len(rows),cols=len(rows[0])); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    b=OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
        x=OxmlElement('w:'+e); [x.set(qn('w:'+k),v) for k,v in (('val','single'),('sz','4'),('space','0'),('color','C9CDE0'))]; b.append(x)
    t._tbl.tblPr.append(b)
    for j,cm in enumerate(w): t.columns[j].width=Cm(cm)
    for i,row in enumerate(rows):
        tr=t.rows[i]._tr.get_or_add_trPr(); e=OxmlElement('w:cantSplit'); tr.append(e)
        if i==0: tr.append(OxmlElement('w:tblHeader'))
        for j,v in enumerate(row):
            c=t.cell(i,j); c.width=Cm(w[j]); p=c.paragraphs[0]; p.paragraph_format.space_after=Pt(2); p.paragraph_format.space_before=Pt(2)
            last=lastbold and i==len(rows)-1
            rich(p,str(v),size,RGBColor(255,255,255) if i==0 else None,bold=i==0 or last)
            if j>=left: p.alignment=WD_ALIGN_PARAGRAPH.CENTER
            if i==0: shade(c,head)
            elif last: shade(c,'E9EBF5')
    q=d.add_paragraph(); q.paragraph_format.space_after=Pt(0); q.paragraph_format.line_spacing=Pt(5); q.add_run(' ').font.size=Pt(3)
def bullets(d,L):
    for x in L:
        p=d.add_paragraph(style='List Bullet'); p.paragraph_format.space_after=Pt(3); rich(p,x)
def h2(d,t): d.add_heading(t,2)
def para(d,t,**k): return rich(d.add_paragraph(),t,**k)

def rng(v): 
    a,b=min(v),max(v); return str(a) if a==b else f'{a}–{b}'
def ders_tablo(d,grades,cats,w,heads=None):
    rows=[['Ders grubu']+(heads or grades)+['Aylık']]; used={g:set() for g in grades}
    for name,keys in cats:
        v=[]
        for g in grades:
            m=[(a,h) for a,h in D[g] if any(re.match(k,a) for k in keys)]
            for a,_ in m: assert a not in used[g],(g,a); used[g].add(a)
            v.append(sum(h for _,h in m))
        rows.append([name]+[x or '–' for x in v]+[rng([x*4 for x in v if x])])
    for g in grades: assert used[g]=={a for a,_ in D[g]},(g,{a for a,_ in D[g]}-used[g])
    tot=[sum(h for _,h in D[g]) for g in grades]; assert set(tot)=={40}
    rows.append(['Toplam ders saati']+tot+['160'])
    table(d,rows,w,lastbold=True)

def kademe(d,ad,yas,baslik,spot,metin,rakam,tablo,one,kisa,not_=None):
    d.add_page_break()
    para(d,yas,size=10,color=KIR,bold=True).paragraph_format.space_after=Pt(0)
    d.add_heading(ad,1)
    para(d,baslik,size=15,color=LAC,bold=True).paragraph_format.space_after=Pt(2)
    para(d,spot,size=11.5,color=KIR)
    h2(d,'Tanıtım metni')
    for m in metin: para(d,m)
    h2(d,'Büyük yazılacak rakamlar')
    table(d,[[a for a,_ in rakam],[b for _,b in rakam]],[17/len(rakam)]*len(rakam),head='C81E26',left=0,size=10)
    h2(d,'Haftalık ders saatleri')
    tablo()
    if not_: para(d,not_,size=9)
    h2(d,'Öne çıkanlar')
    bullets(d,one)
    h2(d,'Dar alan için tek cümle')
    para(d,kisa)

ING=['MAİN COURSE','SKİLLS','İNGİLİZCE','SEÇMELİ İNG']
SANAT=['DRAMA','YARATICI DRAMA','GÖRSEL','DANS','MÜZİK']
d=new()
para(d,'ÇAĞDAŞ BİLGİ KOLEJİ  |  2027-2028',size=10,color=KIR,bold=True)
d.add_heading('Katalog metni: dersler ve yemek',0)
para(d,'Bu belge katalogdaki beş bölümün metnini içerir: dört kademe ve yemek sayfası. Her bölümde başlık, tanıtım metni, büyük yazılacak rakamlar, sade bir tablo ve dar alanlar için tek cümlelik bir özet bulunur.')
para(d,'[[Sarı işaretli yerler]] okul onayı bekliyor. Onay gelene kadar baskıya girmemeli. Aylık saatler dört hafta üzerinden hesaplandı.')
h2(d,'Dört kademe bir bakışta')
table(d,[['','Anaokulu','İlkokul','Ortaokul','Anadolu Lisesi'],
 ['Kimler için','3, 4 ve 5 yaş','1-4. sınıf','5-8. sınıf','9-12. sınıf'],
 ['Haftalık ders','40 saat','40 saat','40 saat','40 saat'],
 ['Aylık ders','160 saat','160 saat','160 saat','160 saat'],
 ['İngilizce (haftalık)','12 saat','10–12 saat','5–12 saat','1–8 saat, dil alanında 18 saat'],
 ['Almanca (haftalık)','–','3. sınıftan itibaren 2 saat','5, 6 ve 7. sınıfta 2 saat','9 ve 10. sınıfta 2 saat, sonrasında alana göre'],
 ['Öne çıkan','Oyunla öğrenme, yüzme, sanat','Güçlü temel, satranç, robotik','LGS yılında artan ders saatleri','Alana göre YKS programı'],
 ['Yemek','[[3 öğün, ücretsiz]]','[[3 öğün, ücretsiz]]','[[Öğle yemeği, ücretsiz]]','[[Öğle yemeği, isteğe bağlı ve ücretli]]']],
 [3,3.3,3.5,3.6,3.6],size=9)
h2(d,'Dersler açılış cümlesi')
para(d,'Çağdaş Bilgi Koleji’nde anaokulundan lise son sınıfa kadar her öğrenci haftada 40 saat ders görür. Bu süre çocuğun yaşına göre paylaştırılır: küçük yaşlarda oyun, dil ve sanat öne çıkar, sınav yıllarında temel derslerin saati artar.')

kademe(d,'Anaokulu','3, 4 VE 5 YAŞ','Oyunla öğrenen, merakıyla büyüyen çocuklar','Haftada 12 saat İngilizce, her hafta drama, dans, müzik ve resim',
 ['Anaokulumuzda öğrenmenin yolu oyundan geçer. Programımız; HighScope, Montessori ve Reggio Emilia yaklaşımlarının okul öncesine en uygun uygulamalarını, açık havada geçirilen zaman ve doğa etkinlikleriyle bir araya getirir.',
  'Çocuğunuz çember zamanında kendini ifade etmeyi, günlük yaşam çalışmalarında kendi işini kendi yapmayı öğrenir. Türkçe, matematik ve fen becerileri oyunun içinde gelişirken İngilizce de günün doğal bir parçası olur. 4 ve 5 yaşta programa yüzme ve cimnastik, satranç ve robotik kodlama eklenir.'],
 [('40 saat','haftalık program'),('12 saat','haftalık İngilizce'),('4 saat','haftalık drama, resim, dans ve müzik'),('2 saat','haftalık yüzme ve cimnastik (4 ve 5 yaş)')],
 lambda:ders_tablo(d,['3 YAŞ','4 YAŞ','5 YAŞ'],[
  ('Türkçe, matematik, fen ve ekoloji',['TÜRKÇE','MATEMATİK','FEN']),
  ('İngilizce',ING),
  ('Oyun, günlük yaşam, değerler ve açık hava',['ÇEMBER','KÜÇÜK','PLAN','GÜNLÜK','YARATICILIK','OKUL DIŞ','DEĞERLER']),
  ('Drama, görsel sanatlar, dans, müzik',SANAT),
  ('Beden eğitimi, çocuk yogası, yüzme, cimnastik',['BEDEN','ÇSK','YÜZME']),
  ('Satranç ve robotik kodlama',['SATRANÇ','ROBOTİK']),
  ('Dinlenme ve uyku',['DİNLENME'])],[7.4,2.3,2.3,2.3,2.7],['3 yaş','4 yaş','5 yaş']),
 ['**Oyun temelli program:** Farklı eğitim yaklaşımlarının en uygun yönleri tek programda buluşur.',
  '**Her hafta açık hava:** “Okul Dışarıda” saatlerinde çocuklar doğayı yerinde gözlemler.',
  '**Alanında öğretmenler:** İngilizce, drama, dans, müzik, görsel sanatlar ve spor derslerine branş öğretmenleri girer.',
  '**Dinlenme zamanı:** 3 yaş grubunda haftada 5 saat dinlenme ve uyku saati vardır.'],
 'Anaokulumuzda çocuklar oyunla öğrenir, haftada 12 saat İngilizce duyar, sanat ve sporla her hafta buluşur.')

kademe(d,'İlkokul','1, 2, 3 VE 4. SINIF','Sağlam bir temel, ömür boyu sürecek alışkanlıklar','Haftada 10-12 saat İngilizce, 3. sınıftan itibaren Almanca',
 ['İlkokul, öğrenme alışkanlığının kurulduğu dönemdir. Bu yüzden Türkçe ve matematiğe her sınıfta geniş yer ayırıyor, okuduğunu anlama ve yaratıcı yazarlık çalışmalarıyla çocuğunuzun düşündüğünü doğru ifade etmesini destekliyoruz.',
  'İngilizce, 1 ve 2. sınıfta haftada 12, 3 ve 4. sınıfta 10 saattir. 3. sınıfta ikinci yabancı dil olarak Almanca başlar. Satranç, robotik kodlama, drama, dans, müzik ve görsel sanatlar dört yıl boyunca her hafta programdadır. Çocuklar için felsefe çalışmalarında ise soru sormayı ve karşısındakini dinlemeyi öğrenirler.'],
 [('10–12 saat','haftalık İngilizce'),('2 saat','3. sınıftan itibaren haftalık Almanca'),('5 saat','haftalık matematik'),('4 saat','haftalık drama, resim, dans ve müzik')],
 lambda:ders_tablo(d,['1.SINIF','2.SINIF','3.SINIF','4.SINIF'],[
  ('Türkçe, okuma ve yazarlık',['TÜRKÇE','OKUDUĞ','YARATICI YAZ']),
  ('Matematik',['MATEMATİK']),
  ('Hayat bilgisi, fen ve sosyal bilgiler',['HAYAT','FEN','SOSYAL']),
  ('Değerler, din kültürü, yurttaşlık ve felsefe',['DEĞERLER','DİN','İNSAN']),
  ('İngilizce',ING),('Almanca',['ALMANCA']),
  ('Drama, görsel sanatlar, dans, müzik',SANAT),
  ('Beden eğitimi ve spor',['BEDEN']),
  ('Satranç ve robotik kodlama',['SATRANÇ','ROBOTİK']),
  ('Kulüp saati',['KULÜP'])],[6.6,1.9,1.9,1.9,1.9,2.4],['1. sınıf','2. sınıf','3. sınıf','4. sınıf']),
 ['**İki yabancı dil:** İngilizceye 3. sınıfta Almanca eklenir.',
  '**Düşünen çocuklar:** Satranç, robotik kodlama ve çocuklar için felsefe programın içindedir.',
  '**Okuyan ve yazan çocuklar:** 1, 2 ve 3. sınıfta okuduğunu anlama saati vardır, 2 ve 3. sınıfta yaratıcı yazarlıkla birlikte işlenir.',
  '**Kulüp saati:** 2. sınıftan itibaren her öğrenci ilgi duyduğu alanda bir kulübe zaman ayırır.'],
 'İlkokulda sağlam bir Türkçe ve matematik temeli; güçlü İngilizce, Almanca, satranç, robotik ve sanatla tamamlanır.')

kademe(d,'Ortaokul','5, 6, 7 VE 8. SINIF','LGS’ye planlı ve dengeli bir hazırlık','8. sınıfta haftanın 24 saati matematik, fen bilimleri ve Türkçe',
 ['Ortaokulda dersler her yıl bir öncekinin üzerine kurulur. Matematik ve fen bilimleri 5. sınıfta haftada 5’er saatle başlar, LGS yılı olan 8. sınıfta 8’er saate çıkar. Türkçe de 8. sınıfta 6 saatten 8 saate yükselir.',
  'İngilizce 5. sınıfta haftada 12 saattir. 5, 6 ve 7. sınıfta Almanca, robotik kodlama, müzik, görsel sanatlar ve spor dersleri akademik programla birlikte sürer. Her hafta ayrılan sınav saati, öğrencinizin eksiğini zamanında görmemizi ve çalışmasını buna göre planlamamızı sağlar.',
  '[[8. sınıf öğrencilerimiz, okula yürüme mesafesindeki Çağdaş Bilgi kurs binalarında LGS hazırlık eğitimini ücretsiz alır.]]'],
 [('24 saat','8. sınıfta haftalık matematik, fen ve Türkçe'),('12 saat','5. sınıfta haftalık İngilizce'),('2 saat','5, 6 ve 7. sınıfta haftalık Almanca'),('1 saat','her hafta sınav saati')],
 lambda:ders_tablo(d,['5.SINIF','6.SINIF','7.SINIF','8.SINIF'],[
  ('Türkçe',['TÜRKÇE']),('Matematik',['MATEMATİK']),('Fen bilimleri',['FEN']),
  ('Sosyal bilgiler / İnkılap tarihi',['SOSYAL','İNKILAP']),
  ('İngilizce',ING),('Almanca',['ALMANCA']),
  ('Din kültürü ve ahlak bilgisi',['DİN']),
  ('Görsel sanatlar, müzik, beden eğitimi',['GÖRSEL','MÜZİK','BEDEN']),
  ('Robotik kodlama',['ROBOTİK']),
  ('Sınav, rehberlik ve kulüp',['SINAV','REHBER','KULÜP'])],[6.6,1.9,1.9,1.9,1.9,2.4],['5. sınıf','6. sınıf','7. sınıf','8. sınıf']),
 ['**Artan ders saatleri:** Matematik ve fen bilimleri 5 saatten 8 saate, Türkçe 6 saatten 8 saate çıkar.',
  '**Her hafta sınav:** Düzenli ölçme ile gelişim yakından izlenir.',
  '**Rehberlik:** 8. sınıfta her hafta bir saat rehberliğe ayrılır.',
  '**Dil ve teknoloji:** 5, 6 ve 7. sınıfta İngilizce, Almanca ve robotik kodlama birlikte yürür.'],
 'Ortaokulda ders saatleri LGS’ye doğru planlı biçimde artar, yabancı dil, sanat ve spor programda yerini korur.')

def lise():
    d.paragraphs[-1].paragraph_format.keep_with_next=True
    C=[('Matematik ve geometri',['MATEMATİK','GEOMETRİ']),('Fizik, kimya, biyoloji',['FİZİK','KİMYA','BİYOLOJİ']),
     ('Edebiyat ve yazarlık',['TÜRK DİLİ','YARATICI']),('Tarih, coğrafya, felsefe',['TARİH','COĞRAFYA','FELSEFE']),
     ('İngilizce',ING),('Almanca',['ALMANCA']),('Din kültürü ve ahlak bilgisi',['DİN']),
     ('Resim, müzik ve spor',['GÖRSEL','MÜZİK','BEDEN']),('Sınav saati',['SINAV'])]
    G=['9.SINIF','10.SINIF','11.SINIF SAY','12.SINIF SAY','11.SINIF TM','12.SINIF TM','11.SINIF DİL','12.SINIF DİL']
    ders_tablo(d,G,C,[4.4,1,1,1.5,1.5,1.5,1.5,1.5,1.5,1.6],['9','10','11 SAY','12 SAY','11 TM','12 TM','11 DİL','12 DİL'])
kademe(d,'Anadolu Lisesi','9, 10, 11 VE 12. SINIF','Hedefe göre kurulan bir üniversite yolculuğu','11. sınıftan itibaren sayısal, eşit ağırlık ve dil alanlarında ayrı program',
 ['Lisenin ilk iki yılında bütün öğrencilerimiz matematik, fen, edebiyat ve sosyal bilimlerde ortak ve güçlü bir temel oluşturur. 9. sınıfta haftada 8, 10. sınıfta 6 saat İngilizceye 2 saat Almanca eşlik eder.',
  '11. sınıfta program öğrencinin hedeflediği alana göre değişir. Sayısal ve eşit ağırlık alanlarında TYT ve AYT konuları ayrı ders saatlerinde işlenir. Dil alanında ise haftada 18 saat İngilizce vardır. 11 ve 12. sınıflarda her hafta 3 saat sınava ayrılır.',
  '[[12. sınıf öğrencilerimiz, okula yürüme mesafesindeki Çağdaş Bilgi kurs binalarında YKS hazırlık eğitimini ücretsiz alır.]]'],
 [('26–27 saat','sayısalda haftalık matematik ve fen'),('30–33 saat','eşit ağırlıkta haftalık matematik, edebiyat ve sosyal bilimler'),('18 saat','dil alanında haftalık İngilizce'),('3 saat','11 ve 12. sınıfta haftalık sınav saati')],
 lise,
 ['**Ortak temel:** 9 ve 10. sınıfta haftada 6 saat matematik, 9 saat fizik, kimya ve biyoloji.',
  '**Üç alan, üç program:** Sayısal, eşit ağırlık ve dil öğrencileri kendi hedeflerine göre ders görür.',
  '**TYT ve AYT dengesi:** Sayısal ve eşit ağırlık programında iki sınavın saatleri baştan ayrılmıştır.',
  '**Yabancı dil:** 9 ve 10. sınıfta İngilizce ve Almanca birlikte sürer.'],
 'Lisede ilk iki yıl ortak temel kurulur, 11. sınıftan itibaren her öğrenci hedeflediği alanın programıyla YKS’ye hazırlanır.',
 'SAY: sayısal, TM: eşit ağırlık, DİL: yabancı dil.')

# YEMEK
d.add_page_break()
para(d,'BESLENME',size=10,color=KIR,bold=True).paragraph_format.space_after=Pt(0)
d.add_heading('Yemek',1)
para(d,'Derste gösterdiğimiz özen, sofrada da sürer',size=15,color=LAC,bold=True).paragraph_format.space_after=Pt(2)
para(d,'Diyetisyen planlı menü, dengeli öğünler, mevsiminde sebze ve meyve',size=11.5,color=KIR)
h2(d,'Tanıtım metni')
para(d,'Çocuğunuz gününün büyük bölümünü okulda geçiriyor. Bu yüzden okulda ne yediği, ne öğrendiği kadar önemlidir. Menülerimiz diyetisyen tarafından hazırlanır, haftanın günlerine dengeli biçimde dağıtılır ve kontrollü porsiyonlarla sunulur.')
para(d,'Kırmızı et, tavuk, hindi ve kılçıksız balık haftaya yayılır; aradaki günlerde etli sebze yemekleri ve kurubaklagiller sofraya gelir. Ana yemekler fırında ya da tencerede pişer. Kızartma, sosis, sucuk ve salam menümüzde yer almaz.')
h2(d,'Kademelere göre yemek hizmeti')
table(d,[['Kademe','Öğün','Ücret'],
 ['Anaokulu ve ilkokul','[[Üç öğün: kahvaltı, öğle yemeği, ikindi ara öğünü]]','[[Ücretsiz]]'],
 ['Ortaokul','[[Öğle yemeği]]','[[Ücretsiz]]'],
 ['Anadolu Lisesi','[[Tek öğün, isteğe bağlı]]','[[Ücretli]]']],[5,8,4],left=3)
h2(d,'Çocuğunuzun günlük enerji ihtiyacı')
table(d,[['Kademe','Yaş','Günde yaklaşık'],
 ['Anaokulu','3-5 yaş','1.200–1.400 kkal'],['İlkokul','6-10 yaş','1.400–1.800 kkal'],
 ['Ortaokul','11-14 yaş','1.800–2.400 kkal'],['Lise','15-18 yaş','Kızlar 2.200, erkekler 2.600–3.000 kkal']],[5,4,8])
para(d,'Sayfa altı notu: Kaynak, T.C. Sağlık Bakanlığı, Sağlıklı Beslenme ve Fiziksel Aktivite Öğretmen El Kitabı, 2019, Tablo 1.5. Orta düzeyde hareketli çocuklar esas alınmıştır; 3 yaş değeri az hareketli grup içindir. Her çocuğun ihtiyacı boyuna, kilosuna ve hareketine göre değişir.',size=9)
h2(d,'Okuldaki öğünlerin ortalama enerjisi')
table(d,[['Kahvaltı','Öğle yemeği ve salata barı','İkindi ara öğünü'],['yaklaşık 420 kkal','yaklaşık 790 kkal','yaklaşık 245 kkal']],[5.6,5.8,5.6],head='C81E26',left=0)
para(d,'Sayfa altı notu: 6-14 yaş porsiyonları içindir, öğün başına 50 g tam tahıllı ekmek dahildir. Anaokulu ve lise porsiyonları yaşa göre ayrıca belirlenir.'.replace('Anaokulu ve lise porsiyonları yaşa göre ayrıca belirlenir.','[[Anaokulu ve lise porsiyonları yaşa göre ayrıca belirlenir.]]'),size=9)
h2(d,'Sofrada neler var?')
bullets(d,['**Kahvaltı, içecekle birlikte 7 çeşit:** Her gün peynir, zeytin ve taze sebze. Yumurta, tam buğdaylı hamur işleri, bal, pekmez, ceviz ve fındık günlere göre değişir.',
 '**Öğle, 4 kap:** Çorba, ana yemek, pilav, makarna, börek ya da sebze; yanında yoğurt, ayran, cacık, meyve veya hafif bir tatlı.',
 '**Salata barı, 6 çeşit:** Göbek salata, havuç ve kırmızı lahananın yanında her gün üç farklı meze veya zeytinyağlı.',
 '**İkindi:** Ev yapımı yoğurt, meyve, çiğ kuruyemiş, az şekerli kek ve peynirli hamur işleri.'])
h2(d,'Haftanın dengesi')
bullets(d,['**Pazartesi, çarşamba, cuma:** Köfte, kırmızı et, tavuk, hindi veya fırında balık.',
 '**Salı, perşembe:** Etli sebze yemekleri ve kurubaklagiller.',
 '**Ayda iki üç kez balık:** Fırında levrek, çipura ve somon, kılçıksız olarak sunulur.',
 '**Dört ayda 31 farklı ana yemek, 18 farklı çorba.**'])
h2(d,'Güvenle sunulan yemek')
bullets(d,['Kızartma, işlenmiş et, margarin ve glikoz şurubu kullanılmaz.',
 'Gluten, süt, yumurta, balık, kuruyemiş ve susam gibi alerjenler günlük menüde işaretlenir.',
 '[[Yemekler ISO 22000 ve HACCP gıda güvenliği standartlarına göre hazırlanır.]]',
 '[[Sıcak yemekler en az 65 derecede servis edilir, her yemekten alınan örnek 72 saat saklanır.]]'])
h2(d,'Dar alan için tek cümle')
para(d,'Diyetisyen planlı menümüzde kızartma ve işlenmiş et yoktur; her gün taze sebze ve dengeli öğünler vardır.')
d.core_properties.title='Çağdaş Bilgi Koleji katalog metni'; d.core_properties.author='Mandalin Ajans'
d.save(OUT+'/Çağdaş Bilgi Koleji - Katalog Metni.docx')

print('tamam')
