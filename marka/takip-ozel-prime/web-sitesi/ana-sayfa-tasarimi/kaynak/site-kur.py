# Yayın sürümü: aynı kaynaktan her sayfayı ayrı adresle, Google'a uygun olarak ../../site/ altına yazar.
# Ayarlar seo.json; sınav bilgisi sinav.json. ../../site/ her çalıştırmada baştan üretilir, elle düzenlenmez.
import re,json,html,shutil,hashlib,pathlib,sys,datetime
sys.dont_write_bytecode=True; k=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(k))
import ic
from yertutucu import isle
from PIL import Image
L=k.parents[2]/'logo/cikti'; O=k.parents[1]/'site'; A=O/'assets'; SEO=ic.SEO; P=SEO['sayfalar']; U=SEO['adres']; n=ic.N; CANLI=SEO['yayinda']
assert set(P)-{''}==set(ic.S),set(P)^set(ic.S)
assert O.name=='site'; shutil.rmtree(O,ignore_errors=True); A.mkdir(parents=True)
svg=lambda x:re.sub(r'\bid="[^"]*"','',re.sub(r'<\?xml.*?\?>|<!--.*?-->','',(L/x).read_text(),flags=re.S)).strip()
ve=lambda L:', '.join(L[:-1])+' ve '+L[-1] if len(L)>1 else L[0]; b1,_,b2=n['burs'].partition(' ')
DEG={'LOGO':svg('takip-prime-logo-yatay.svg'),'LOGOK':svg('takip-prime-logo-yatay-koyu-zemin.svg'),'AMBLEM':svg('takip-prime-amblem-koyu-zemin.svg').replace('role="img"','aria-hidden="true"').replace('aria-label="Takip Prime"',''),
 'BITIS':n['bitis'],'BAS':n['baslangic'],'SNF':ic.SNF,'TARIH':n['tarih'],'GUN':ve([g[1] for g in n['gunler']]),'SN':str(len(n['seanslar'])),'SAAT':ve(n['seanslar']),'B1':b1,'B2':b2,'HARITA':(k/'harita.svg').read_text(),'IKON':''}
def dol(t):
    for a,b in DEG.items(): t=t.replace(f'@@{a}@@',b)
    return t
def sablon(y,t):
    # panel kaydedince sayfalar bu şablonlardan yeniden yazılır
    if y.endswith('.html'): f=O/'yonetim/sablon'/('s--'+y.replace('/','--')); f.parent.mkdir(parents=True,exist_ok=True); f.write_text(t,encoding='utf-8')
yaz=lambda y,t:((O/y).parent.mkdir(parents=True,exist_ok=True),(O/y).write_text(isle(t),encoding='utf-8'),sablon(y,t))
yol=lambda s:'/'+P[s]['url']+'/' if s else '/'
tek=lambda s:re.sub(r'/\*TEK\*/.*?/\*SON\*/\n?','',s,flags=re.S)
# --- kaynak
t=(k/'ana-sayfa.html').read_text(); css=re.search(r'<style>(.*?)</style>',t,re.S)[1].replace('@@ICCSS@@',(k/'ic.css').read_text())
js=re.search(r'<script>(.*?)</script>',t,re.S)[1].replace('@@ICJS@@',(k/'ic.js').read_text())
js=re.sub(r'(?m)^//.*\n','',tek(js)).replace('@@BITIS@@',n['bitis']).replace('@@BAS@@',n['baslangic'])
for y in ('kocluk','ozel-ders','sinif','hafta'): js=js.replace(f"'{y}']",f"'{yol(y)}']")
js=js.replace('href="#/${y[3]}"','href="${y[3]}"')+"\n// hizmet sayfasından gelince formda o hizmet seçili olsun\n{const h=new URLSearchParams(location.search).get('hizmet'),g=document.getElementById('g-hiz');if(h&&g&&[...g.options].some(o=>o.text===h))g.value=h}\n"
assert '#/' not in js and '@@' not in js,re.findall(r'.{30}(?:#/|@@).{20}',js)
govde=re.search(r'<body>(.*)<script>',t,re.S)[1]; bas,ana,son=re.match(r'(.*?)(<main.*?</main>)\s*@@IC@@(.*)',govde,re.S).groups()
son=re.sub(r'(<div class="son">).*?(</div>)',rf'\1© {datetime.date.today().year} Takip Prime. Tüm hakları saklıdır.\2',son)
# --- varlıklar
def koy(ad,veri):
    h=hashlib.sha1(veri).hexdigest()[:8]; a,b=ad.rsplit('.',1); f=f'{a}.{h}.{b}'; (A/f).write_bytes(veri); return '/assets/'+f
_i=k.parents[3]/'mandalin-ajans/site-imzasi'; _c,_h=re.match(r'<style>(.*?)</style>\s*(.*)',(_i/'imza.html').read_text(),re.S).groups(); css+='\n'+_c
son=son.replace('@@IMZA@@',_h.replace('@@MANDALIN@@',koy('mandalin-ajans.webp',(_i/'mandalin-logo-168.webp').read_bytes())).replace('<img ','<img loading="lazy" '))
CSS=koy('site.css',css.encode()); JS=koy('site.js',js.strip().encode())
F={}
import io
for p in sorted((k/'foto').glob('*.*')):
    if p.suffix not in('.jpg','.webp'): continue
    im=Image.open(p); im=im.convert('RGBA' if 'A' in im.getbands() else 'RGB'); S=[]
    for w in sorted({w for w in (480,800,im.width) if w<=im.width}):
        b=io.BytesIO(); im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(b,'WEBP',quality=80,method=6); S.append((koy(f'{p.stem}-{w}.webp',b.getvalue()),w))
    F[p.stem]=(im.size,S)
for x in ('favicon.svg','favicon.ico','favicon-48.png','icon-192.png','icon-512.png','apple-touch-icon.png','paylasim.jpg'): shutil.copy(k/'simge'/x,O/x)
yaz('site.webmanifest',json.dumps({'name':'Takip Prime','short_name':'Takip Prime','lang':'tr','start_url':'/','display':'browser','background_color':'#ffffff','theme_color':'#152E4C','icons':[{'src':f'/icon-{s}.png','sizes':f'{s}x{s}','type':'image/png'} for s in (192,512)]},ensure_ascii=False,indent=1))
def foto(h,menu=False):
    say=[0]
    def f(m):
        a=m[0]; ad=re.search(r'data-f="([^"]+)"',a)[1]; (w,hh),S=F[ad]; alt=re.search(r'alt="([^"]*)"',a)[1]; st=re.search(r' style="[^"]*"',a); cl=re.search(r' class="[^"]*"',a)
        say[0]+=1; ilk=say[0]==1 and not menu
        if not menu and (not alt or len(alt)<12): alt=SEO['foto'].get(ad,alt)
        sz='260px' if menu else '100vw' if ilk else '(max-width:1020px) 100vw, 50vw'
        return f'<img{cl[0] if cl else ""} src="{S[min(1,len(S)-1)][0]}" srcset="{", ".join(f"{u} {x}w" for u,x in S)}" sizes="{sz}" width="{w}" height="{hh}" alt="{alt}"{st[0] if st else ""} '+('fetchpriority="high">' if ilk else 'loading="lazy" decoding="async">')
    return re.sub(r'<img [^>]*data-f=[^>]*>',f,h)
def bag(h):
    def f(m):
        a=m[0]; s=re.search(r'href="#/([^"]*)"',a)[1]; assert s in P,s; u=yol(s); hz=re.search(r' data-h="([^"]*)"',a); g=re.search(r' data-git="([^"]*)"',a)
        if hz: u+='?hizmet='+re.sub(' ','+',hz[1])+'#af'
        if g: u+='#'+g[1]
        a=re.sub(r' data-(h|git)="[^"]*"','',a); return re.sub(r'href="#/[^"]*"',f'href="{u}"',a)
    return re.sub(r'<a [^>]*href="#/[^>]*>',f,h)
def menu(s):
    b=bas
    for m in re.findall(r'<div class="em" data-k="([^"]+)"><button',bas):
        if s in m.split(): b=b.replace(f'data-k="{m}"><button',f'data-k="{m}"><button aria-current="true"')
    q=s.split('/')[0]
    if q: b=re.sub(rf'(<nav id="nav">.*)(</nav>)',lambda m:re.sub(rf'\n?(<a(?: class="b")? href="#/{q}")(?=[ >][^>]*>[^<])',r'\1 aria-current="page"',m[1])+m[2],b,flags=re.S)
    return b
# --- yapısal veri
KUR={'@type':['EducationalOrganization','LocalBusiness'],'@id':U+'/#kurum','name':'Takip Prime','alternateName':'Takip Özel Öğretim Kursu','url':U+'/','logo':U+'/icon-512.png','image':U+'/paylasim.jpg','telephone':'+90[[telefon]]','email':'[[j:eposta]]',
 'address':{'@type':'PostalAddress','streetAddress':'[[j:adres1]] [[j:adres2]]','postalCode':'[[posta]]','addressLocality':'Bakırköy','addressRegion':'İstanbul','addressCountry':'TR'},
 'geo':{'@type':'GeoCoordinates','latitude':40.9793745,'longitude':28.8814547},'hasMap':html.unescape(ic.YOL.split('"')[0]),'areaServed':{'@type':'AdministrativeArea','name':'Bakırköy, İstanbul'},
 'sameAs':'[[L:instagram,facebook,youtube,tiktok,linkedin]]'}
AD=lambda s:'Ana sayfa' if not s else re.search(r'data-t="([^"]*)"',ic.S[s])[1]
UST=lambda s:['blog'] if s.startswith('blog/') else ['model'] if s in ic.H else ['hakkimizda'] if s in('kadro','galeri') else []
def ld(s,bsl,acik):
    u=U+yol(s); g=[KUR] if s in('','iletisim','hakkimizda') else []
    if not s: g.append({'@type':'WebSite','@id':U+'/#site','url':U+'/','name':'Takip Prime','inLanguage':'tr-TR','publisher':{'@id':U+'/#kurum'}})
    else: g.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i,'name':AD(x),'item':U+yol(x)} for i,x in enumerate(['']+UST(s)+[s],1)]})
    kr={'@type':'EducationalOrganization','@id':U+'/#kurum','name':'Takip Prime','url':U+'/'}
    if P[s].get('hizmet'): g.append({'@type':'Service','name':P[s]['hizmet'],'description':acik,'url':u,'areaServed':'Bakırköy, İstanbul','provider':kr})
    if s.startswith('blog/'):
        b=next(x for x in ic.B if 'blog/'+x[0]==s); x={'@type':'BlogPosting','headline':b[1],'description':acik,'mainEntityOfPage':u,'inLanguage':'tr-TR','image':U+F[b[3]][1][-1][0],'author':kr,'publisher':dict(kr,logo={'@type':'ImageObject','url':U+'/icon-512.png'})}
        if SEO['blog_yayin_tarihi']: x['datePublished']=SEO['blog_yayin_tarihi']
        g.append(x)
    if s=='bursluluk': g.append({'@type':'EducationEvent','name':f'Takip Prime Bursluluk ve Kabul Sınavı {n["yil"]}','description':acik,'startDate':n['baslangic'],'endDate':n['bitis'][:10]>'' and (datetime.datetime.fromisoformat(n['bitis'])-datetime.timedelta(hours=5)).isoformat(),'eventAttendanceMode':'https://schema.org/OfflineEventAttendanceMode','eventStatus':'https://schema.org/EventScheduled','image':U+'/paylasim.jpg','isAccessibleForFree':True,'location':{'@type':'Place','name':'Takip Prime, [[j:bina]]','address':KUR['address']},'organizer':kr,'offers':{'@type':'Offer','price':0,'priceCurrency':'TRY','url':u,'availability':'https://schema.org/InStock'}})
    h=json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    h=re.sub(r'"(\[\[L:[^"]*\]\])"',r'\1',h); return re.sub(r'"geo":\{[^}]*\},',lambda m:'[[?=harita]]'+m[0]+'[[/harita]]',h)
def kafa(s,bsl,acik,ix,yer):
    e=lambda x:html.escape(x,quote=True); u=U+yer
    return f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(bsl)}</title>
<meta name="description" content="{e(acik)}">
<meta name="robots" content="{'index,follow,max-image-preview:large' if ix else 'noindex,follow'}">
'''+(f'<link rel="canonical" href="{u}">\n' if s is not None else '')+(f'<meta name="google-site-verification" content="{SEO["google_dogrulama"]}">\n' if SEO['google_dogrulama'] and s=='' else '')+f'''<meta property="og:type" content="{'article' if s and s.startswith('blog/') else 'website'}"><meta property="og:site_name" content="Takip Prime"><meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{e(bsl)}"><meta property="og:description" content="{e(acik)}"><meta property="og:url" content="{u}">
<meta property="og:image" content="{U}/paylasim.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Takip Prime: Bakırköy’de koçluk, özel ders ve 8 kişilik sınıflar"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><meta name="theme-color" content="#152E4C">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&amp;family=Montserrat:wght@600;700;800&amp;display=swap">
<link rel="stylesheet" href="{CSS}">
'''+(f'<script type="application/ld+json">{ld(s,bsl,acik)}</script>\n' if s is not None else '')+'</head><body>\n'
def kur(s,m,bsl,acik,ix,yer):
    fr=re.search(r' data-form="([^"]*)"',m); af=''
    if fr and fr[1]: af=ic.AF.replace(' hidden>','>',1).replace('<h2 id="afb"></h2>',f'<h2 id="afb">{fr[1]}</h2>')
    m=re.sub(r'<main(?:"[^"]*"|[^">])*>','<main id="ust" class="pg">',m,count=1)
    h=kafa(s,bsl,acik,ix,yer)+foto(bag(dol(menu(s or ''))),True)+foto(bag(dol(m)))+foto(bag(dol(af)),True)+foto(bag(dol(son)),True)+f'<script src="{JS}" defer></script></body></html>\n'
    assert '@@' not in h and 'data-f=' not in h and 'href="#/' not in h,(s,re.findall(r'.{20}@@.{20}',h)[:2]); return h
d=lambda x:x.replace('@YIL@',str(n['yil'])).replace('@TARIH@',n['tarih']).replace('@SNF@',ic.SNF).replace('@BURS@',n['burs'])
eksik=[]; H=[]
for s,p in P.items():
    ix=CANLI and p.get('index',True); m=ana if not s else ic.S[s]; h=kur(s,m,d(p['baslik']),d(p['aciklama']),ix,yol(s)); yaz(yol(s)[1:]+'index.html',h)
    if p.get('index',True): H.append(s)
    for x,y in (('Taslak metin','taslak yasal metin'),('Ad Soyad<','öğretmen adları'),('<mark>','doldurulacak çerez bilgisi')):
        if x in h: eksik.append(f'{yol(s)}: {y}')
if not SEO['form_adresi'] or 'tasarım örneği' in js: eksik.append('formlar bir yere bağlı değil')
if CANLI and eksik: shutil.rmtree(O); sys.exit('YAYINA HAZIR DEĞİL:\n- '+'\n- '.join(eksik))
yaz('404.html',kur(None,'<main>'+ic.bas('','','Bu sayfa taşınmış olabilir.','Aradığınız adresi bulamadık. Ana sayfadan devam edebilir ya da bizi arayabilirsiniz.',ek='<div class="dg" style="margin-top:32px"><a class="b" href="#/">Ana sayfaya dönün</a></div>').replace('<span></span></nav>','<span>Sayfa bulunamadı</span></nav>')+'</main>','Sayfa bulunamadı | Takip Prime','Aradığınız sayfa bulunamadı.',False,'/404.html'))
yaz('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{U}{yol(s)}</loc></url>\n' for s in H)+'</urlset>\n')
yaz('robots.txt',f'User-agent: *\nAllow: /\n\nSitemap: {U}/sitemap.xml\n')
yaz('.htaccess',('' if CANLI else '# Yayın öncesi: Google eklemesin\n<IfModule mod_headers.c>\nHeader set X-Robots-Tag "noindex"\n</IfModule>\n\n')+'''Options -Indexes
ErrorDocument 404 /404.html
DirectorySlash On
AddType application/manifest+json .webmanifest
AddType image/webp .webp
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteRule ^\\.well-known/ - [L]
# tek adres: https ve www'siz
RewriteCond %{HTTPS} !=on [OR]
RewriteCond %{HTTP_HOST} ^www\\. [NC]
RewriteRule ^ https://takipprime.com%{REQUEST_URI} [R=301,L]
RewriteCond %{THE_REQUEST} \\s/+(.*/)?index\\.html[\\s?]
RewriteRule ^ /%1 [R=301,L]
</IfModule>
<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript text/javascript image/svg+xml application/json application/manifest+json application/xml
</IfModule>
<IfModule mod_headers.c>
Header set X-Content-Type-Options "nosniff"
Header set Referrer-Policy "strict-origin-when-cross-origin"
<FilesMatch "\\.[0-9a-f]{8}\\.(css|js|webp)$">
Header set Cache-Control "public, max-age=31536000, immutable"
</FilesMatch>
<FilesMatch "\\.html$">
Header set Cache-Control "no-cache"
</FilesMatch>
</IfModule>
''')
import importlib; importlib.import_module('panel-kur').panel(O,'/home/ajansman/takip-veri')
(k/'eski-site-yonlendirme.htaccess').write_text('''# takipozelogretim.com kök klasörüne konur; takipprime.com yayına alındıktan SONRA.
# Kalıcı yönlendirme (301): Google eski sitenin birikimini yeni siteye aktarır. Alan adı ve SSL en az 1 yıl açık kalmalı.
RewriteEngine On
RewriteRule ^\\.well-known/ - [L]
RewriteRule ^ https://takipprime.com/ [R=301,L]
''')
print(len(P),'sayfa,',len(H),"site haritasında,",sum(f.stat().st_size for f in O.rglob('*') if f.is_file())//1024,'KB,','YAYINDA' if CANLI else 'noindex'); print('Yayın öncesi eksikler:',*eksik,sep='\n- ')
