# Bahat Kurs tanıtım broşürü v2: düz ızgara, dalgasız iç sayfalar, ChatGPT kapak (C/D), özgün deneme kulübü sayfası birebir.
# Kullanım: ~/tools/venv-img/bin/python uret2.py C  -> RGB önizleme; ardından cmyk2.py C -> baskı
import sys,subprocess,os,fitz
K=sys.argv[1];W=os.path.dirname(os.path.abspath(__file__));os.chdir(W)
P=148.5;T=3
AI='/Volumes/Mini_MAN/mandalin-claude/marka/bahat/Bahat Kurs Tanıtım Broşürü 2026/Bahat broşür 17 Eylül 2026.ai'
def svg(n): return open(f'svg/{n}.svg').read()
TU,TR,KI='#1497B8','#E35A1C','#CC2430'
def t(yazi,ikon=None,sayi=None,dolu=0,yer=''):
    u=f'<div class="no">{sayi}</div>' if sayi else f'<div class="ik">{svg(ikon)}</div>'
    return f'<div class="k{" d" if dolu else ""}" style="{yer}">{u}<p>{yazi}</p></div>'
def f(ad,yer): return f'<div class="f" style="background-image:url(gorsel/kutu/{ad}.jpg);{yer}"></div>'
def sayfa(x,renk,b,a,m,ic,sol=0,sag=0,son=''):
    return f'<section class="p" style="left:{x-T*sol}mm;width:{P+T*(sol+sag)}mm;--r:{renk}"><div class="in" style="left:{9+T*sol}mm"><h1>{b}</h1><h2>{a}</h2><p class="m">{m}</p><div class="g">{ic}</div></div>{son}</section>'
SN=lambda y='':t('Kişilik <b>Sınıflar</b>',sayi='12 ve 16',dolu=1,yer=y)
BI=lambda:t('Her Hafta <b>Birebir Özel Ders</b> hakkı',sayi='40 <small>Adet</small>',dolu=1)
KU=lambda:t('Gece 23.00’a kadar açık <b>Kütüphane alanı</b>',sayi='23.00',dolu=1)
KO=lambda:t('Her Hafta <b>Bireysel Koçluk</b> Desteği','i-kocluk')
SO=lambda:t('<b>Soru Çözüm</b><br>destekleri','i-soru')
ET=lambda:t('Yıl içerisinde yapılan <b>etkinlik ve eğlenceler</b>','i-etkinlik')
MK=lambda:t('Maarif Sisteme uygun <b>Kurumsal Kitap Seti</b>','i-kitap')
HS=lambda:t('Haftasonu Sabah ve Haftaiçi <b>okuldan sonra</b> eğitim','i-saat')
yks=sayfa(T,TR,'YKS HAZIRLIK','Mezun ve 12. Sınıf','YKS hazırlık sürecinde eksiklerinizi hızla kapatıyor, güçlü bir akademik altyapıyla hedeflerinize ulaşıyoruz. Bireysel koçluk, yoğun deneme kulübü ve zengin kaynak desteğiyle sınavı kazandıran stratejik bir yol haritası sunuyoruz.',
 f('b_sinif_mor','grid-area:1/1/3/3')+SN()+t('<b>345 All Star Kitap Seti</b> ile Hazırlık','i-kitap')
 +t('Atölye Sistemi ile <b>eksik derslerine ve hedefe yönelik</b> eğitim','i-atolye')+BI()+t('<b>Şampiyonlar Ligi</b> ile yılda 120 Deneme Sınavı','kupa')
 +KU()+f('kut_mahzen','grid-column:span 2')+KO()+SO()+ET(),sol=1)
lgs=sayfa(T+P,KI,'LGS HAZIRLIK','8. Sınıflar','LGS maratonunda başarıyı tesadüflere bırakmıyoruz. Uzman kadromuz, düzenli bireysel koçluk seanslarımız ve nitelikli soru çözüm desteklerimizle hayalinizdeki nitelikli liseye giden kapıları birlikte aralıyoruz.',
 t('Haftasonu Sabah ve Haftaiçi <b>okuldan sonra</b> eğitim','i-saat',yer='grid-area:1/1')+f('b_kut_arka','grid-area:1/2/3/4')+t('Gece 23.00’a kadar açık <b>Kütüphane alanı</b>',sayi='23.00',dolu=1,yer='grid-area:2/1')
 +t('<b>Kurumsal</b><br>Kitap Seti','i-kitap')+KO()+BI()
 +f('sinif_mavi','grid-column:span 2')+SN()+SO()+ET()+t('Deneme Kulübü ile yılda <b>60+ Deneme Sınavı</b>','i-deneme'))
s11=sayfa(T+2*P,TU,'11. SINIF','Maarif Model','11. sınıf, YKS temellerinin atıldığı en kritik dönemeçtir. Okul derslerinize kusursuz uyum sağlayan müfredatımız, birebir özel ders imkanlarımız ve zenginleştirilmiş kaynak setlerimizle geleceğinize şimdiden yatırım yapın.',
 f('sinif_yesil','grid-column:span 2;background-position:50% 25%')+SN()+HS()+MK()+BI()+KU()+f('kut_cikmaz','')+KO()
 +t('Maarif ve 11. Sınıf Denemesi ile yılda <b>60+ Deneme</b>','i-deneme')+SO()+ET()
 +'<div class="ser"><b>9–10. Sınıf<br>Maarif Deneme Kulübü</b><span>Sınav haftalarında Okula Destek çalışmaları<br>Deneme Sınavları<br>Sınav Notları</span></div>',sag=1)
il=f'''<div class="alt"><div class="lg">{svg("logo-beyaz")}<img src="gorsel/vip.png"></div><i></i><div class="ad"><div class="tel">0535 339 75 02<u></u>0533 095 10 81</div><div class="iki"><div><b>Sultangazi</b><br>Cebeci Mah. Eski Edirne Asfaltı<br>No: 682 Kat: 3</div><div><b>Gaziosmanpaşa</b><br>Merkez Mah. Salih Paşa Cad.<br>No: 15 Novi Baazar AVM</div></div></div></div>'''
s7=sayfa(T,KI,'7. SINIF','Okul Sınavlarına Hazırlık','7. sınıfta okul başarılarını doruğa çıkarırken, ortaokulun en önemli yılı olan LGS’ye güçlü bir altyapı hazırlıyoruz. Eğlenceli etkinlikler, kesintisiz soru çözümleri ve rehberlik desteğiyle her an yanınızdayız.',
 f('turuncu','grid-column:span 2')+SN()+t('<b>Haftasonu Sabah</b><br>Eğitim','i-saat')+MK()+BI()+KU()+f('alacati','')+KO()+t('Maarif ve 7. Sınıf Denemesi ile yılda<br><b>40 Deneme</b>','i-deneme')+SO()+ET()+il,sol=1)
# Kapak: ChatGPT tasarımının ölçüleri (1024x1536 px) korunur; fotoğraf ondan, blok + başlık + logo vektör
o_=130.5/937
def kut(x0,y0,x1,y1,ek='',ic=''): return f'<div style="position:absolute;left:{9+(x0-44)*o_:.2f}mm;top:{206-(1484-y0)*o_:.2f}mm;width:{(x1-x0)*o_:.2f}mm;height:{(y1-y0)*o_:.2f}mm;{ek}">{ic}</div>'
foto=lambda n:f'background:url(gorsel/kapak/{n}.jpg) center/cover'
LG=f'<div class="lg kl">{svg("logo-beyaz")}<img src="gorsel/vip.png"></div>'
if K=='C': ic=(kut(44,170,82,334,f'background:{TU}')+f'<div class="kb" style="left:{9+76*o_:.2f}mm;top:{206-(1484-170)*o_:.2f}mm"><b>BAHAT KURS</b><span>KURUMSAL TANITIM KİTAPÇIĞI</span></div>'
  +kut(44,386,811,874,foto('C1'))+kut(828,386,981,627,f'background:{TU}')+kut(828,644,981,874,f'background:{TR}')
  +kut(44,891,454,1252,foto('C2'))+kut(471,891,981,1252,foto('C3'))
  +kut(44,1269,279,1484,f'background:{TR}')+kut(296,1269,530,1484,f'background:{KI}')+kut(547,1269,981,1484,f'background:{TU};display:flex;align-items:center;justify-content:center',LG))
else: ic=(f'<div style="position:absolute;left:0;top:0;width:151.5mm;height:134mm;{foto("D1")}"></div>'
  +''.join(f'<div style="position:absolute;left:{x}mm;top:134mm;width:{w}mm;height:5mm;background:{c}"></div>' for x,w,c in((0,49.5,TU),(49.5,49.5,TR),(99,52.5,KI)))
  +f'<div class="kb" style="left:9mm;top:154mm"><b>BAHAT KURS</b><span>KURUMSAL TANITIM KİTAPÇIĞI</span></div>'
  +f'<div style="position:absolute;right:12mm;bottom:13mm;width:46mm;height:19mm;background:{TU};display:flex;align-items:center;justify-content:center">{LG}</div>')
kapak=f'<section class="p" style="left:{T+2*P}mm;width:{P+T}mm">{ic}</section>'
CSS='''@page{size:451.5mm 216mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font-family:Rubik;color:#1E2A32;-webkit-print-color-adjust:exact}
.sf{position:relative;width:451.5mm;height:216mm;overflow:hidden;page-break-after:always;background:#EFF0F2}.sf:last-child{page-break-after:auto}
.p{position:absolute;top:0;height:216mm;overflow:hidden;background:#EFF0F2}.in{position:absolute;top:13mm;width:130.5mm}
h1{font-weight:700;font-size:10.4mm;line-height:.95;color:var(--r)}h2{font-weight:400;font-size:4.7mm;line-height:1;margin-top:2.4mm}
.m{font-size:3.4mm;line-height:1.42;margin-top:4mm;height:14.6mm}
.g{position:absolute;top:43mm;left:0;width:130.5mm;display:grid;grid-template-columns:repeat(3,1fr);grid-auto-rows:27.6mm;gap:3mm}
.k{background:#fff;padding:3mm;display:flex;flex-direction:column;justify-content:space-between}.k p{font-size:3.4mm;line-height:1.24}.k b{font-weight:600}
.no{font-weight:600;font-size:7.6mm;line-height:1;white-space:nowrap}.no small{font-size:3.6mm;font-weight:400}
.ik{height:8.6mm;margin-left:-.6mm}.ik svg{height:100%;width:auto;fill:var(--r);stroke:var(--r);stroke-width:.25}
.d{background:var(--r);color:#fff}.d p{font-weight:500}.d b{font-weight:700}.f{background:center/cover}
.ser,.alt{grid-column:span 3;background:var(--r);color:#fff;display:flex;align-items:center}
.ser{padding:0 5mm;justify-content:space-between}.ser b{white-space:nowrap;font-weight:600;font-size:4.6mm;line-height:1.2}.ser span{white-space:nowrap;font-size:3.1mm;line-height:1.5;border-left:.25mm solid #fff;padding-left:4mm}
.alt{padding:0 5mm;gap:4.5mm}.lg{display:flex;align-items:center;gap:1mm;flex:none}.iki{display:flex;gap:4mm}.lg svg{height:7.6mm;width:auto}.lg img{height:3.9mm}.alt>i{width:.25mm;height:16mm;background:#fff;flex:none}
.ad{font-size:2.45mm;line-height:1.42;font-weight:400;white-space:nowrap}.ad b{font-weight:600}.tel{font-size:3.5mm;font-weight:500;line-height:1.5;display:flex;align-items:center;gap:2mm;margin-bottom:.7mm}.tel u{width:.25mm;height:2.8mm;background:#fff}
.kb{position:absolute;font-family:Montserrat;color:#1B2433;white-space:nowrap}.kb b{display:block;font-weight:800;font-size:15.6mm;line-height:13.6mm;letter-spacing:-.02em}.kb span{display:block;font-weight:400;font-size:6.35mm;line-height:1;margin-top:2.6mm}.kl svg{height:7.8mm}'''
html=f'<!doctype html><html lang=tr><meta charset=utf-8><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;600;700&family=Montserrat:wght@400;800&display=block"><style>{CSS}</style><div class=sf>{s7}{kapak}</div><div class=sf>{yks}{lgs}{s11}</div></html>'
open(f'brosur-{K}.html','w').write(html)
o=f'../cikti/Bahat-Tanitim-Brosuru-v2-kapak-{K}.pdf';ham=f'ham-{K}.pdf'
if __name__=='__main__': subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--allow-file-access-from-files','--no-pdf-header-footer','--virtual-time-budget=10000',f'--print-to-pdf={W}/{ham}',f'file://{W}/brosur-{K}.html'],stderr=subprocess.DEVNULL,check=True)
mm=72/25.4
def bitir(d,yol):
    a=fitz.open(AI,filetype='pdf');r=fitz.Rect((T+P)*mm,0,(T+2*P)*mm,216*mm);d[0].show_pdf_page(r,a,1,clip=r)
    for p in d: p.set_trimbox(fitz.Rect(T*mm,T*mm,448.5*mm,213*mm)&p.mediabox)
    d.save(yol,garbage=3,deflate=True)
if __name__=='__main__':
    d=fitz.open(ham);print(len(d));bitir(d,o);d=fitz.open(o)
    for i,n in enumerate(('dis','ic')): d[i].get_pixmap(dpi=150,clip=fitz.Rect(T*mm,T*mm,448.5*mm,213*mm)).save(f'../cikti/onizleme-v2-{K}-{n}.png')
