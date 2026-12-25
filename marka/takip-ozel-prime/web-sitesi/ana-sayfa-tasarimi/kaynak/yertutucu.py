# Panelden değişen bilgilerin yer tutucuları. PHP eşi: yonetim-paneli/cekirdek/icerik.php (isle). İkisi aynı kalmalı.
# [[x]] metin · [[t:x]] telefon yazılışı · [[u:x]] adres çubuğu · [[j:x]] JSON metni · [[L:a,b]] dolu olanların JSON listesi
# [[h:x]] modülün ürettiği hazır HTML · [[?x]]…[[/x]] x doluysa · [[?=x]]…[[/x]] x ilk değerindeyse
import datetime,html,json,pathlib,re,urllib.parse
G=json.loads((pathlib.Path(__file__).resolve().parent/'panel-alanlari.json').read_text()); V0={a:b['deger'] for g in G for a,b in g['alanlar'].items()}
KOS=re.compile(r'\[\[\?(=?)(\w+)\]\](.*?)\[\[/\2\]\]',re.S); DEG=re.compile(r'\[\[(?:([tujLh]):)?(\w+(?:,\w+)*)\]\]')
js=lambda x:json.dumps(x,ensure_ascii=False).replace('<','\\u003C').replace('>','\\u003E')
AY='x Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık'.split(); GN='Pazartesi Salı Çarşamba Perşembe Cuma Cumartesi Pazar'.split()
ve=lambda l:', '.join(l[:-1])+' ve '+l[-1] if len(l)>1 else l[0]
def turet(v): # PHP eşi: yonetim-paneli/cekirdek/sinav.php (sinav_turet)
    v=dict(v); g=[datetime.date.fromisoformat(x) for x in sorted({v[f'sinav_gun{i}'] for i in (1,2,3)}-{''})]; sn=v['sinav_seans'].split(', '); sf=v['sinav_sinif'].split(', ')
    gu=[str(d.day) for d in g]; ay=[AY[d.month] for d in g]; ard=len(g)>1 and (g[-1]-g[0]).days==len(g)-1; b1,_,b2=v['sinav_burs'].partition(' ')
    sa=lambda d,s,ek=0:(datetime.datetime(d.year,d.month,d.day,int(s[:2]),int(s[3:]))+datetime.timedelta(hours=ek)).isoformat()+'+03:00'
    kap='' if v['sinav_acik'] else '1'
    v.update(sinav_tarih=ve([f'{a} {b}' for a,b in zip(gu,ay)]) if len(set(ay))>1 else (f'{gu[0]}-{gu[-1]}' if ard else ve(gu))+' '+ay[0],sinav_yil=str(g[0].year),sinav_gunad=ve(list(dict.fromkeys(GN[d.weekday()] for d in g))),
     sinav_adet=str(len(sn)),sinav_saatler=ve(sn),sinav_siniflar=ve([x.split('.')[0] for x in sf])+'. sınıf',sinav_b1=b1,sinav_b2=b2,sinav_bas=sa(g[0],sn[0]),sinav_son=sa(g[-1],sn[-1],2),sinav_kapali=kap,
     sinav_bitis='2000-01-01T00:00:00+03:00' if kap else sa(g[-1],'00.00',24),
     sinav_secim=''.join(f'<div class="gs" style="--n:{len(sn)}"><b>{a} {b}<small>{GN[d.weekday()]}</small></b>'+''.join(f'<label><input type="radio" name="seans" value="{a} {b} {GN[d.weekday()]}, {x}" required><span>{x}</span></label>' for x in sn)+'</div>' for d,a,b in zip(g,gu,ay)),
     sinav_sinifsec=''.join(f'<option>{html.escape(x)}</option>' for x in sf))
    return v
V=turet(V0)
def isle(t,v=V):
    while KOS.search(t): t=KOS.sub(lambda m:m[3] if (v[m[2]]==V[m[2]] if m[1] else v[m[2]]) else '',t)
    def f(m):
        s,a=m[1],m[2]
        if s=='L': return js([v[x] for x in a.split(',') if v[x]]).replace('", "','","')
        x=v[a]
        return {'t':lambda:f'0{x[:3]} {x[3:6]} {x[6:8]} {x[8:]}','u':lambda:urllib.parse.quote(x,safe=''),'j':lambda:js(x)[1:-1],'h':lambda:x}.get(s,lambda:html.escape(x,quote=True))()
    t=DEG.sub(f,t); assert not re.search(r'\[\[[?/]',t); return t
