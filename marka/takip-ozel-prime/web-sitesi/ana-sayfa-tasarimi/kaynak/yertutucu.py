# Panelden değişen bilgilerin yer tutucuları. PHP eşi: yonetim-paneli/cekirdek/icerik.php (isle). İkisi aynı kalmalı.
# [[x]] metin · [[t:x]] telefon yazılışı · [[u:x]] adres çubuğu · [[j:x]] JSON metni · [[L:a,b]] dolu olanların JSON listesi
# [[?x]]…[[/x]] x doluysa · [[?=x]]…[[/x]] x ilk değerindeyse
import html,json,pathlib,re,urllib.parse
G=json.loads((pathlib.Path(__file__).resolve().parent/'iletisim.json').read_text()); V={a:b['deger'] for g in G for a,b in g['alanlar'].items()}
KOS=re.compile(r'\[\[\?(=?)(\w+)\]\](.*?)\[\[/\2\]\]',re.S); DEG=re.compile(r'\[\[(?:([tujL]):)?(\w+(?:,\w+)*)\]\]')
js=lambda x:json.dumps(x,ensure_ascii=False).replace('<','\\u003C').replace('>','\\u003E')
def isle(t,v=V):
    t=KOS.sub(lambda m:m[3] if (v[m[2]]==V[m[2]] if m[1] else v[m[2]]) else '',t)
    def f(m):
        s,a=m[1],m[2]
        if s=='L': return js([v[x] for x in a.split(',') if v[x]]).replace('", "','","')
        x=v[a]
        return {'t':lambda:f'0{x[:3]} {x[3:6]} {x[6:8]} {x[8:]}','u':lambda:urllib.parse.quote(x,safe=''),'j':lambda:js(x)[1:-1]}.get(s,lambda:html.escape(x,quote=True))()
    t=DEG.sub(f,t); assert not re.search(r'\[\[[?/]',t); return t
