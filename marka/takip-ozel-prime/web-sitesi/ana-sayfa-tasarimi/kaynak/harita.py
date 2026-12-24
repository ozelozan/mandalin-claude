# OpenStreetMap verisi (api 0.6 map.json) -> marka renklerinde konum haritası: harita.py osm.json harita.svg
import sys,json,math
d=json.load(open(sys.argv[1]))['elements']; N={e['id']:(e['lon'],e['lat']) for e in d if e['type']=='node'}
W,H=1000,820; B=(28.8755,40.9755,28.8875,40.9830); k=W/(B[2]-B[0]); ky=k/math.cos(math.radians(40.979))
P=lambda l,a:(round((l-B[0])*k,1),round((B[3]-a)*ky,1)); yol=lambda w:[P(*N[n]) for n in w['nodes'] if n in N]
D=lambda p,z='':'M'+'L'.join(f'{x:g} {y:g}' for x,y in p)+z
L={i:[] for i in 'park bina kucuk orta buyuk ray deniz'.split()}; ist=None; el=None
for w in d:
    t=w.get('tags',{})
    if w['type']!='way': continue
    p=yol(w); h=t.get('highway')
    if len(p)<2 or not any(-80<x<W+80 and -80<y<H+80 for x,y in p): continue
    if t.get('natural')=='coastline': L['deniz'].append(D(p)+f'L1400 1100L100 1100Z')
    elif t.get('leisure') in('park','garden','pitch'): L['park'].append(D(p,'Z'))
    elif 'building' in t:
        if t.get('name')=='Ofis Karat Bakırköy': el=D(p,'Z')
        else: L['bina'].append(D(p,'Z'))
    elif t.get('railway')=='rail': L['ray'].append(D(p))
    elif h in('trunk','primary','secondary'): L['buyuk'].append(D(p))
    elif h=='tertiary': L['orta'].append(D(p))
    elif h in('residential','living_street','unclassified','pedestrian'): L['kucuk'].append(D(p))
j=lambda n:''.join(L[n]); x,y=P(28.8814547,40.9793745); sx,sy=P(28.8810386,40.9817239)
T=lambda x,y,s,r=0,c='#51606F',f=17:f'<text x="{x}" y="{y}" transform="rotate({r} {x} {y})" fill="{c}" font-size="{f}" font-weight="600" text-anchor="middle" stroke="#fff" stroke-width="5" paint-order="stroke">{s}</text>'
o=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Takip Prime konumu: Karat Bakırköy, Yenimahalle" font-family="Figtree,Arial,sans-serif"><rect width="{W}" height="{H}" fill="#EFEDE4"/><g fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="{j('deniz')}" fill="#BFD6E6"/><path d="{j('park')}" fill="#D9E4D2"/><path d="{j('bina')}" fill="#E2DFD3"/><path d="{j('kucuk')}" stroke="#fff" stroke-width="9"/><path d="{j('orta')}" stroke="#fff" stroke-width="14"/><path d="{j('buyuk')}" stroke="#F5DC93" stroke-width="16"/><path d="{j('ray')}" stroke="#8b97a5" stroke-width="3" stroke-dasharray="10 7"/></g>{T(345,474,'İstanbul Caddesi',-3)}{T(790,730,'Marmara Denizi',0,'#3F6685',19).replace('stroke="#fff"','stroke="none"')}<path d="{el}" fill="#152E4C"/>
<circle cx="{sx}" cy="{sy}" r="13" fill="#fff" stroke="#152E4C" stroke-width="5"/>{T(sx,sy-26,'Yenimahalle Marmaray',0,'#152E4C',19)}
<path d="M{x} {y}c-9-20-34-38-34-66a34 34 0 0 1 68 0c0 28-25 46-34 66z" fill="#F3C94F" stroke="#152E4C" stroke-width="5"/><circle cx="{x}" cy="{y-66}" r="12" fill="#152E4C"/><g transform="translate({x+48} {y-92})"><rect width="232" height="58" rx="14" fill="#152E4C"/><text x="20" y="26" fill="#fff" font-size="22" font-weight="700">Takip Prime</text><text x="20" y="48" fill="#F3C94F" font-size="18" font-weight="600">Karat Bakırköy, Kat 5</text></g>
</svg>'''
open(sys.argv[2],'w').write(o); print(len(o)//1024,'KB',(x,y),(sx,sy))
