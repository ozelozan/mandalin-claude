# Yerli Malı Haftası Reels kapağı (1080x1920). Instagram profil ızgarası ortadaki 1080x1440'ı (3:4) gösterir:
# tüm yazı, kareler ve logo bu güvenli alanın içinde, öğeler arası boşluklar eşit.
# Kullanım: python3 kapak.py  ->  ../cikti/Yakacik-Final-Yerli-Mali-Haftasi-Reels-Kapak.jpg (+ profil önizlemesi)
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1080, 1920
IS = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(IS)
KARE = os.path.join(KOK, 'ham', 'kapak-kareleri')
CIKTI = os.path.join(KOK, 'cikti')
F_BL = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
F_B = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
RED, KOYU, WHITE = (203, 54, 49), (150, 30, 28), (255, 255, 255)
GUV_UST, GUV_ALT = 240, 1680          # 3:4 güvenli alan

# (dosya, etiket, kırpma merkezi x/y oranı)
KARELER = [
    ('ege', 'EGE', (0.42, 0.55)),
    ('akdeniz', 'AKDENİZ', (0.55, 0.50)),
    ('guneydogu', 'GÜNEYDOĞU', (0.72, 0.55)),
    ('icanadolu', 'İÇ ANADOLU', (0.40, 0.55)),
    ('karadeniz', 'KARADENİZ', (0.47, 0.50)),
    ('marmara', 'MARMARA', (0.42, 0.60)),
]
KOLON, M, ARA = 3, 60, 24
TW = (W - 2 * M - (KOLON - 1) * ARA) // KOLON      # 304
TH = round(TW * 3 / 4)                             # 228
CER = 8
ETIKET_H = 44


def zemin():
    """Kırmızı zemin: merkezden kenarlara hafif koyulaşan ışık."""
    im = Image.new('RGB', (W, H), RED)
    mask = Image.new('L', (W, H), 0)
    ImageDraw.Draw(mask).ellipse([-W * 0.35, H * 0.05, W * 1.35, H * 0.95], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(260))
    koyu = Image.new('RGB', (W, H), KOYU)
    return Image.composite(im, koyu, mask).convert('RGBA')


def kirp43(im, mx, my):
    cw, ch = (round(im.height * 4 / 3), im.height) if im.width / im.height > 4 / 3 else (im.width, round(im.width * 3 / 4))
    l = min(max(0, round(mx * im.width - cw / 2)), im.width - cw)
    t = min(max(0, round(my * im.height - ch / 2)), im.height - ch)
    return im.crop((l, t, l + cw, t + ch))


def golge(k, kutu, r=18, a=140, dy=14):
    g = Image.new('RGBA', k.size, (0, 0, 0, 0))
    x0, y0, x1, y1 = kutu
    ImageDraw.Draw(g).rectangle([x0 + 4, y0 + dy, x1 + 4, y1 + dy], fill=(0, 0, 0, a))
    k.alpha_composite(g.filter(ImageFilter.GaussianBlur(r)))


def main():
    k = zemin()
    d = ImageDraw.Draw(k)
    fk = ImageFont.truetype(F_BL, 36)
    ft = ImageFont.truetype(F_BL, 118)
    fe = ImageFont.truetype(F_BL, 25)
    baslik = ['YEDİ BÖLGE,', 'TEK ÜLKE:', 'TÜRKİYE!']

    # yükseklikler (mürekkep sınırlarıyla)
    etiket_h = 72
    satir = [d.textbbox((0, 0), s, font=ft, anchor='la') for s in baslik]
    lh = 128
    baslik_h = lh * (len(baslik) - 1) + (satir[-1][3] - satir[-1][1])
    cizgi_h = 10
    izgara_h = 2 * (TH + ETIKET_H) + ARA
    isaret = Image.open(os.path.join(IS, 'logo-isaret.png')).convert('RGBA')
    isaret = isaret.resize((130, round(130 * isaret.height / isaret.width)), Image.LANCZOS)
    yazi = Image.open(os.path.join(IS, 'logo-yazi.png')).convert('RGBA')
    yw = 290
    yazi = yazi.resize((yw, round(yw * yazi.height / yazi.width)), Image.LANCZOS)
    logo_h = isaret.height + 14 + yazi.height
    # blok: etiket | başlık+çizgi | ızgara | logo ; dört boşluk eşit (üst/alt kenar dahil)
    ic = [etiket_h, baslik_h + 34 + cizgi_h, izgara_h, logo_h]
    bos = (GUV_ALT - GUV_UST - sum(ic)) / (len(ic) + 1)
    y = GUV_UST + bos

    # etiket: beyaz hap, kırmızı yazı
    tw = d.textlength('YERLİ MALI HAFTASI', font=fk)
    d.rounded_rectangle([(W - tw - 60) / 2, y, (W + tw + 60) / 2, y + etiket_h], radius=14, fill=WHITE)
    d.text((W / 2, y + etiket_h / 2 + 1), 'YERLİ MALI HAFTASI', font=fk, fill=RED, anchor='mm')
    y += etiket_h + bos

    # başlık
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    for i, s in enumerate(baslik):
        gd.text((W / 2 + 4, y - satir[i][1] + i * lh + 7), s, font=ft, fill=(60, 0, 0, 150), anchor='ma')
    k.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(k)
    for i, s in enumerate(baslik):
        d.text((W / 2, y - satir[i][1] + i * lh), s, font=ft, fill=WHITE, anchor='ma')
    y += baslik_h + 34
    d.rounded_rectangle([W / 2 - 70, y, W / 2 + 70, y + cizgi_h], radius=5, fill=WHITE)
    y += cizgi_h + bos

    # ızgara: 3x2, beyaz çerçeveli kareler, altında bölge adı
    for i, (ad, etiket, (mx, my)) in enumerate(KARELER):
        r, c = divmod(i, KOLON)
        x0 = M + c * (TW + ARA)
        y0 = round(y + r * (TH + ETIKET_H + ARA))
        golge(k, (x0, y0, x0 + TW, y0 + TH))
        foto = kirp43(Image.open(os.path.join(KARE, ad + '.jpg')).convert('RGB'), mx, my)
        foto = ImageEnhance.Color(foto).enhance(1.08)
        foto = foto.resize((TW - 2 * CER, TH - 2 * CER), Image.LANCZOS)
        foto = ImageEnhance.Sharpness(foto).enhance(1.25)
        ImageDraw.Draw(k).rectangle([x0, y0, x0 + TW - 1, y0 + TH - 1], fill=WHITE)
        k.paste(foto, (x0 + CER, y0 + CER))
        ImageDraw.Draw(k).text((x0 + TW / 2, y0 + TH + ETIKET_H / 2 + 3), etiket, font=fe, fill=WHITE, anchor='mm')
    y += izgara_h + bos

    # logo: amblem kendi renginde, yazı beyaz, plaka yok
    k.alpha_composite(isaret, ((W - isaret.width) // 2, round(y)))
    beyaz = Image.new('RGBA', yazi.size, WHITE + (255,))
    beyaz.putalpha(yazi.getchannel('A'))
    k.alpha_composite(beyaz, ((W - yw) // 2, round(y + isaret.height + 14)))

    os.makedirs(CIKTI, exist_ok=True)
    son = k.convert('RGB')
    yol = os.path.join(CIKTI, 'Yakacik-Final-Yerli-Mali-Haftasi-Reels-Kapak.jpg')
    son.save(yol, quality=95)
    son.crop((0, GUV_UST, W, GUV_ALT)).save(os.path.join(IS, 'gecici', 'kapak-profil-3x4.jpg'), quality=90)
    print('tamam:', yol, 'boşluk:', round(bos, 1))


if __name__ == '__main__':
    main()
