# takipprime.com "yapım aşamasında" sayfası → ../site/ (yüklenecek klasör). Çalıştır: python3 kur.py
import pathlib,re,shutil
K=pathlib.Path(__file__).resolve().parent; W=K.parents[1]; O=K.parent/'site'; S=W/'ana-sayfa-tasarimi/kaynak/simge'
logo=re.sub(r'<\?xml.*?\?>|<!--.*?-->','',(W.parent/'logo/cikti/takip-prime-logo-koyu-zemin.svg').read_text(),flags=re.S).strip().replace('<svg ','<svg role="img" aria-label="Takip Prime, Koçluk ve Özel Ders" ',1)
imza=(W.parents[1]/'mandalin-ajans/site-imzasi/imza.html').read_text().replace('@@MANDALIN@@','/mandalin-ajans.webp')
harita='https://www.google.com/maps/search/?api=1&amp;query=Ofis+Karat+Bak%C4%B1rk%C3%B6y%2C+General+Kani+Elitez+Sokak+No%3A1%2C+Bak%C4%B1rk%C3%B6y'
O.mkdir(exist_ok=True)
(O/'index.html').write_text(f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Takip Prime | Bakırköy Koçluk ve Özel Ders</title>
<meta name="description" content="Takip Özel Öğretim Kursu artık Takip Prime. Yeni sitemiz yapım aşamasında; bize telefonla, WhatsApp'tan ya da Bakırköy'deki yeni adresimizden ulaşabilirsiniz.">
<link rel="canonical" href="https://takipprime.com/"><meta name="theme-color" content="#152E4C">
<meta property="og:title" content="Takip Prime"><meta property="og:description" content="Yeni sitemiz yapım aşamasında, en kısa sürede hizmetinizde."><meta property="og:image" content="https://takipprime.com/paylasim.jpg"><meta property="og:url" content="https://takipprime.com/"><meta property="og:locale" content="tr_TR"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&amp;family=Montserrat:wght@700;800&amp;display=swap">
<style>
*{{box-sizing:border-box}}body{{margin:0;min-height:100vh;min-height:100svh;display:flex;flex-direction:column;background:#152E4C;color:#fff;font:18px/1.6 Figtree,Arial,sans-serif}}a{{color:inherit}}
main{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:56px 24px;gap:40px}}
.logo{{width:min(300px,70vw)}}.logo svg{{display:block;width:100%;height:auto}}
h1{{margin:0;font:800 clamp(32px,5vw,56px)/1.12 Montserrat,Arial,sans-serif;letter-spacing:-.02em;text-wrap:balance}}h1 em{{font-style:normal;color:#F3C94F}}
p{{margin:16px auto 0;max-width:560px;color:#C9D3DF;text-wrap:balance}}
.d{{display:flex;flex-wrap:wrap;justify-content:center;gap:12px}}.d a{{display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:0 30px;border-radius:14px;font-weight:700;text-decoration:none;box-shadow:inset 0 0 0 2px #ffffff55;transition:.2s}}.d a:first-child{{background:#F3C94F;color:#152E4C;box-shadow:none;font-size:20px}}.d a:hover{{background:#fff;color:#152E4C;box-shadow:none}}
address{{font-style:normal;max-width:480px;text-wrap:balance}}address a{{display:inline-block;padding:10px 0;color:#F3C94F;font-weight:600;text-underline-offset:5px}}address a:hover{{color:#fff}}
footer{{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;width:min(1240px,100% - 40px);margin:auto;padding:20px 0;border-top:1px solid #ffffff1f;font-size:15px;color:#C9D3DF}}
:focus-visible{{outline:3px solid #F3C94F;outline-offset:3px}}
@media(max-width:560px){{main{{padding:44px 20px;gap:32px}}.d{{width:100%}}.d a{{width:100%}}footer{{justify-content:center;text-align:center}}.mnd{{text-align:left}}}}
</style></head><body><main>
<div class="logo">{logo}</div>
<div><h1>Yeni sitemiz <em>çok yakında</em> hizmetinizde.</h1><p>Takip Özel Öğretim Kursu artık Takip Prime. Sitemiz yapım aşamasında; bu sürede bize telefonla ya da kurumumuza gelerek ulaşabilirsiniz.</p></div>
<div class="d"><a href="tel:+905436085737">0543 608 57 37</a><a href="https://wa.me/905436085737" target="_blank" rel="noopener">WhatsApp’tan yazın</a></div>
<address>Yenimahalle Mah. İstanbul Cad. General Kani Elitez Sok. No:1 Kat:5 Ofis:83, Bakırköy / İstanbul<br><a href="{harita}" target="_blank" rel="noopener">Yol tarifi alın</a></address>
</main><footer><span>© 2026 Takip Prime</span>{imza}</footer></body></html>
''')
for f in ('favicon.ico','favicon.svg','apple-touch-icon.png','paylasim.jpg'): shutil.copy(S/f,O/f)
shutil.copy(W.parents[1]/'mandalin-ajans/site-imzasi/mandalin-logo-168.webp',O/'mandalin-ajans.webp')
(O/'.htaccess').write_text('''Options -Indexes
AddType image/webp .webp
ErrorDocument 404 /index.html
<IfModule mod_rewrite.c>
RewriteEngine On
RewriteRule ^\\.well-known/ - [L]
RewriteCond %{HTTPS} !=on [OR]
RewriteCond %{HTTP_HOST} ^www\\. [NC]
RewriteRule ^ https://takipprime.com%{REQUEST_URI} [R=301,L]
</IfModule>
<IfModule mod_headers.c>
Header set Cache-Control "no-cache"
</IfModule>
''')
# eski alan adı: geçici (302). Asıl site yayına girince kalıcıya (301) çevrilir.
(K/'eski-site-gecici-yonlendirme.htaccess').write_text('# takipozelogretim.com kök klasörüne konur. Asıl site yayına girince R=302 yerine R=301 yapılır.\nRewriteEngine On\nRewriteRule ^\\.well-known/ - [L]\nRewriteRule ^ https://takipprime.com/ [R=302,L]\n')
print(sum(f.stat().st_size for f in O.iterdir())//1024,'KB',sorted(f.name for f in O.iterdir()))
