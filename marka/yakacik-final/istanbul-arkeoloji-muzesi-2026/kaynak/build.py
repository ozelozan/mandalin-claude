# Yakacık Final - İstanbul Arkeoloji Müzesi gezisi hikâye Reels'i (dikey 1080x1920, 30 fps, 32,5 sn)
# Kullanım: python3 build.py [çıktı.mp4] [--kare SN]   (--kare: tek kare önizleme PNG, gecici/ içine)
# Akış: müze cephesi foto (başlık) > giriş/lahit videosu > zemin haritası videosu (2 parça) > park grup foto > lacivert kapanış.
# Her sahnede alt ortada logo (amblem kendi renginde, yazı beyaz, plaka yok). Müzik (muzik.mp3): Dünya Çocuk Hakları Günü
# işinin ElevenLabs Music v2 sözsüz 120 BPM parçası, tek parça kesintisiz; kesmeler 0,5 sn vuruşlarında.
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

W, H, FPS = 1080, 1920, 30
IS = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(IS)
HAM = os.path.join(KOK, 'ham')
GEC = os.path.join(IS, 'gecici')
os.makedirs(GEC, exist_ok=True)
LOGO_ISARET = os.path.join(IS, 'logo-isaret.png')
LOGO_YAZI = os.path.join(IS, 'logo-yazi.png')
MUZIK = os.path.join(IS, 'muzik.mp3')
FF = os.path.expanduser('~/tools/bin/ffmpeg')
F_BI = '/System/Library/Fonts/Supplemental/Arial Bold Italic.ttf'
F_BL = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
NAVY, RED, WHITE = (19, 28, 81), (203, 54, 49), (255, 255, 255)
X = 0.5                                     # geçiş süresi
T = [0, 4.5, 12.5, 19.5, 25.0, 29.0]        # sahne başlangıçları
SON = 32.5
LOGO_ALT = H - 250
ZOOM = 0.03                                  # fotoğraf sahnelerinde yavaş yakınlaşma
KAPANIS_Y = 0                           # logo alt kenarı (Instagram arayüz payı)

# sahneler: (tür, kaynak, kaynakta başlangıç sn, (üst etiket, satırlar))
SAHNE = [
    ('foto', 'foto-a.jpeg', 0, ('YAKACIK FİNAL ANADOLU LİSESİ', ['Öğrenmek bazen', 'sınıfın dışına', 'çıkmakla başlar!'])),
    ('video', 'video-giris-lahit.mp4', 0.3, ('9. SINIF ÖĞRENCİLERİMİZLE', ['İstanbul Arkeoloji', 'Müzesi’ndeydik'])),
    ('video', 'video-zemin-harita.mp4', 0.5, ('YERİNDE İNCELEDİK', ['Medeniyetlerin izlerini', 'müzede keşfettik'])),
    ('video', 'video-zemin-harita.mp4', 14.6, ('GÖZLEMLE · KEŞFET · DENEYİMLE', ['Kitaptaki bilgi', 'hayatla buluştu'])),
    ('foto', 'foto-b.jpeg', 0, ('YAPARAK VE YAŞAYARAK', ['Bilgiyi deneyime,', 'deneyimi kalıcı', 'öğrenmeye dönüştürüyoruz'])),
    ('kapanis', None, 0, (None, ['Yakacık Final’de', 'eğitim, hayatın', 'her alanında', 'devam ediyor!'])),
]


def sure(i):
    s = (T[i + 1] if i + 1 < len(T) else SON) - T[i]
    return s + (X if i + 1 < len(T) else 0)


def logo_katmani():
    """Amblem kendi renginde, yazı beyaz; alt orta. Altta yumuşak koyu degrade (plaka değil)."""
    k = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    gh = 600
    g = Image.new('L', (1, gh))
    for y in range(gh):
        g.putpixel((0, y), int(160 * (y / (gh - 1)) ** 1.5))
    grad = Image.new('RGBA', (W, gh), (0, 0, 0, 255))
    grad.putalpha(g.resize((W, gh)))
    k.alpha_composite(grad, (0, H - gh))
    isaret = Image.open(LOGO_ISARET).convert('RGBA')
    isaret = isaret.resize((150, round(150 * isaret.height / isaret.width)), Image.LANCZOS)
    yazi = Image.open(LOGO_YAZI).convert('RGBA')
    yw = 330
    yazi = yazi.resize((yw, round(yw * yazi.height / yazi.width)), Image.LANCZOS)
    beyaz = Image.new('RGBA', yazi.size, WHITE + (255,))
    beyaz.putalpha(yazi.getchannel('A'))
    bosluk = 16
    top = LOGO_ALT - yazi.height - bosluk - isaret.height
    k.alpha_composite(isaret, ((W - isaret.width) // 2, top))
    k.alpha_composite(beyaz, ((W - yw) // 2, LOGO_ALT - yazi.height))
    k.save(os.path.join(GEC, 'logo.png'))
    return top


def metin_katmani(i, ust, satirlar, kapanis=False):
    boy = 84 if kapanis else 68
    f = ImageFont.truetype(F_BI, boy)
    fk = ImageFont.truetype(F_BL, 34)
    satir_h = int(boy * 1.2)
    y = 290 if not kapanis else KAPANIS_Y
    k = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(k)
    if ust:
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


def foto_tuval(i, ad, ust_y, alt_y):
    """Çerçeveli fotoğraf, metnin altı ile logonun üstü arasında eşit boşlukla (zoom payı dahil)."""
    im = ImageOps.exif_transpose(Image.open(os.path.join(HAM, ad))).convert('RGB')
    im = ImageEnhance.Color(im).enhance(1.08)
    S = 2  # iki kat çözünürlükte tuval: zoom titremesin
    s = max(W * S / im.width, H * S / im.height)
    bg = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l, t = (bg.width - W * S) // 2, (bg.height - H * S) // 2
    bg = bg.crop((l, t, l + W * S, t + H * S)).filter(ImageFilter.GaussianBlur(40 * S))
    bg = ImageEnhance.Brightness(bg).enhance(0.5)
    alan = (alt_y - ust_y) / (1 + ZOOM) - 2 * 44          # zoom sonunda da boşluk ≥ 44 px
    fw = int(min(W - 2 * 54, (alan - 24) * im.width / im.height)) * S
    fh = round(fw * im.height / im.width)
    fg = im.resize((fw, fh), Image.LANCZOS)
    c = 12 * S
    cer = Image.new('RGB', (fw + 2 * c, fh + 2 * c), WHITE)
    cer.paste(fg, (c, c))
    cx, cy = (W * S - cer.width) // 2, int(S * (ust_y + alt_y) / 2 - cer.height / 2)
    gol = Image.new('RGBA', bg.size, (0, 0, 0, 0))
    ImageDraw.Draw(gol).rectangle([cx + 10 * S, cy + 24 * S, cx + cer.width + 10 * S, cy + cer.height + 24 * S], fill=(0, 0, 0, 150))
    gol = gol.filter(ImageFilter.GaussianBlur(22 * S))
    bg = Image.alpha_composite(bg.convert('RGBA'), gol).convert('RGB')
    bg.paste(cer, (cx, cy))
    yol = os.path.join(GEC, f'tuval{i}.png')
    bg.save(yol)
    return yol


def kapanis_tuval():
    k = Image.new('RGB', (W, H), NAVY)
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).ellipse([-200, 300, W + 200, 1500], fill=110)
    m = m.filter(ImageFilter.GaussianBlur(220))
    k = Image.composite(Image.new('RGB', (W, H), (48, 62, 140)), k, m)
    yol = os.path.join(GEC, 'kapanis.png')
    k.save(yol)
    return yol


def hazirla():
    global KAPANIS_Y
    logo_ust = logo_katmani()
    KAPANIS_Y = int((290 + logo_ust) / 2 - 4 * int(84 * 1.2) / 2)
    girdiler, zincir = [], []
    for i, (tur, kay, bas, (ust, satir)) in enumerate(SAHNE):
        d = sure(i)
        metin_alt = metin_katmani(i, ust, satir, kapanis=(tur == 'kapanis'))
        n = sum(1 for a in girdiler if a == '-i')
        if tur == 'video':
            girdiler += ['-ss', str(bas), '-t', f'{d:.3f}', '-i', os.path.join(HAM, kay)]
            zincir.append(f'[{n}:v]scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS},'
                          f'eq=brightness=0.035:contrast=1.06:saturation=1.12,unsharp=5:5:0.6,format=yuv420p,'
                          f'trim=0:{d:.3f},setpts=PTS-STARTPTS[s{i}]')
        else:
            yol = foto_tuval(i, kay, metin_alt, logo_ust) if tur == 'foto' else kapanis_tuval()
            fr = round(d * FPS)
            girdiler += ['-loop', '1', '-framerate', str(FPS), '-t', f'{d:.3f}', '-i', yol]
            if tur == 'foto':
                zincir.append(f"[{n}:v]zoompan=z='1+{ZOOM}*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},"
                              f'setsar=1,format=yuv420p,trim=0:{d:.3f},setpts=PTS-STARTPTS[s{i}]')
            else:
                zincir.append(f'[{n}:v]scale={W}:{H},setsar=1,fps={FPS},format=yuv420p,trim=0:{d:.3f},setpts=PTS-STARTPTS[s{i}]')
    gecis = ['slideup', 'smoothleft', 'circleopen', 'smoothup', 'fadewhite']
    onceki = 's0'
    for i in range(1, len(SAHNE)):
        zincir.append(f'[{onceki}][s{i}]xfade=transition={gecis[i-1]}:duration={X}:offset={T[i]}[x{i}]')
        onceki = f'x{i}'
    # metinler: yukarı kayarak gelir, geçişten hemen önce söner
    for i in range(len(SAHNE)):
        n = sum(1 for a in girdiler if a == '-i')
        a = T[i] + (0.35 if i else 0.25)
        b = T[i + 1] if i + 1 < len(T) else SON + 1
        girdiler += ['-loop', '1', '-framerate', str(FPS), '-t', f'{SON:.3f}', '-i', os.path.join(GEC, f'metin{i}.png')]
        cik = f',fade=t=out:st={b - 0.3:.2f}:d=0.3:alpha=1' if i + 1 < len(T) else ''
        zincir.append(f'[{n}:v]format=rgba,fade=t=in:st={a:.2f}:d=0.45:alpha=1{cik}[m{i}]')
        zincir.append(f"[{onceki}][m{i}]overlay=0:'40*pow(max(0,1-(t-{a:.2f})/0.45),2)':"
                      f"enable='between(t,{a - 0.01:.2f},{b:.2f})'[o{i}]")
        onceki = f'o{i}'
    n = sum(1 for a in girdiler if a == '-i')
    girdiler += ['-loop', '1', '-framerate', str(FPS), '-t', f'{SON:.3f}', '-i', os.path.join(GEC, 'logo.png')]
    zincir.append(f'[{onceki}][{n}:v]overlay=0:0,format=yuv420p[v]')
    n += 1
    girdiler += ['-i', MUZIK]
    zincir.append(f'[{n}:a]atrim=0:{SON},asetpts=PTS-STARTPTS,afade=t=in:d=0.2,afade=t=out:st={SON - 2.2}:d=2.2,'
                  f'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a]')
    return girdiler, ';'.join(zincir)


if __name__ == '__main__':
    cikti = next((a for a in sys.argv[1:] if a.endswith('.mp4')),
                 os.path.join(KOK, 'cikti', 'Yakacik-Final-Arkeoloji-Muzesi-Hikaye-Reels-v1.mp4'))
    girdiler, graf = hazirla()
    if '--kare' in sys.argv:
        kareler = sys.argv[sys.argv.index('--kare') + 1].split(',')
        sel = '+'.join(f'eq(n\\,{round(float(s) * FPS)})' for s in kareler).replace('\\\\', '\\')
        cmd = [FF, '-v', 'error', '-y'] + girdiler + ['-filter_complex', graf + f';[a]anullsink;[v]select=\'{sel}\'[k]', '-map', '[k]',
                                                       '-vsync', '0', os.path.join(GEC, 'kare-%02d.png')]
    else:
        cmd = [FF, '-v', 'error', '-stats', '-y'] + girdiler + ['-filter_complex', graf, '-map', '[v]', '-map', '[a]',
               '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-maxrate', '14M', '-bufsize', '20M', '-profile:v', 'high',
               '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-t', str(SON), '-movflags', '+faststart', cikti]
    subprocess.run(cmd, check=True)
    print('tamam:', cikti)
