# Kurumun onayına sunulan kopya: ../../site/ → ../../onizleme/ (mandalinajans.com/takipprime altında çalışır). Önce site-kur.py çalıştırılır.
import pathlib,re,shutil,sys
sys.dont_write_bytecode=True
k=pathlib.Path(__file__).resolve().parent; S=k.parents[1]/'site'; O=k.parents[1]/'onizleme'; T='/takipprime'
assert O.name=='onizleme'; shutil.rmtree(O,ignore_errors=True); shutil.copytree(S,O)
for x in ('robots.txt','sitemap.xml'): (O/x).unlink()
kok=lambda s:re.sub(r'((?:href|src|action|srcset)="|, )/(?!/)',rf'\1{T}/',s)
for f in O.rglob('*.html'):
    h=f.read_text(); assert 'content="noindex' in h,f
    h=re.sub(r'<link rel="canonical"[^>]*>\n','',h); h=re.sub(r'<script type="application/ld\+json">.*?</script>\n','',h,flags=re.S)
    h=h.replace('<meta property="og:url" content="https://takipprime.com','<meta property="og:url" content="https://www.mandalinajans.com'+T)
    h=re.sub(r'<(?:a|link|script|img)\b[^>]*>',lambda m:kok(m[0]),h)
    h=h.replace('<output></output></form>','<p style="margin-top:12px;font-size:15px">Bu bir ön izlemedir, gönderdiğiniz bilgiler deneme olarak kaydedilir.</p><output></output></form>'); f.write_text(h)
for f in O.rglob('*.js'): f.write_text(re.sub(r"'/(?=[a-z0-9-]+/')",f"'{T}/",f.read_text()))
for f in O.rglob('*.css'): f.write_text(re.sub(r'url\((["\']?)/(?!/)',rf'url(\1{T}/',f.read_text()))
m=O/'site.webmanifest'; m.write_text(m.read_text().replace('"src": "/',f'"src": "{T}/').replace('"start_url": "/"',f'"start_url": "{T}/"'))
import importlib; importlib.import_module('panel-kur').panel(O,'/home/ajansman/takip-veri-onizleme')
# RewriteEngine yok: üst klasörün https/www kuralları geçerli kalsın
(O/'.htaccess').write_text(f'Options -Indexes\nErrorDocument 404 {T}/404.html\nAddType application/manifest+json .webmanifest\nAddType image/webp .webp\n<IfModule mod_headers.c>\nHeader set X-Robots-Tag "noindex, nofollow"\nHeader set Cache-Control "no-cache"\n</IfModule>\n')
kal=[(str(f.relative_to(O)),x) for f in O.rglob('*') if f.suffix in('.html','.js','.css') for x in re.findall(r'''(?:href=|src=|url\(|'|")["']?/(?!takipprime/|/)[a-z0-9][^"') ]*''',f.read_text())]
print(sum(1 for _ in O.rglob('*.html')),'sayfa; köke giden bağlantı:',kal[:8] or 'yok')
