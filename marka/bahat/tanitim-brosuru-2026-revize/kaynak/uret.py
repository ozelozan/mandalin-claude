# Bahat Kurs tanıtım broşürü 2026 revize: 3 kırımlı, kesim 445,5x210 mm, 3 mm taşma. HTML -> vektör yazılı PDF + önizleme.
# Kullanım: ~/tools/venv-img/bin/python uret.py A   (A: lobi kapak, B: sınıf kapak)
import sys,subprocess,os,base64
import fitz
K=sys.argv[1];W=os.path.dirname(os.path.abspath(__file__));os.chdir(W);os.makedirs('../cikti',exist_ok=True)
P=148.5;T=3
def svg(n): return open(f'svg/{n}.svg').read()
R=dict(yks='#B4571C',lgs='#A5352A',s11='#0E5A70',s7='#25609A')
DAL='M0 {a}C{w1} {b} {w2} {c} {w} {a}'
def dalga(renk,ust=True):
    w=154.5
    if ust: d=f'M0 0H{w}V41C{w*.72} 33 {w*.34} 49 0 42Z';c=f'M{w} 41C{w*.72} 33 {w*.34} 49 0 42'
    else: d=f'M0 24H{w}V6C{w*.7} 0 {w*.34} 11 0 5Z';c=f'M{w} 6C{w*.7} 0 {w*.34} 11 0 5'
    h=48 if ust else 24
    return f'<svg class="{"du" if ust else "da"}" viewBox="0 0 {w} {h}" preserveAspectRatio="none" style="height:{h*.9 if ust else h}mm"><path d="{d}" fill="{renk}"/><path d="{c}" fill="none" stroke="#7CC3CC" stroke-width="1.1" transform="translate(0 {1.5 if ust else -1.5})"/></svg>'
def logo(h): return f'<div class="logo" style="height:{h}mm">{svg("logo-beyaz")}<img src="gorsel/vip.png"></div>'
def sinif(k,x,baslik,alt,metin,kutular,serit,sol=0,sag=0):
    c=''
    for i,(t,ik,f) in enumerate(kutular):
        g=f'<div class="g" style="background-image:url(gorsel/kutu/{f}.jpg)"></div>' if f else f'<div class="g ik">{svg("i-"+ik) if ik!="kupa" else svg("kupa")}</div>'
        c+=f'<div class="k">{g}<div class="t"><span>{t}</span></div></div>'
    return f'''<section class="p" style="left:{x-T if sol else x}mm;width:{P+T*(sol+sag)}mm;--r:{R[k]};padding-left:{9+T*sol}mm;padding-right:{9+T*sag}mm">
{dalga(R[k])}<div class="bas"><h1>{baslik}</h1><h2>{alt}</h2></div>
<p class="m">{metin}</p><div class="ızgara grid">{c}</div><div class="s">{serit}</div>{dalga("#0B4A5E",False)}<div class="alt">{logo(9)}</div></section>'''
SN='<b>12 ve 16<br>Kişilik Sınıflar</b>';KO='Her Hafta<br><b>Bireysel Koçluk</b><br>Desteği';BI='Her Hafta <b>Birebir<br>Özel Ders</b> hakkı<br>(40 Adet)';KU='Gece 23.00’a<br>kadar açık<br><b>Kütüphane alanı</b>';SO='<b>Soru Çözüm</b><br>destekleri';ET='Yıl içerisinde<br>yapılan <b>etkinlik<br>ve eğlenceler</b>'
MK='Maarif Sisteme<br>uygun <b>Kurumsal<br>Kitap Seti</b>';HS='Haftasonu Sabah<br>ve Haftaiçi <b>okuldan<br>sonra eğitim</b>'
yks=sinif('yks',T,'YKS HAZIRLIK','Mezun ve 12. Sınıf','YKS hazırlık sürecinde eksiklerinizi hızla kapatıyor, güçlü bir akademik altyapıyla hedeflerinize ulaşıyoruz. Bireysel koçluk, yoğun deneme kulübü ve zengin kaynak desteğiyle sınavı kazandıran stratejik bir yol haritası sunuyoruz.',
 [('<b>345 All Star<br>Kitap Seti</b><br>ile Hazırlık','kitap',0),(SN,0,'sinif_mor'),('Atölye Sistemi ile<br><b>eksik derslerine ve<br>hedefe yönelik eğitim</b>','atolye',0),(BI,0,'birebir'),('<b>Şampiyonlar Ligi</b><br>ile yılda 120<br>Deneme Sınavı','kupa',0),(KO,0,'ofis'),(SO,'soru',0),(KU,0,'kut_mahzen'),(ET,'etkinlik',0)],
 '<b>Şampiyonlar Ligi Deneme Kulübü</b><span>Yılda 120 Deneme Sınavı</span>',sol=1)
lgs=sinif('lgs',T+P,'LGS HAZIRLIK','8. Sınıflar','LGS maratonunda başarıyı tesadüflere bırakmıyoruz. Uzman kadromuz, düzenli bireysel koçluk seanslarımız ve nitelikli soru çözüm desteklerimizle hayalinizdeki nitelikli liseye giden kapıları birlikte aralıyoruz.',
 [(HS,'saat',0),(SN,0,'sinif_mavi'),('<b>Kurumsal<br>Kitap Seti</b>','kitap',0),(KO,0,'lobi'),(BI,'birebir',0),(KU,0,'kut_arka'),(SO,'soru',0),(ET,0,'kafe'),('Deneme Kulübü<br>ile <b>yılda 60+<br>Deneme Sınavı</b>','deneme',0)],
 '<b>LGS Pro Lig Deneme Kulübü</b><span>Yılda 60+ Deneme Sınavı</span>')
s11=sinif('s11',T+2*P,'11. SINIF','Maarif Model','11. sınıf, YKS temellerinin atıldığı en kritik dönemeçtir. Okul derslerinize kusursuz uyum sağlayan müfredatımız, birebir özel ders imkanlarımız ve zenginleştirilmiş kaynak setlerimizle geleceğinize şimdiden yatırım yapın.',
 [(HS,'saat',0),(SN,0,'sinif_yesil'),(MK,'kitap',0),(BI,0,'math'),(KO,'kocluk',0),(KU,0,'kut_cikmaz'),('Maarif ve 11. Sınıf<br>Denemesi ile <b>yılda<br>60+ Deneme Sınavı</b>','deneme',0),(SO,0,'sari'),(ET,'etkinlik',0)],
 '<b>9–10. Sınıf Maarif Deneme Kulübü</b><span>Sınav haftalarında Okula Destek Çalışmaları • Deneme Sınavları • Sınav Notları</span>',sag=1)
s7=sinif('s7',T,'7. SINIF','Okul Sınavlarına Hazırlık','7. sınıfta okul başarılarını doruğa çıkarırken, ortaokulun en önemli yılı olan LGS’ye güçlü bir altyapı hazırlıyoruz. Eğlenceli etkinlikler, kesintisiz soru çözümleri ve rehberlik desteğiyle her an yanınızdayız.',
 [('<b>Haftasonu<br>Sabah</b> Eğitim','saat',0),(SN,0,'sinif_kahve'),(MK,'kitap',0),(SO,0,'calisma'),(KO,'kocluk',0),(KU,0,'alacati'),(BI,'birebir',0),(ET,0,'teras'),('Maarif ve 7. Sınıf<br>Denemesi ile <b>yılda<br>60+ Deneme Sınavı</b>','deneme',0)],
 '<b>Maarif Deneme Kulübü</b><span>Yılda 60+ Deneme Sınavı</span>',sol=1)
S1=[4,8,7,4,4,2,2,2,3,3,3,1,3,3,3,3,3,4,2,4];S2=[4,3,3,3,2,3,2,5,3,2,3,5,2,4,2,3,4,4,2,4]
def lig(ad,s): return '<div class="lg">'+''.join(f'<div class="y"><img src="gorsel/yayin/{ad}-{i+1:02d}.png"><b>{n} SERİ</b></div>' for i,n in enumerate(s))+'</div>'
deneme=f'''<section class="p d" style="left:{T+P}mm;width:{P}mm">
<div class="c c1"><div class="cb"><img src="gorsel/kartal.png"><div><h3>ŞAMPİYONLAR LİGİ</h3><h4>DENEME KULÜBÜ</h4></div><div class="n"><em>120</em>’den fazla<br>deneme</div></div>{lig('yks',S1)}<div class="not"><b>Ocak</b> ayına kadar <b>TYT</b>, <b>Şubat</b> sonrası <b>TYT-AYT</b> şeklinde uygulanmaktadır</div></div>
<div class="c c2"><div class="cb"><img src="gorsel/kartal.png"><div><h3>LGS PRO LİG</h3><h4>DENEME KULÜBÜ</h4></div><div class="n"><em>65</em>deneme<br>20 yayın</div></div>{lig('lgs',S2)}<div class="not"><b>20 farklı yayın</b>, toplam <b>65 deneme</b></div></div>
<div class="il"><div class="tel">0535 339 75 02<i></i>0533 095 10 81</div><div class="ad"><div>Cebeci Mah. Eski Edirne Asfaltı<br>No: 682 Kat: 3 - <b>SULTANGAZİ</b></div><i></i><div>Merkez Mah. Salih Paşa Cad. No: 15<br>Novi Baazar AVM - <b>GAZİOSMANPAŞA</b></div></div></div></section>'''
kg={'A':'../chatgpt/kapak-A-lobi.jpg','B':'../chatgpt/kapak-B-sinif.jpg'}[K]
kapak=f'''<section class="p kp" style="left:{T+2*P}mm;width:{P+T}mm"><img class="kg" src="{kg}">
<div class="kt"><b>BAHAT KURS</b><span>KURUMSAL TANITIM<br>KİTAPÇIĞI</span><i></i></div><div class="kl">{logo(15)}</div></section>'''
CSS='''@page{size:451.5mm 216mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font-family:Rubik;color:#16242B;-webkit-print-color-adjust:exact}
.sf{position:relative;width:451.5mm;height:216mm;overflow:hidden;page-break-after:always;background:#fff}.sf:last-child{page-break-after:auto}
.p{position:absolute;top:0;height:216mm;overflow:hidden;background:#F6F3EE}
.du,.da{position:absolute;left:0;width:100%}.du{top:0}.da{bottom:0}
.bas{position:absolute;top:11mm;color:#fff}h1{font-weight:800;font-size:12.4mm;line-height:1;letter-spacing:-.01em}h2{font-weight:500;font-size:5.4mm;line-height:1;margin-top:2.6mm}
.m{position:absolute;top:46mm;width:130.5mm;font-size:3.45mm;line-height:1.42;font-weight:400}
.grid{position:absolute;top:64.5mm;width:130.5mm;display:grid;grid-template-columns:repeat(3,1fr);gap:3.4mm;grid-auto-rows:34.6mm}
.k{background:#fff;border-radius:2.6mm;overflow:hidden;box-shadow:0 0 0 .25mm #0002;display:flex;flex-direction:column}
.g{height:18.6mm;flex:none;background:center/cover}.ik{background:var(--r);display:flex;align-items:center;justify-content:center}.ik svg{height:14.2mm;width:auto;stroke:#fff;stroke-width:.3}
.t{flex:1;display:flex;align-items:center;justify-content:center;text-align:center;font-size:3.5mm;line-height:1.22;font-weight:400}.t b{font-weight:700}
.s{position:absolute;top:178.5mm;width:130.5mm;height:11.6mm;border-radius:2.6mm;background:#fff;box-shadow:inset 0 0 0 .5mm var(--r);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.9mm;text-align:center;font-size:3.3mm;line-height:1.1}.s b{font-weight:800;font-size:4mm;color:var(--r)}
.alt{position:absolute;bottom:6mm}
.logo{display:flex;align-items:center;gap:1.5mm}.logo svg{height:100%;width:auto}.logo img{height:52%}
.d{background:#0E5A70;color:#fff}.c{position:absolute;left:0;right:0;padding:0 9mm}.c1{top:0;height:87mm;padding-top:10mm;background:#0E5A70}.c2{top:87mm;height:85mm;padding-top:7mm;background:#B4571C;border-top:1mm solid #fff}
.cb{display:flex;align-items:center;gap:3.5mm;height:15mm}.cb>img{height:15mm}.cb>div:nth-child(2){flex:1}h3{font-weight:800;font-size:6.3mm;line-height:1;white-space:nowrap}h4{font-weight:500;font-size:4.4mm;line-height:1;margin-top:1.6mm;letter-spacing:.06em}
.n{font-size:3.4mm;line-height:1.15;font-weight:500;display:grid;grid-template-columns:auto auto;align-items:center;column-gap:1.6mm}.n em{font-style:normal;font-weight:800;font-size:11mm;line-height:1;grid-row:1/3}
.lg{display:flex;flex-wrap:wrap;justify-content:center;gap:1.5mm;margin-top:3.4mm}.y{width:17.35mm;height:15.6mm;background:#fff;border-radius:1mm;overflow:hidden;display:flex;flex-direction:column}.y img{width:100%;height:11.5mm;object-fit:contain}.y b{flex:1;background:#16242B;color:#fff;font-size:2.65mm;font-weight:700;display:flex;align-items:center;justify-content:center;letter-spacing:.02em}
.not{text-align:center;font-size:3.4mm;margin-top:3mm;line-height:1.1}.not b{font-weight:700}
.il{position:absolute;top:172mm;bottom:0;left:0;right:0;background:#F6F3EE;color:#16242B;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4mm;padding:0 6mm 3mm}
.tel{font-weight:800;font-size:7.6mm;line-height:1;display:flex;align-items:center;gap:4mm;white-space:nowrap}.tel i{width:3mm;height:.9mm;background:#B4571C}
.ad{display:flex;gap:5mm;align-items:center;text-align:center;font-size:3.6mm;line-height:1.4;white-space:nowrap}.ad i{width:.5mm;height:10mm;background:#B4571C}.ad b{font-weight:700}
.kp{background:#0B4A5E}.kg{position:absolute;left:0;bottom:0;width:151.5mm}
.kt{position:absolute;left:14mm;top:20mm;color:#fff}.kt b{display:block;font-weight:800;font-size:16.5mm;line-height:1;letter-spacing:-.01em}.kt span{display:block;font-weight:400;font-size:8.6mm;line-height:1.24;margin-top:4mm}
.kl{position:absolute;left:0;right:3mm;bottom:11mm;display:flex;justify-content:center}'''
html=f'<!doctype html><html lang=tr><meta charset=utf-8><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800&display=block"><style>{CSS}</style><div class=sf>{s7}{deneme}{kapak}</div><div class=sf>{yks}{lgs}{s11}</div></html>'
open(f'brosur-{K}.html','w').write(html)
o=f'../cikti/Bahat-Tanitim-Brosuru-kapak-{K}.pdf'
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless','--allow-file-access-from-files','--no-pdf-header-footer','--virtual-time-budget=10000',f'--print-to-pdf={W}/{o}',f'file://{W}/brosur-{K}.html'],stderr=subprocess.DEVNULL,check=True)
d=fitz.open(o);mm=72/25.4;print(len(d),d[0].rect,sorted({f[3] for p in d for f in p.get_fonts()}))
for p in d:
    r=p.rect;p.set_trimbox(fitz.Rect(T*mm,T*mm,r.width-T*mm,r.height-T*mm))
d.saveIncr()
for i,n in enumerate(('dis','ic')):
    r=d[i].rect;d[i].get_pixmap(dpi=150,clip=fitz.Rect(T*mm,T*mm,r.width-T*mm,r.height-T*mm)).save(f'../cikti/onizleme-{K}-{n}.png')
