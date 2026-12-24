"""Yatay logo: amblem + yanında TAKİP PRİME (alt yazı yok). Harfler asıl logodan aynen alınır.
Yalnız takip-prime-logo-yatay*.svg yazar, diğer logo dosyalarına dokunmaz."""
import re,pathlib
C=pathlib.Path(__file__).resolve().parent.parent/'cikti'
t=(C/'takip-prime-logo-koyu-zemin.svg').read_text()
lac,alt=[re.findall(r'<path d="([^"]+)"',g) for g in re.findall(r'<g id=.*?</g>',t,re.S)]
amb,yazi,altin=lac[:9],lac[9:23],alt[:5]
S=2.75; X=560; Y=409-(691.4+760.45)/2*S     # yazı, amblemin yatay ekseninde
p=lambda l:''.join(f'<path d="{d}"/>' for d in l)
for ad,r in(('',"#152E4C"),('-koyu-zemin',"#FFFFFF")):
    (C/f'takip-prime-logo-yatay{ad}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="262 158.4 2352 500" role="img" aria-label="Takip Prime"><g fill="{r}">{p(amb)}<g transform="translate({262+X-190.12*S:.2f} {Y:.2f}) scale({S})">{p(yazi)}</g></g><g fill="#D4AC3A">{p(altin)}</g></svg>\n')
