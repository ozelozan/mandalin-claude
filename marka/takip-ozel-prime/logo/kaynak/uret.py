"""Takip Prime logosu: orijinal gorselden olculen geometriyle SVG uretir.
Kullanim: python kaynak/uret.py   (fontTools gerekir)  -> cikti/*.svg"""
import math,os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
K=os.path.dirname(os.path.abspath(__file__)); C=os.path.join(K,'..','cikti')
LAC,ALT='#152E4C','#D4AC3A'
CX,CY=512,408.4; GI,GO=211.05,225.8; NI,NO=149.54,167.3
n=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
def pr(R,x,y):                      # noktayi R yaricapli daireye oturt
    d=math.hypot(x-CX,y-CY); return (CX+(x-CX)*R/d, CY+(y-CY)*R/d)
def yol(*seg):
    o=[]
    for i,s in enumerate(seg):
        if len(s)==2: o.append(('L' if i else 'M')+n(s[0])+' '+n(s[1]))
        else: R,sw,(x,y)=s; o.append(f'A{n(R)} {n(R)} 0 0 {sw} {n(x)} {n(y)}')
    return ''.join(o)+'Z'
O=lambda x,y:pr(NO,x,y); I=lambda x,y:pr(NI,x,y)
def halka(o1,i1,i2,o2,sw):          # altin yay: dis uc1, ic uc1, ic uc2, dis uc2
    return yol(pr(GO,*o1),pr(GI,*i1),(GI,sw,pr(GI,*i2)),pr(GO,*o2),(GO,1-sw,pr(GO,*o1)))
altin=[
 halka((497.2,183.3),(494.2,197.3),(301.2,387.4),(286.9,390.6),0),
 halka((529,183.3),(532.6,198.2),(722.3,390.3),(737,393.6),1),
 halka((286.9,423),(301.2,426.4),(491.4,618.7),(495,633.7),0),
 halka((737,426.1),(722.4,430.1),(529.6,618.9),(526.6,633.7),1),
 yol((511.8,346.6),(526.6,389.6),(571.2,389.6),(535,416.8),(547.8,458.3),(511.8,433.4),(476,458.6),(488.3,416.8),(452.4,389.6),(497,389.6)),
]
diken=lambda sx,sy:((CX+sx*113,CY+sy*123.4),(CX+sx*141.2,CY+sy*141),(CX+sx*123.8,CY+sy*112.6))
nw,ne,se,sw_=diken(-1,-1),diken(1,-1),diken(1,1),diken(-1,1)
lacivert=[
 # kuzey ibre + kuzeydogu yay
 yol((512,161),O(531.6,242.2),(NO,1,O(*ne[0])),ne[1],O(*ne[2]),(NO,1,O(678.2,387.8)),I(660.2,387.2),(NI,0,I(531.4,260.4)),(512,324)),
 # kuzeybati yay
 yol(O(492.8,242.2),(NO,0,O(*nw[0])),nw[1],O(*nw[2]),(NO,0,O(362,335)),I(381.8,335),(NI,1,I(491.2,260.4))),
 # bati ibre
 yol((264.8,408.6),O(345.6,389),(NO,1,O(356.9,345.6)),I(369.4,363.2),(NI,0,I(363.8,389)),(417.2,408.6)),
 # dogu ibre + guneydogu yay
 yol((759,408.2),(649.4,408.2),(645.7,423),I(660.2,428.4),(NI,1,I(533,556.5)),O(531.6,574.6),(NO,0,O(*se[0])),se[1],O(*se[2]),(NO,0,O(678.2,428.2))),
 # guneybati yay + guney ibre
 yol(O(345.9,428.4),(NO,0,O(*sw_[2])),sw_[1],O(*sw_[0]),(NO,0,O(493,574.7)),(512,654.4),(512,445.4),(479.2,470),(479.2,521.6),(498.8,536.2),I(492.6,556.6),(NI,1,I(363.9,429.4))),
 # T
 yol((371.2,346.5),(500.4,346.5),(489.6,379.2),(392.3,379.2)),
 yol((427.5,385.4),(461.7,410.6),(461.7,509.4),(427.5,482.9)),
 # P
 yol((523.5,346.5),(582.3,346.5),(55.8,1,(582.3,458.1)),(559.4,458.1),(548.5,425.4),(582.1,425.4),(23.1,0,(582.1,379.2)),(534.4,379.2)),
 yol((522.6,453),(556.4,477.2),(556.4,517.6),(522.6,543)),
]
def daire(cx,cy,r): return f'M{n(cx-r)} {n(cy)}a{n(r)} {n(r)} 0 1 1 {n(2*r)} 0a{n(r)} {n(r)} 0 1 1 {n(-2*r)} 0Z'
def yildiz(cx,cy,r,k=.40):
    p=[]
    for i in range(10):
        a=math.radians(-90+36*i); q=r if i%2==0 else r*k; p.append((cx+q*math.cos(a),cy+q*math.sin(a)))
    return yol(*p)
F={}
def harfler(font,taban,buyuk,yerler,tek=False):  # her harf, orijinaldeki yatay ortasina oturur
    if font not in F: F[font]=TTFont(os.path.join(K,'font',f'Montserrat-{font}.otf'))
    f=F[font]; gs=f.getGlyphSet(); cm=f.getBestCmap(); s=buyuk/f['OS/2'].sCapHeight; o=[]
    def gen(ch): b=BoundsPen(gs); gs[cm[ord(ch)]].draw(b); return b.bounds[2]-b.bounds[0]
    ort=sum(x1-x0 for _,x0,x1 in yerler)/sum(gen(c) for c,_,_ in yerler)  # satirin ortak en olcegi
    for ch,x0,x1 in yerler:
        g=cm[ord(ch)]; b=BoundsPen(gs); gs[g].draw(b); m=(b.bounds[0]+b.bounds[2])/2; e=(x1-x0)/(b.bounds[2]-b.bounds[0]) if tek else ort
        p=SVGPathPen(gs,ntos=n); gs[g].draw(TransformPen(p,(e,0,0,-s,(x0+x1)/2-m*e,taban))); o.append(p.getCommands())
    return o
BAS=[('T',190.12,248.12),('A',243.75,319.38),('K',325.25,389.12),('P',426.25,484.5),('P',521,579.25),('R',589.25,648.75),('M',689.25,765.88),('E',779.88,832.75)]
ORTA=list(zip('KOÇLUKVEÖZELDERS',(267.5,294.25,328,359.62,383.62,415.75,453.38,486.25,522.75,556.5,585.25,612.5,647.88,681.12,708.25,736.25),(292.38,324.12,354.12,379.38,408.38,440.25,481.88,507.12,553,580.5,606.62,632.38,675.38,702.5,732.12,758.62)))
ALTS=list(zip('BAŞARIVETAKİPMERKEZİ',(359.88,374.88,392,405.25,423.62,439.75,450.75,468.5,487.12,499.88,518.38,534.25,541.5,563.12,584.25,598.88,614.88,630.75,644.25,660),(374.38,391.88,405,422.12,437.12,443.12,467.12,480.62,500.88,516.38,532.75,537.88,554.88,581,596.88,612.25,629.25,643.12,658.12,663.62)))
def i_harf(x0,x1,ky):
    c=(x0+x1)/2
    return [daire(c,677.45,8.75),yol((x0,691.4),(x1,691.4),(x1,697+ky),(x0,711.6+ky)),yol((x1,703.8+ky),(x1,760.45),(x0,760.45),(x0,718.4+ky))]
baslik=harfler('Bold',760.45,69.05,BAS,True)+i_harf(395.4,411.9,0)+i_harf(658.4,674.95,0)
def yazi2(w): return harfler(w,815.1,29.35,ORTA)
def yazi3(w): return harfler(w,856.95,16.95,ALTS)
cizgi=[yol((190,800.4),(248.4,797.7),(248.4,803)),yol((834,800.4),(775,797.7),(775,803))]
yild=[yildiz(336.4,848.9,9.3),yildiz(687.2,848.9,9.3)]
def svg(ad,kutu,lac,alt,zemin=None,baslik_='Takip Prime'):
    x,y,w,h=kutu
    z=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{zemin}"/>\n' if zemin else ''
    g=lambda i,r,l:f'<g id="{i}" fill="{r}">\n'+''.join(f'<path d="{p}"/>\n' for p in l)+'</g>\n'
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" role="img" aria-label="{baslik_}">\n<title>{baslik_}</title>\n{z}'
    for i,(r,l) in {'lacivert':lac,'altin':alt}.items(): s+=g(i,r,l)
    open(os.path.join(C,ad),'w',encoding='utf-8').write(s+'</svg>\n')
W2,W3='SemiBold','SemiBold'
if __name__=='__main__':
    os.makedirs(C,exist_ok=True)
    tl=lacivert+baslik+yazi3(W3); ta=altin+yazi2(W2)+cizgi+yild
    B='#FFFFFF'
    svg('takip-prime-logo.svg',(170,141,684,741),(LAC,tl),(ALT,ta))
    svg('takip-prime-logo-koyu-zemin.svg',(170,141,684,741),(B,tl),(ALT,ta))
    svg('takip-prime-amblem.svg',(252,148.4,520,520),(LAC,lacivert),(ALT,altin))
    svg('takip-prime-amblem-koyu-zemin.svg',(252,148.4,520,520),(B,lacivert),(ALT,altin))
