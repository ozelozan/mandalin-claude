# Yakacık Final - "Fikirler Yarıştı" İngilizce münazara (Debate Contest) Reels'i (dikey 1080x1920, 30 fps)
# Kullanım: python3 build.py [çıktı.mp4] [--kare SN,SN,...]   (--kare: tek kare önizleme PNG, gecici/ içine)
# Format: Arkeoloji Müzesi Reels'inin hattı (kırmızı etiket + Arial Bold Italic başlık, alt ortada logo: amblem kendi
# renginde, yazı beyaz, plaka yok). Yatay WhatsApp videoları ve fotoğraflar 4:3 beyaz çerçeveli panelde, arkada aynı
# görüntünün bulanık hali. Açılış ve kapanış konuşmasında öğrencinin kendi sesi + İngilizce altyazı, müzik altta kısılır.
# Son: Yakacık Final STANDART KAPANIŞ (../../standart-kapanis/kapanis-dikey.mp4), beyaza çözülerek.
import os, sys, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

W, H, FPS = 1080, 1920, 30
IS = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(IS)
HAM = os.path.join(KOK, 'ham')
GEC = os.path.join(IS, 'gecici')
os.makedirs(GEC, exist_ok=True)
KAPANIS = os.path.join(KOK, '..', 'standart-kapanis', 'kapanis-dikey.mp4')
KAPANIS_SURE = 3.0
FF = os.path.expanduser('~/tools/bin/ffmpeg')
F_BI = '/System/Library/Fonts/Supplemental/Arial Bold Italic.ttf'
F_B = '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
F_BL = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
RED, WHITE = (203, 54, 49), (255, 255, 255)
X = 0.5                     # geçiş süresi
LOGO_ALT = H - 250          # logo alt kenarı (Instagram arayüz payı)
ZOOM = 0.03                 # fotoğraf sahnelerinde yavaş yakınlaşma
PW, PH, C = 948, 711, 12    # 4:3 panel ve beyaz çerçeve kalınlığı
METIN_Y = 290

# (tür, dosya, kaynakta başlangıç sn, ekranda süre sn, kırpma merkezi x/y oranı, (etiket, satırlar), konuşma, altyazılar)
# konuşma: (kaynakta bitiş sn) -> öğrencinin sesi bu sahnede duyulur. altyazı: (kaynak başı, kaynak sonu, metin)
SAHNE = [
    ('video', 'video-1-acilis.mp4', 0.0, 7.3, 0.50, ('YAKACIK FİNAL ANADOLU LİSESİ', ['Fikirler yarıştı,', 'kelimeler konuştu!']),
     6.95, [(0.0, 3.1, 'Dear students and teachers, welcome to our debate.'),
            (3.4, 7.0, 'Our topic today: Should we wear a uniform or not?')]),
    ('video', 'video-2-kapanis-konusmasi.mp4', 10.3, 8.7, 0.45, ('DEBATE CONTEST', ['Fikirlerini', 'İngilizce savundular']),
     18.9, [(10.5, 13.4, 'We, as humans, and especially as young people,'),
            (13.5, 15.8, 'sometimes have the need to express ourselves,'),
            (15.8, 19.0, 'whether that be through behavior, clothes, or grades.')]),
    ('video', 'video-3-munazara.mp4', 14.5, 5.0, 0.50, ('SPEAK · ARGUE · CONVINCE', ['Farklı görüşleri', 'saygıyla tartıştılar']), None, []),
    ('foto', 'foto-1-munazara.jpg', 0, 3.6, (0.50, 0.5), ('ELEŞTİREL DÜŞÜNME · ÖZGÜVEN', ['Bir yarışmadan', 'çok daha fazlası']), None, []),
    ('video', 'video-4-sonuc.mp4', 42.0, 5.3, 0.55, ('VE SONUÇ AÇIKLANDI', ['Heyecan', 'dorukta!']), None, []),
    ('foto', 'foto-3-sertifika.jpg', 0, 3.4, (0.60, 0.47), ('KATILIM SERTİFİKALARI', ['Her katılımcı', 'sahnede parladı']), None, []),
    ('foto', 'foto-4-takim.jpg', 0, 3.4, (0.50, 0.45), ('TAKIM RUHU', ['Birlikte düşündüler,', 'birlikte başardılar']), None, []),
    ('foto', 'foto-5-grup.jpg', 0, 4.2, (0.50, 0.44), ('TÜM KATILIMCILARIMIZI', ['tebrik', 'ediyoruz!']), None, []),
]
T = [0.0]
for s in SAHNE:
    T.append(round(T[-1] + s[3], 3))
T_KAP = T[-1]                     # standart kapanışa geçişin başladığı an
SON = round(T_KAP + KAPANIS_SURE, 3)
T = T[:-1]


def sahne_uzunluk(i):
    son = T[i + 1] if i + 1 < len(T) else T_KAP
    return son - T[i] + X


def logo_katmani():
    k = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gh = 600
    g = Image.new('L', (1, gh))
    for y in range(gh):
        g.putpixel((0, y), int(160 * (y / (gh - 1)) ** 1.5))
    grad = Image.new('RGBA', (W, gh), (0, 0, 0, 255))
    grad.putalpha(g.resize((W, gh)))
    k.alpha_composite(grad, (0, H - gh))
    isaret = Image.open(os.path.join(IS, 'logo-isaret.png')).convert('RGBA')
    isaret = isaret.resize((150, round(150 * isaret.height / isaret.width)), Image.LANCZOS)
    yazi = Image.open(os.path.join(IS, 'logo-yazi.png')).convert('RGBA')
    yw = 330
    yazi = yazi.resize((yw, round(yw * yazi.height / yazi.width)), Image.LANCZOS)
    beyaz = Image.new('RGBA', yazi.size, WHITE + (255,))
    beyaz.putalpha(yazi.getchannel('A'))
    top = LOGO_ALT - yazi.height - 16 - isaret.height
    k.alpha_composite(isaret, ((W - isaret.width) // 2, top))
    k.alpha_composite(beyaz, ((W - yw) // 2, LOGO_ALT - yazi.height))
    k.save(os.path.join(GEC, 'logo.png'))
    return top


def metin_katmani(i, ust, satirlar):
    boy = 68
    f = ImageFont.truetype(F_BI, boy)
    fk = ImageFont.truetype(F_BL, 34)
    satir_h = int(boy * 1.2)
    y = METIN_Y
    k = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(k)
    tw = d.textlength(ust, font=fk)
    pw, ph = tw + 48, 64
    x0 = (W - pw) / 2
    d.rounded_rectangle([x0, y, x0 + pw, y + ph], radius=12, fill=RED + (255,))
    d.text((W / 2, y + ph / 2 + 1), ust, font=fk, fill=WHITE, anchor='mm')
    y += ph + 26
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(gl)
    yy = y
    for s in satirlar:
        gd.text((W / 2 + 3, yy + 5), s, font=f, fill=(0, 0, 0, 220), anchor='ma')
        yy += satir_h
    gl = gl.filter(ImageFilter.GaussianBlur(10))
    out = Image.alpha_composite(gl, k)
    d = ImageDraw.Draw(out)
    yy = y
    for s in satirlar:
        d.text((W / 2, yy), s, font=f, fill=WHITE, anchor='ma')
        yy += satir_h
    d.rounded_rectangle([W / 2 - 60, yy + 14, W / 2 + 60, yy + 24], radius=5, fill=RED + (255,))
    out.save(os.path.join(GEC, f'metin{i}.png'))
    return yy + 24


def panel_yeri(ust_y, alt_y):
    """Panelin sol üst köşesi (çerçeve dahil): metin altı ile logo üstü arasında ortada."""
    cw, ch = PW + 2 * C, PH + 2 * C
    return (W - cw) // 2, int((ust_y + alt_y) / 2 - ch / 2)


def cerceve_katmani(px, py):
    """Beyaz çerçeve + yumuşak gölge (video panelleri için, tam kare RGBA)."""
    k = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    cw, ch = PW + 2 * C, PH + 2 * C
    ImageDraw.Draw(k).rectangle([px + 10, py + 24, px + cw + 10, py + ch + 24], fill=(0, 0, 0, 150))
    k = k.filter(ImageFilter.GaussianBlur(22))
    ImageDraw.Draw(k).rectangle([px, py, px + cw - 1, py + ch - 1], fill=WHITE + (255,))
    k.save(os.path.join(GEC, 'cerceve.png'))


def kirp43(im, mx, my):
    """Görüntüden 4:3 en büyük kesit, (mx, my) oran merkezli."""
    if im.width / im.height > 4 / 3:
        cw, ch = round(im.height * 4 / 3), im.height
    else:
        cw, ch = im.width, round(im.width * 3 / 4)
    l = min(max(0, round(mx * im.width - cw / 2)), im.width - cw)
    t = min(max(0, round(my * im.height - ch / 2)), im.height - ch)
    return im.crop((l, t, l + cw, t + ch))


def foto_tuval(i, ad, merkez, px, py):
    im = ImageOps.exif_transpose(Image.open(os.path.join(HAM, ad))).convert('RGB')
    im = ImageEnhance.Color(im).enhance(1.08)
    S = 2
    s = max(W * S / im.width, H * S / im.height)
    bg = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l, t = (bg.width - W * S) // 2, (bg.height - H * S) // 2
    bg = bg.crop((l, t, l + W * S, t + H * S)).filter(ImageFilter.GaussianBlur(40 * S))
    bg = ImageEnhance.Brightness(bg).enhance(0.5).convert('RGBA')
    cer = Image.open(os.path.join(GEC, 'cerceve.png')).resize((W * S, H * S), Image.LANCZOS)
    bg.alpha_composite(cer)
    fg = kirp43(im, *merkez).resize((PW * S, PH * S), Image.LANCZOS)
    fg = ImageEnhance.Sharpness(fg).enhance(1.3)
    bg = bg.convert('RGB')
    bg.paste(fg, ((px + C) * S, (py + C) * S))
    yol = os.path.join(GEC, f'tuval{i}.png')
    bg.save(yol)
    return yol


def altyazi_katmani(ad, metin, py):
    f = ImageFont.truetype(F_B, 40)
    satirlar = textwrap.wrap(metin, 36)
    lh = 52
    k = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(k)
    bh = lh * len(satirlar) + 28
    gen = max(d.textlength(s, font=f) for s in satirlar) + 48
    alt = py + C + PH - 26
    y0 = alt - bh
    d.rounded_rectangle([(W - gen) / 2, y0, (W + gen) / 2, alt], radius=14, fill=(10, 14, 40, 190))
    for j, s in enumerate(satirlar):
        d.text((W / 2, y0 + 14 + j * lh + lh / 2), s, font=f, fill=WHITE, anchor='mm')
    k.save(os.path.join(GEC, ad))


def hazirla():
    logo_ust = logo_katmani()
    girdiler, zincir, sesler = [], [], []

    def ekle(*a):
        girdiler.extend(a)
        return sum(1 for x in girdiler if x == '-i') - 1

    metin_altlar = [metin_katmani(i, *s[5]) for i, s in enumerate(SAHNE)]
    ust = max(metin_altlar)
    px, py = panel_yeri(ust, logo_ust)
    cerceve_katmani(px, py)
    ncer = ekle('-loop', '1', '-framerate', str(FPS), '-t', f'{SON:.3f}', '-i', os.path.join(GEC, 'cerceve.png'))
    zincir.append(f'[{ncer}:v]split={sum(1 for s in SAHNE if s[0] == "video")}' +
                  ''.join(f'[c{i}]' for i, s in enumerate(SAHNE) if s[0] == 'video'))

    for i, (tur, kay, bas, _, mrk, _, konusma, altyazi) in enumerate(SAHNE):
        d = sahne_uzunluk(i)
        if tur == 'video':
            n = ekle('-ss', str(bas), '-t', f'{d:.3f}', '-i', os.path.join(HAM, kay))
            sw, sh = map(int, subprocess.check_output(
                [FF.replace('ffmpeg', 'ffprobe'), '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                 'stream=width,height', '-of', 'csv=p=0', os.path.join(HAM, kay)]).decode().strip().split(','))
            cw = round(sh * 4 / 3 / 2) * 2
            cx = min(max(0, round(mrk * sw - cw / 2)), sw - cw)
            renk = 'eq=brightness=0.02:contrast=1.05:saturation=1.12'
            zincir.append(f'[{n}:v]fps={FPS},split[a{i}][b{i}]')
            zincir.append(f'[a{i}]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=12:2,'
                          f'scale={W}:{H},eq=brightness=-0.2:saturation=0.9[bg{i}]')
            zincir.append(f'[b{i}]crop={cw}:{sh}:{cx}:0,scale={PW}:{PH}:flags=lanczos,{renk},unsharp=5:5:0.8[fg{i}]')
            zincir.append(f'[bg{i}][c{i}]overlay=0:0:shortest=1[bc{i}]')
            zincir.append(f'[bc{i}][fg{i}]overlay={px + C}:{py + C},setsar=1,format=yuv420p,'
                          f'trim=0:{d:.3f},setpts=PTS-STARTPTS[s{i}]')
            if konusma:
                L = konusma - bas
                zincir.append(f'[{n}:a]atrim=0:{L:.3f},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,'
                              f'highpass=f=100,lowpass=f=9000,afftdn=nf=-28,'
                              f'acompressor=threshold=-22dB:ratio=3:attack=5:release=150,loudnorm=I=-16:TP=-2:LRA=9,'
                              f'aresample=48000,afade=t=in:d=0.06,afade=t=out:st={L - 0.15:.3f}:d=0.15,'
                              f'adelay={int(T[i] * 1000)}|{int(T[i] * 1000)}[k{i}]')
                sesler.append(f'[k{i}]')
            for j, (a, b, metin) in enumerate(altyazi):
                ad = f'alt{i}-{j}.png'
                altyazi_katmani(ad, metin, py)
                ta, tb = T[i] + (a - bas), min(T[i] + (b - bas), T[i] + d - X)
                na = ekle('-loop', '1', '-framerate', str(FPS), '-t', f'{SON:.3f}', '-i', os.path.join(GEC, ad))
                zincir.append(f'[{na}:v]format=rgba,fade=t=in:st={max(ta, 0.15):.2f}:d=0.15:alpha=1,'
                              f'fade=t=out:st={tb - 0.15:.2f}:d=0.15:alpha=1[alt{i}_{j}]')
        else:
            yol = foto_tuval(i, kay, mrk, px, py)
            fr = round(d * FPS)
            n = ekle('-loop', '1', '-framerate', str(FPS), '-t', f'{d:.3f}', '-i', yol)
            zincir.append(f"[{n}:v]zoompan=z='1+{ZOOM}*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},"
                          f'setsar=1,format=yuv420p,trim=0:{d:.3f},setpts=PTS-STARTPTS[s{i}]')

    nk = ekle('-i', KAPANIS)
    zincir.append(f'[{nk}:v]fps={FPS},scale={W}:{H},setsar=1,format=yuv420p[sk]')

    gecis = ['smoothleft', 'slideup', 'circleopen', 'smoothup', 'smoothleft', 'slideup', 'circleopen']
    onceki = 's0'
    for i in range(1, len(SAHNE)):
        zincir.append(f'[{onceki}][s{i}]xfade=transition={gecis[i - 1]}:duration={X}:offset={T[i]:.3f}[x{i}]')
        onceki = f'x{i}'

    # metinler: yukarı kayarak gelir, geçişten hemen önce söner
    for i in range(len(SAHNE)):
        a = T[i] + (0.35 if i else 0.25)
        b = T[i + 1] if i + 1 < len(T) else T_KAP
        n = ekle('-loop', '1', '-framerate', str(FPS), '-t', f'{SON:.3f}', '-i', os.path.join(GEC, f'metin{i}.png'))
        zincir.append(f'[{n}:v]format=rgba,fade=t=in:st={a:.2f}:d=0.45:alpha=1,fade=t=out:st={b - 0.3:.2f}:d=0.3:alpha=1[m{i}]')
        zincir.append(f"[{onceki}][m{i}]overlay=0:'40*pow(max(0,1-(t-{a:.2f})/0.45),2)':"
                      f"enable='between(t,{a - 0.01:.2f},{b:.2f})'[o{i}]")
        onceki = f'o{i}'
        for j in range(len(SAHNE[i][7])):
            zincir.append(f"[{onceki}][alt{i}_{j}]overlay=0:0:enable='between(t,{T[i]:.2f},{b:.2f})'[o{i}_{j}]")
            onceki = f'o{i}_{j}'
    n = ekle('-loop', '1', '-framerate', str(FPS), '-t', f'{SON:.3f}', '-i', os.path.join(GEC, 'logo.png'))
    zincir.append(f'[{n}:v]format=rgba,fade=t=out:st={T_KAP:.2f}:d={X}:alpha=1[lg]')
    zincir.append(f"[{onceki}][lg]overlay=0:0:enable='lte(t,{T_KAP + X:.2f})'[ana]")
    zincir.append(f'[ana][sk]xfade=transition=fadewhite:duration={X}:offset={T_KAP:.3f},format=yuv420p[v]')

    # müzik: konuşmalı sahnelerde kısık (0.16), sonra 0,8 sn'de tam seviyeye çıkar
    n = ekle('-i', os.path.join(IS, 'muzik.mp3'))
    kis = T[2] - 0.4
    zincir.append(f"[{n}:a]atrim=0:{SON},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
                  f"volume='if(lt(t,{kis:.2f}),0.16,if(lt(t,{kis + 0.8:.2f}),0.16+0.84*(t-{kis:.2f})/0.8,1))':eval=frame,"
                  f"afade=t=in:d=0.4,afade=t=out:st={SON - 2.4:.2f}:d=2.4[muz]")
    zincir.append(f'[muz]{"".join(sesler)}amix=inputs={1 + len(sesler)}:normalize=0:duration=first,'
                  f'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]')
    return girdiler, ';'.join(zincir)


if __name__ == '__main__':
    cikti = next((a for a in sys.argv[1:] if a.endswith('.mp4')),
                 os.path.join(KOK, 'cikti', 'Yakacik-Final-Fikirler-Yaristi-Reels-v1.mp4'))
    girdiler, graf = hazirla()
    print('sahne başları:', T, 'kapanış:', T_KAP, 'son:', SON)
    if '--kare' in sys.argv:
        kareler = sys.argv[sys.argv.index('--kare') + 1].split(',')
        sel = '+'.join(f'eq(n\\,{round(float(s) * FPS)})' for s in kareler)
        cmd = [FF, '-v', 'error', '-y'] + girdiler + ['-filter_complex', graf + f';[a]anullsink;[v]select=\'{sel}\'[k]',
                                                       '-map', '[k]', '-vsync', '0', os.path.join(GEC, 'kare-%02d.png')]
    else:
        cmd = [FF, '-v', 'error', '-stats', '-y'] + girdiler + ['-filter_complex', graf, '-map', '[v]', '-map', '[a]',
               '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-maxrate', '14M', '-bufsize', '20M', '-profile:v', 'high',
               '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-t', str(SON), '-movflags', '+faststart', cikti]
    subprocess.run(cmd, check=True)
    print('tamam:', cikti)
