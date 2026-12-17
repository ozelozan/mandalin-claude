# Yakacık Final Okulları - STANDART KAPANIŞ (tüm videolarda aynı; Ozan, 17 Aralık 2026)
# Beyaz zemin, orijinal renkli logo-tam.png (yeniden çizim/renk değişimi yok), genişlik = ekran genişliğinin ~1/3'ü,
# altında kısa kırmızı çizgi. Logo 0,6 sn'de hafif büyüyerek (0,94 -> 1) belirir, çizgi ortadan açılır. Süre 3,0 sn, sessiz.
# Videoya bağlarken: son sahneden bu klibe 0,5 sn 'fadewhite' xfade; müzik klibin sonunda söner.
# Kullanım: python3 kapanis.py            -> kapanis-dikey.mp4 (1080x1920) ve kapanis-yatay.mp4 (1920x1080), 30 fps
#           python3 kapanis.py --fps 25   -> 25 fps kopyalar (yatay etkinlik videoları 25 fps ise)
import os, sys, subprocess
from PIL import Image, ImageDraw

IS = os.path.dirname(os.path.abspath(__file__))
FF = os.path.expanduser('~/tools/bin/ffmpeg')
LOGO = Image.open(os.path.join(IS, 'logo-tam.png')).convert('RGBA')
RED = (203, 54, 49)
SURE = 3.0
FPS = int(sys.argv[sys.argv.index('--fps') + 1]) if '--fps' in sys.argv else 30


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def render(W, H, ad):
    lw = round(W / 3) if W < H else round(H / 3 * 1.0)      # dikey: 360 px, yatay: 360 px (ekran yüksekliğinin 1/3'ü)
    base = LOGO.resize((lw * 2, round(lw * 2 * LOGO.height / LOGO.width)), Image.LANCZOS)
    lh = base.height // 2
    cy = H // 2 - 30
    cizgi_y = cy + lh // 2 + 46
    cmd = [FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
           os.path.join(IS, ad)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(round(SURE * FPS)):
        t = n / FPS
        a = ease((t - 0.15) / 0.6)
        s = 0.94 + 0.06 * a
        fr = Image.new('RGBA', (W, H), (255, 255, 255, 255))
        if a > 0:
            w, h = round(lw * s), round(lh * s)
            lg = base.resize((w, h), Image.LANCZOS)
            al = lg.getchannel('A').point(lambda v: int(v * a))
            lg.putalpha(al)
            fr.alpha_composite(lg, ((W - w) // 2, cy - h // 2))
        c = ease((t - 0.45) / 0.5)
        if c > 0:
            yar = 60 * c
            ImageDraw.Draw(fr).rounded_rectangle([W / 2 - yar, cizgi_y, W / 2 + yar, cizgi_y + 8], radius=4, fill=RED + (255,))
        p.stdin.write(fr.convert('RGB').tobytes())
    p.stdin.close()
    p.wait()
    print('tamam:', ad)


if __name__ == '__main__':
    ek = '' if FPS == 30 else f'-{FPS}fps'
    render(1080, 1920, f'kapanis-dikey{ek}.mp4')
    render(1920, 1080, f'kapanis-yatay{ek}.mp4')
