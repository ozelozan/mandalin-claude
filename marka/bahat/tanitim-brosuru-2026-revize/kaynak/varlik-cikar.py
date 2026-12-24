# 17 Eylül 2026 broşür PDF'inden beyaz logo ve ikonları vektör (SVG) olarak çıkarır.
import fitz,sys,os
d=fitz.open(sys.argv[1]); out=sys.argv[2]
def path(g,ox,oy):
    s='';cur=None
    for it in g['items']:
        if it[0]=='l': pts=[it[1],it[2]];cmd='L'
        elif it[0]=='c': pts=[it[1],it[2],it[3],it[4]];cmd='C'
        elif it[0]=='re':
            r=it[1];s+=f'M{r.x0-ox:.3f} {r.y0-oy:.3f}H{r.x1-ox:.3f}V{r.y1-oy:.3f}H{r.x0-ox:.3f}Z';cur=None;continue
        elif it[0]=='qu':
            q=it[1];s+='M'+'L'.join(f'{p.x-ox:.3f} {p.y-oy:.3f}' for p in (q.ul,q.ur,q.lr,q.ll))+'Z';cur=None;continue
        a=pts[0]
        if cur is None or abs(cur.x-a.x)+abs(cur.y-a.y)>.001: s+=f'M{a.x-ox:.3f} {a.y-oy:.3f}'
        s+=cmd+' '.join(f'{p.x-ox:.3f} {p.y-oy:.3f}' for p in pts[1:]);cur=pts[-1]
    return s+'Z'
def kaydet(ad,page,rect,color='#fff',skip=None):
    r=fitz.Rect(rect);b=''
    for g in d[page].get_drawings():
        f=g.get('fill')
        if f and min(f)>.98 and r.contains(g['rect']) and g['rect'].width<r.width*.98:
            b+=f'<path fill-rule="{"evenodd" if g.get("even_odd") else "nonzero"}" d="{path(g,r.x0,r.y0)}"/>'
    open(f'{out}/{ad}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {r.width:.2f} {r.height:.2f}" fill="{color}">{b}</svg>')
kaydet('logo-beyaz',1,(964.4,517,1104,549.9))
for ad,(x,y) in dict(saat=(508,167.5),sinif=(629.5,167.5),kitap=(751.5,167.5),kocluk=(508,287.5),birebir=(629.5,287.5),mahsus=(751.5,287.5),soru=(508,409),etkinlik=(629.5,409),deneme=(751.5,409)).items():
    kaydet('i-'+ad,0,(x-11,y-11,x+11,y+11))
# atölye ikonu (YKS sayfası) ve kapaktaki kitap-el
W=1262.83/2000
kaydet('i-atolye',0,(531*W-11,264*W-11,531*W+11,264*W+11))
kaydet('i-kartal',0,(338*W-12,454*W-12,338*W+12,454*W+12))
kaydet('kartal',1,(795*W,30*W,920*W,132*W)); kaydet('kitap-el',1,(1420*W,76*W,1578*W,198*W))
kaydet('kupa',1,(972*W,370*W,1030*W,456*W))
