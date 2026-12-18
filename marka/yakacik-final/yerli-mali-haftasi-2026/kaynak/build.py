# Yakacık Final İlkokulu - Yerli Malı Haftası "Yedi Bölge, Tek Ülke: Türkiye!" Reels'i (dikey 1080x1920, 30 fps)
# Kullanım: python3 build.py [çıktı.mp4] [--kare SN,SN,...]   (--kare: tek kare önizleme PNG, gecici/ içine)
# 18 Ara: Doğu Anadolu (IMG_6976, dikey) başa eklendi, tam ekran; 7 bölge tamam.
# Ozan'ın isteği (17 Ara 2026): videolar KESİLMEDEN tam kullanılır, yalnız bozuk anlar (savrulma, yere dönen kamera)
# çıkarılır. Yatay video ortada beyaz çerçeveli panelde, zemin aynı görüntünün bulanık hali (videoya göre değişir).
# Üstte "YERLİ MALI HAFTASI" etiketi + o anki bölge adı ve kısa satır; altta slogan ve logo (amblem renkli, yazı beyaz).
# Bölge değişiminde kırmızı perde kartı sağdan girip sola çıkar. Müzik v2: 'Turkish Instrumental Music - 3 Minutes of
# Happy Turkish Dance Music' (YouTube 0pVkOzK1lmY, 'No Vocals', 122 BPM), baştan tek parça. v1: 'Instrumental Turkish Lounge
# Music - Kanun & Guitar' derlemesinin ilk parçasından kesintisiz kesit (kaynak/muzik-v1-kanun-gitar.m4a), sonu 3 sn fade.
# Son: Yakacık Final STANDART KAPANIŞ (../../standart-kapanis/kapanis-dikey.mp4), beyaza çözülerek.
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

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
XI = 0.25                   # aynı video içinde çıkarılan bozuk anın yerindeki çapraz geçiş
XV = 0.30                   # videolar arası çapraz geçiş
GIRIS = 1.7                 # açılış kartı süresi (ilk kare donuk bekler, video kartın arkasında başlamaz)
KART_GIR, KART_DUR, KART_CIK = 0.28, 0.40, 0.28
PW, PH, C = 1016, 572, 12   # 16:9 panel ve beyaz çerçeve
LOGO_ALT = H - 250          # logo alt kenarı (Instagram arayüz payı)
UST_Y = 230                 # üst yazı bloğunun başladığı yer

# (ham video, bölge anahtarı, bölge adı satırları, alt satır, çıkarılacak bozuk aralıklar [(bas, son)])
VIDEO = [
    ('IMG_6976', 'doguanadolu', ['DOĞU ANADOLU', 'BÖLGESİ'], 'Kayısı, bakır ve yöresel el emeği', []),
    ('IMG_6984', 'ege', ['EGE BÖLGESİ'], 'Antik kentler, pamuk ve Pamukkale', []),
    ('IMG_6983', 'akdeniz', ['AKDENİZ BÖLGESİ'], 'Narenciyenin bereketi, yöresel kıyafetler', [(15.0, 15.95)]),
    ('IMG_6987', 'guneydogu', ['GÜNEYDOĞU ANADOLU', 'BÖLGESİ'], "Fıstık, bakır ve Nemrut'un tarihi", []),
    ('IMG_6988', 'icanadolu', ['İÇ ANADOLU BÖLGESİ'], 'Mantı, Ankara tava ve el emeği', [(1.0, 2.05)]),
    ('IMG_6985', 'karadeniz', ['KARADENİZ BÖLGESİ'], "Fındık, horon ve Sümela", [(0.95, 1.55), (19.55, 20.15)]),
    ('IMG_6989', 'marmara', ['MARMARA BÖLGESİ'], "Lezzetler ve Trakya'nın kültürü", [(5.3, 6.05), (17.05, 18.8)]),
    ('IMG_6990', 'marmara', ['MARMARA BÖLGESİ'], 'İstanbul: vapurlar, Kız Kulesi, tramvay', []),
]
DIKEY = {'IMG_6976'}        # dikey çekim: panelsiz, tam ekran (yalnız ilk video olabilir, tek parça)
KART_SATIR = {'doguanadolu': ['DOĞU', 'ANADOLU'], 'ege': ['EGE'], 'akdeniz': ['AKDENİZ'], 'guneydogu': ['GÜNEYDOĞU', 'ANADOLU'],
              'icanadolu': ['İÇ ANADOLU'], 'karadeniz': ['KARADENİZ'], 'marmara': ['MARMARA']}
MESAJ_SURE = 4.6            # son videonun son bu kadar saniyesinde mesaj yazısı
MESAJ = ('YAKACIK FİNAL İLKOKULU', ['Üreten, paylaşan ve', 'değerlerini tanıyan', 'nesiller için…'])


def sure(ad):
    return float(subprocess.check_output([FF.replace('ffmpeg', 'ffprobe'), '-v', 'error', '-show_entries',
                                          'format=duration', '-of', 'csv=p=0', os.path.join(HAM, ad + '.mp4')]))


# parçalar: (video indeksi, kaynak baş, kaynak son)
PARCA = []
for vi, (ad, _, _, _, kes) in enumerate(VIDEO):
    bas, son = 0.0, sure(ad) - 0.05
    for a, b in kes:
        PARCA.append((vi, bas, a))
        bas = b
    PARCA.append((vi, bas, son))

# zaman çizelgesi (açılış beklemesi dahil): parça başları ve video başları
P_BAS = []
t = GIRIS
for k, (vi, a, b) in enumerate(PARCA):
    if k:
        t -= XI if PARCA[k - 1][0] == vi else XV
    P_BAS.append(t)
    t += b - a
T_KAP = t - XV                       # standart kapanışa geçiş
SON = round(T_KAP + KAPANIS_SURE + XV, 3)
V_BAS = [next(P_BAS[k] for k, p in enumerate(PARCA) if p[0] == vi) for vi in range(len(VIDEO))]


def golge_metin(k, xy, s, f, anchor='ma', blur=9, alfa=230):
    gl = Image.new('RGBA', k.size, (0, 0, 0, 0))
    ImageDraw.Draw(gl).text((xy[0] + 3, xy[1] + 5), s, font=f, fill=(0, 0, 0, alfa), anchor=anchor)
    k.alpha_composite(gl.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(k).text(xy, s, font=f, fill=WHITE, anchor=anchor)


def ust_blok(ad, etiket, buyuk, kucuk, italik_buyuk=False, alt_y=None):
    """Üst yazı: kırmızı etiket, beyaz büyük satır(lar), kırmızı çizgi, italik alt satır.
    alt_y verilirse blok alt kenarı oraya hizalanır (panelle eşit boşluk). Döner: blok yüksekliği."""
    olc = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    fk = ImageFont.truetype(F_BL, 34)
    if italik_buyuk:
        fb = ImageFont.truetype(F_BI, 66)
    else:
        boy = 74
        fb = ImageFont.truetype(F_BL, boy)
        while max(olc.textlength(s, font=fb) for s in buyuk) > W - 110:
            boy -= 2
            fb = ImageFont.truetype(F_BL, boy)
    fi = ImageFont.truetype(F_BI, 46)
    # yerleşim (göreli y): her öğe (tür, y, ...) ; gerçek mürekkep sınırlarıyla
    ogeler, y = [], 0
    ph = 64
    ogeler.append(('etiket', y))
    y += ph + 34
    for s in buyuk:
        bb = olc.textbbox((W / 2, y), s, font=fb, anchor='ma')
        ust_bosluk = bb[1] - y
        ogeler.append(('buyuk', y - ust_bosluk, s))
        y = bb[3] - ust_bosluk + 14
    y += 6
    ogeler.append(('cizgi', y))
    y += 9
    if kucuk:
        y += 22
        bb = olc.textbbox((W / 2, y), kucuk, font=fi, anchor='ma')
        ogeler.append(('kucuk', y - (bb[1] - y), kucuk))
        y = bb[3] - (bb[1] - y)
    yuk = y
    dy = UST_Y if alt_y is None else alt_y - yuk
    k = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for o in ogeler:
        oy = o[1] + dy
        if o[0] == 'etiket':
            d = ImageDraw.Draw(k)
            tw = d.textlength(etiket, font=fk)
            pw = tw + 48
            d.rounded_rectangle([(W - pw) / 2, oy, (W + pw) / 2, oy + ph], radius=12, fill=RED + (255,))
            d.text((W / 2, oy + ph / 2 + 1), etiket, font=fk, fill=WHITE, anchor='mm')
        elif o[0] == 'buyuk':
            golge_metin(k, (W / 2, oy), o[2], fb)
        elif o[0] == 'cizgi':
            ImageDraw.Draw(k).rounded_rectangle([W / 2 - 55, oy, W / 2 + 55, oy + 9], radius=4, fill=RED + (255,))
        else:
            golge_metin(k, (W / 2, oy), o[2], fi, blur=7)
    k.save(os.path.join(GEC, ad))
    return yuk


def sabit_katman(panel_ust, dosya='sabit.png', panel=True):
    """Panel çerçevesi + gölge, üst/alt karartma, slogan ve logo. Döner: panel sol üst (çerçeve dahil)."""
    k = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for y0, h0, ters, a in [(0, 760, True, 150), (H - 760, 760, False, 175)]:
        g = Image.new('L', (1, h0))
        for y in range(h0):
            r = 1 - y / (h0 - 1) if ters else y / (h0 - 1)
            g.putpixel((0, y), int(a * r ** 1.4))
        sl = Image.new('RGBA', (W, h0), (0, 0, 0, 255))
        sl.putalpha(g.resize((W, h0)))
        k.alpha_composite(sl, (0, y0))
    cw, ch = PW + 2 * C, PH + 2 * C
    px, py = (W - cw) // 2, panel_ust
    if panel:
        gol = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(gol).rectangle([px + 8, py + 22, px + cw + 8, py + ch + 22], fill=(0, 0, 0, 160))
        k.alpha_composite(gol.filter(ImageFilter.GaussianBlur(22)))
        ImageDraw.Draw(k).rectangle([px, py, px + cw - 1, py + ch - 1], fill=WHITE + (255,))
    isaret = Image.open(os.path.join(IS, 'logo-isaret.png')).convert('RGBA')
    isaret = isaret.resize((140, round(140 * isaret.height / isaret.width)), Image.LANCZOS)
    yazi = Image.open(os.path.join(IS, 'logo-yazi.png')).convert('RGBA')
    yw = 310
    yazi = yazi.resize((yw, round(yw * yazi.height / yazi.width)), Image.LANCZOS)
    beyaz = Image.new('RGBA', yazi.size, WHITE + (255,))
    beyaz.putalpha(yazi.getchannel('A'))
    logo_ust = LOGO_ALT - yazi.height - 14 - isaret.height
    k.alpha_composite(isaret, ((W - isaret.width) // 2, logo_ust))
    k.alpha_composite(beyaz, ((W - yw) // 2, LOGO_ALT - yazi.height))
    # slogan: panel altı ile logo üstü arasında, eşit boşlukla
    fs = ImageFont.truetype(F_BI, 50)
    d = ImageDraw.Draw(k)
    s = 'Yedi Bölge, Tek Ülke: Türkiye!'
    bb = d.textbbox((0, 0), s, font=fs)
    sh = bb[3] - bb[1]
    alt = py + ch
    bosluk = (logo_ust - alt - sh - 9 - 18) / 2
    sy = alt + bosluk
    golge_metin(k, (W / 2, sy - bb[1]), s, fs, blur=7)
    ImageDraw.Draw(k).rounded_rectangle([W / 2 - 40, sy + sh + 18, W / 2 + 40, sy + sh + 27], radius=4, fill=RED + (255,))
    k.save(os.path.join(GEC, dosya))
    return px, py


def kart_katmani(ad, satirlar, alt):
    """Kırmızı perde kartı: büyük beyaz yazı, üstte YERLİ MALI HAFTASI, altta (varsa) BÖLGESİ ve beyaz çizgi."""
    k = Image.new('RGBA', (W, H), RED + (255,))
    d = ImageDraw.Draw(k)
    boy = 150
    f = ImageFont.truetype(F_BL, boy)
    while max(d.textlength(s, font=f) for s in satirlar) > W - 120:
        boy -= 6
        f = ImageFont.truetype(F_BL, boy)
    lh = int(boy * 1.08)
    blok = lh * len(satirlar) + (84 if alt else 0)
    y = (H - blok) / 2 - 40
    d.text((W / 2, y - 70), ' '.join('YERLİ MALI HAFTASI'), font=ImageFont.truetype(F_B, 32),
           fill=(255, 255, 255, 215), anchor='mm')
    for s in satirlar:
        d.text((W / 2, y), s, font=f, fill=WHITE, anchor='ma')
        alt_kenar = d.textbbox((W / 2, y), s, font=f, anchor='ma')[3]
        y += lh
    y = max(y, alt_kenar)
    if alt:
        y += 30
        d.text((W / 2, y), ' '.join(alt), font=ImageFont.truetype(F_B, 46), fill=WHITE, anchor='ma')
        y += 84
    else:
        y += 34
    d.rounded_rectangle([W / 2 - 70, y, W / 2 + 70, y + 10], radius=5, fill=WHITE)
    d.rectangle([0, 0, 13, H], fill=WHITE)
    d.rectangle([W - 14, 0, W, H], fill=WHITE)
    k.save(os.path.join(GEC, ad))


def hazirla():
    girdiler, zincir = [], []

    def ekle(*a):
        girdiler.extend(a)
        return sum(1 for x in girdiler if x == '-i') - 1

    def sabit_girdi(yol):
        return ekle('-loop', '1', '-framerate', str(FPS), '-t', f'{SON:.3f}', '-i', yol)

    # üst yazılar: her video için bir PNG; panel en alçak bloğun altına
    altlar, gruplar, onceki_bolge = [], [], None
    for vi, (ad, bolge, buyuk, kucuk, _) in enumerate(VIDEO):
        png = f'ust-{vi}.png'
        altlar.append(ust_blok(png, 'YERLİ MALI HAFTASI', buyuk, kucuk))
        gruplar.append((V_BAS[vi], png, bolge != onceki_bolge, bolge))
        onceki_bolge = bolge
    altlar.append(ust_blok('ust-mesaj.png', MESAJ[0], MESAJ[1], None, italik_buyuk=True))
    panel_ust = UST_Y + max(altlar) + 50
    for vi, (ad, bolge, buyuk, kucuk, _) in enumerate(VIDEO):
        ust_blok(f'ust-{vi}.png', 'YERLİ MALI HAFTASI', buyuk, kucuk, alt_y=panel_ust - 50)
    ust_blok('ust-mesaj.png', MESAJ[0], MESAJ[1], None, italik_buyuk=True, alt_y=panel_ust - 50)
    px, py = sabit_katman(panel_ust)

    sabit_katman(panel_ust, 'sabit-dikey.png', panel=False)
    dikey_bas = VIDEO[0][0] in DIKEY
    assert all(VIDEO[PARCA[k][0]][0] not in DIKEY for k in range(1, len(PARCA))), 'dikey video yalnız başta, tek parça'

    # parçalar
    for k, (vi, a, b) in enumerate(PARCA):
        n = ekle('-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', os.path.join(HAM, VIDEO[vi][0] + '.mp4'))
        zincir.append(f'[{n}:v]fps={FPS},setsar=1,format=yuv420p,trim=0:{b - a:.3f},setpts=PTS-STARTPTS[p{k}]')
    ns = sabit_girdi(os.path.join(GEC, 'sabit.png'))
    if dikey_bas:
        # dikey açılış: tam ekran, üst/alt karartma + slogan + logo (panelsiz)
        uz_a = GIRIS + PARCA[0][2] - PARCA[0][1]
        nd = sabit_girdi(os.path.join(GEC, 'sabit-dikey.png'))
        zincir.append(f'[p0]tpad=start_duration={GIRIS}:start_mode=clone,eq=contrast=1.04:saturation=1.08,'
                      f'scale={W}:{H},setsar=1[da]')
        zincir.append(f'[da][{nd}:v]overlay=0:0:shortest=1,format=yuv420p[A]')
        ilk, onceki, uz = 2, 'p1', PARCA[1][2] - PARCA[1][1]
    else:
        zincir.append(f'[p0]tpad=start_duration={GIRIS}:start_mode=clone[q0]')
        ilk, onceki, uz = 1, 'q0', GIRIS + PARCA[0][2] - PARCA[0][1]
    for k in range(ilk, len(PARCA)):
        x = XI if PARCA[k - 1][0] == PARCA[k][0] else XV
        zincir.append(f'[{onceki}][p{k}]xfade=transition=fade:duration={x}:offset={uz - x:.3f}[q{k}]')
        onceki, uz = f'q{k}', uz - x + PARCA[k][2] - PARCA[k][1]
    zincir.append(f'[{onceki}]eq=contrast=1.04:saturation=1.08,split[ya][yb]')
    # zemin: aynı görüntü, dikeye doldurulmuş, bulanık ve koyu
    zincir.append(f'[ya]scale=-2:480,crop=270:480,boxblur=14:3,scale={W}:{H},eq=brightness=-0.16:saturation=0.95[zemin]')
    zincir.append(f'[yb]scale={PW}:{PH}:flags=lanczos,unsharp=5:5:0.6[on]')
    zincir.append(f'[zemin][{ns}:v]overlay=0:0:shortest=1[z1]')
    zincir.append(f'[z1][on]overlay={px + C}:{py + C},format=yuv420p[B]')
    if dikey_bas:
        zincir.append(f'[A][B]xfade=transition=fade:duration={XV}:offset={uz_a - XV:.3f}[z2]')
    else:
        zincir.append('[B]null[z2]')
    onceki = 'z2'

    # üst yazılar: bölge değişiminde kartın altında değişir, aynı bölgede yumuşak geçiş
    t_mesaj = T_KAP - MESAJ_SURE
    liste = gruplar + [(t_mesaj, 'ust-mesaj.png', False, None)]
    sinir = [g[0] for g in liste] + [T_KAP + XV]
    kartlar = []
    for j, (t0, png, kartli, bolge) in enumerate(liste):
        t1 = sinir[j + 1]
        kartli = kartli and j > 0
        a = 0.0 if j == 0 else (t0 + XV / 2 - 0.05 if kartli else t0 - 0.2)
        sonraki_kartli = j + 1 < len(liste) and liste[j + 1][2]
        b = t1 + XV / 2 if sonraki_kartli else t1 + 0.2
        nm = sabit_girdi(os.path.join(GEC, png))
        fin = 0.01 if (kartli or j == 0) else 0.4
        fout = 0.01 if sonraki_kartli else 0.4
        zincir.append(f'[{nm}:v]format=rgba,fade=t=in:st={a:.3f}:d={fin}:alpha=1,'
                      f'fade=t=out:st={b - fout:.3f}:d={fout}:alpha=1[u{j}]')
        zincir.append(f"[{onceki}][u{j}]overlay=0:0:enable='between(t,{a - 0.01:.3f},{b:.3f})'[uo{j}]")
        onceki = f'uo{j}'
        if kartli:
            kartlar.append((t0 + XV / 2, bolge))

    # açılış kartı (ilk kare donukken) + bölge kartları
    kart_katmani('kart-giris.png', ['YEDİ BÖLGE,', 'TEK ÜLKE:', 'TÜRKİYE!'], '')
    nk = sabit_girdi(os.path.join(GEC, 'kart-giris.png'))
    c0 = GIRIS - KART_CIK
    zincir.append(f"[{onceki}][{nk}:v]overlay=x='if(lt(t,{c0:.3f}),0,-{W}*pow((t-{c0:.3f})/{KART_CIK},3))':y=0:"
                  f"enable='lte(t,{GIRIS + 0.02:.3f})'[kg]")
    onceki = 'kg'
    for j, (c, bolge) in enumerate(kartlar):
        png = f'kart-{bolge}.png'
        kart_katmani(png, KART_SATIR[bolge], 'BÖLGESİ')
        nk = sabit_girdi(os.path.join(GEC, png))
        g0, g1 = c - KART_DUR / 2 - KART_GIR, c - KART_DUR / 2
        c0, c1 = c + KART_DUR / 2, c + KART_DUR / 2 + KART_CIK
        xe = (f"if(lt(t,{g1:.3f}),{W}*(1-(1-pow(1-(t-{g0:.3f})/{KART_GIR},3))),"
              f"if(lt(t,{c0:.3f}),0,-{W}*pow((t-{c0:.3f})/{KART_CIK},3)))")
        zincir.append(f"[{onceki}][{nk}:v]overlay=x='{xe}':y=0:enable='between(t,{g0:.3f},{c1:.3f})'[kk{j}]")
        onceki = f'kk{j}'

    nkp = ekle('-i', KAPANIS)
    zincir.append(f'[{nkp}:v]fps={FPS},scale={W}:{H},setsar=1,format=yuv420p[sk]')
    zincir.append(f'[{onceki}]format=yuv420p,trim=0:{T_KAP + XV + 0.5:.3f}[ana]')
    zincir.append(f'[ana][sk]xfade=transition=fadewhite:duration={XV + 0.2}:offset={T_KAP:.3f},format=yuv420p[v]')
    muz = os.path.join(IS, 'muzik.m4a')
    if os.path.exists(muz):
        na = ekle('-i', muz)
        zincir.append(f'[{na}:a]atrim=0:{SON:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,'
                      f'afade=t=in:d=0.15,afade=t=out:st={SON - 3.0:.3f}:d=3.0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]')
    else:
        na = ekle('-f', 'lavfi', '-t', f'{SON:.3f}', '-i', 'anullsrc=r=48000:cl=stereo')
        zincir.append(f'[{na}:a]anull[a]')
    return girdiler, ';'.join(zincir)


if __name__ == '__main__':
    cikti = next((a for a in sys.argv[1:] if a.endswith('.mp4')),
                 os.path.join(KOK, 'cikti', 'Yakacik-Final-Yerli-Mali-Haftasi-Reels-v2.mp4'))
    girdiler, graf = hazirla()
    print('video başları:', [round(v, 2) for v in V_BAS], 'kapanış:', round(T_KAP, 2), 'son:', SON)
    if '--kare' in sys.argv:
        kareler = sys.argv[sys.argv.index('--kare') + 1].split(',')
        sel = '+'.join(f'eq(n\\,{round(float(s) * FPS)})' for s in kareler)
        cmd = [FF, '-v', 'error', '-y'] + girdiler + ['-filter_complex', graf + f';[a]anullsink;[v]select=\'{sel}\'[k]',
                                                       '-map', '[k]', '-vsync', '0', os.path.join(GEC, 'kare-%02d.png')]
    else:
        cmd = [FF, '-v', 'error', '-stats', '-y'] + girdiler + ['-filter_complex', graf, '-map', '[v]', '-map', '[a]',
               '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-maxrate', '4.8M', '-bufsize', '9.6M', '-profile:v', 'high',
               '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '128k', '-t', str(SON), '-movflags', '+faststart', cikti]
    subprocess.run(cmd, check=True)
    print('tamam:', cikti)
