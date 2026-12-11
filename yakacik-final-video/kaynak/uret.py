#!/usr/bin/env python3
"""Yakacık Final Okulları – Ertuğ Ertaş röportaj videosu.
Kullanım:  python3 kaynak/uret.py   (iş klasörü içinden)
Çıktı:     yakacik-final-ertug-ertas.mp4 (1080x1920, H.264/AAC)
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = lambda *p: os.path.join(KOK, *p)
TMP = G("kaynak", "_tmp"); os.makedirs(TMP, exist_ok=True)

W, H = 1080, 1920
LACI = (27, 41, 91)      # logodan örneklenen lacivert
KIRMIZI = (225, 38, 42)
FONT_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FONT_M = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

# --- Kurgu: korunacak aralıklar (orijinal saniye) ---
KEEP = [(0.15, 11.35), (12.30, 24.55), (24.90, 30.45)]   # 30.45 sonrası "Teşekkürler" kesildi
XF = 0.15            # kesimlerde yumuşak geçiş
END = 3.5            # kapanış kartı süresi
END_XF = 0.5

def yeni(t):
    """Orijinal zamanı kurgu zaman çizelgesine çevir."""
    off = 0.0
    for i, (a, b) in enumerate(KEEP):
        if a - 0.05 <= t <= b + 0.05:
            return max(0.0, off + (min(max(t, a), b) - a))
        off += (b - a) - XF
    raise ValueError(t)

KURGU_SURE = sum(b - a for a, b in KEEP) - XF * (len(KEEP) - 1)

# --- Altyazılar (orijinal zaman, konuşmacı, metin) ---
S, K = "Sunucu", "Kurucu"
ALTYAZI = [
    (0.55, 3.10, S, "Sayın hocam, Yakacık Final\\NOkullarını kurarken"),
    (3.10, 5.00, S, "nasıl bir eğitim\\Nhayaliniz vardı?"),
    (5.10, 7.40, S, "İçerik kalitesi ve finansal\\Ndenge üzerine"),
    (7.40, 9.10, S, "tek bir başlangıç amacı"),
    (9.10, 11.35, S, "söylemek isteseniz\\Nbu ne olur?"),
    (12.35, 16.05, K, "Kaliteli eğitimi\\Nulaşılabilir fiyata sunmak."),
    (16.10, 18.10, S, "Peki Yakacık Final\\NOkullarının geleceğine"),
    (18.10, 20.10, S, "ve uzun yıllar burada"),
    (20.10, 22.00, S, "eğitim vermeye devam\\Nedeceğine ilişkin"),
    (22.00, 23.50, S, "bir güvenceniz var mı?"),
    (23.55, 24.55, K, "Tabii ki var."),
    (24.90, 27.20, K, "Biz burayı 40 yıllığına\\Nkiraladık."),
    (27.25, 28.80, K, "E bu demek oluyor ki"),
    (28.80, 30.45, K, "33 yıl daha buradayız."),
]
# Kurucunun konuştuğu aralıklar (isim bandı + ses dengesi)
KURUCU = [(12.30, 16.05), (23.55, 30.45)]

def ass_zaman(t):
    cs = int(round(t * 100)); return f"{cs//360000}:{cs//6000%60:02d}:{cs//100%60:02d}.{cs%100:02d}"

def ass_renk(rgb):
    r, g, b = rgb; return f"&H00{b:02X}{g:02X}{r:02X}"

def altyazi_yaz():
    p = os.path.join(TMP, "altyazi.ass")
    stil = "Fontname: Inter ExtraBold"
    satirlar = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    ]
    for ad, renk in (("Sunucu", LACI), ("Kurucu", KIRMIZI)):
        satirlar.append(f"Style: {ad},Inter ExtraBold,68,&H00FFFFFF,&H00FFFFFF,{ass_renk(renk)},&H50000000,0,0,0,0,100,100,0,0,1,10,3,2,140,140,385,1")
    satirlar += ["", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for a, b, kim, metin in ALTYAZI:
        satirlar.append(f"Dialogue: 0,{ass_zaman(yeni(a))},{ass_zaman(yeni(b))},{kim},,0,0,0,,{{\\fad(80,80)}}{metin}")
    open(p, "w", encoding="utf-8").write("\n".join(satirlar) + "\n")
    return p

def logo_kirp():
    im = Image.open(G("girdi", "logo.png")).convert("RGBA")
    return im.crop((262, 225, 1660, 1176))

def golgeli_kart(boyut, yaricap, renk, golge=18):
    w, h = boyut
    kat = Image.new("RGBA", (w + 2 * golge, h + 2 * golge), (0, 0, 0, 0))
    m = Image.new("L", kat.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((golge, golge + 4, golge + w, golge + h + 4), yaricap, fill=90)
    m = m.filter(ImageFilter.GaussianBlur(golge / 2))
    kat.paste((0, 0, 0, 255), (0, 0), m)
    ImageDraw.Draw(kat).rounded_rectangle((golge, golge, golge + w, golge + h), yaricap, fill=renk)
    return kat, golge

def logo_karti():
    """Zeminsiz logo: renkler korunur, okunurluk için ince beyaz kontür + yumuşak gölge."""
    logo = logo_kirp()
    lh = 190; lw = round(logo.width * lh / logo.height)
    logo = logo.resize((lw, lh), Image.LANCZOS)
    m = 22
    tuval = Image.new("RGBA", (lw + 2 * m, lh + 2 * m), (0, 0, 0, 0))
    tuval.alpha_composite(logo, (m, m))
    a = tuval.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    kontur = a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1.2))
    golge = a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.55))
    out = Image.new("RGBA", tuval.size, (0, 0, 0, 0))
    gk = Image.new("RGBA", tuval.size, (0, 0, 0, 0)); gk.putalpha(golge)
    out.alpha_composite(gk, (0, 4))
    bk = Image.new("RGBA", tuval.size, (255, 255, 255, 0)); bk.putalpha(kontur)
    out.alpha_composite(bk)
    out.alpha_composite(tuval)
    p = os.path.join(TMP, "logo_kart.png"); out.save(p)
    return p, out.size, m

def isim_bandi():
    f1 = ImageFont.truetype(FONT_B, 60); f2 = ImageFont.truetype(FONT_M, 36)
    ad, unvan = "Ertuğ Ertaş", "KURUCU"
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    b1 = d.textbbox((0, 0), ad, font=f1); b2 = d.textbbox((0, 0), unvan, font=f2)
    pad, bar = 34, 14
    w1 = bar + pad + (b1[2] - b1[0]) + pad + 10
    h1 = 98
    w2 = (b2[2] - b2[0]) + 2 * 26; h2 = 54
    im = Image.new("RGBA", (max(w1, w2) + 30, h1 + h2 + 30), (0, 0, 0, 0))
    # gölge
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rectangle((6, 10, w1 + 6, h1 + 10), fill=110)
    m = m.filter(ImageFilter.GaussianBlur(8)); im.paste((0, 0, 0, 255), (0, 0), m)
    dr = ImageDraw.Draw(im)
    dr.rectangle((0, 0, w1, h1), fill=LACI + (255,))
    dr.rectangle((0, 0, bar, h1), fill=KIRMIZI + (255,))
    dr.text((bar + pad - b1[0], (h1 - (b1[3] - b1[1])) / 2 - b1[1]), ad, font=f1, fill="white")
    dr.rectangle((bar, h1, bar + w2, h1 + h2), fill=KIRMIZI + (255,))
    dr.text((bar + 26 - b2[0], h1 + (h2 - (b2[3] - b2[1])) / 2 - b2[1]), unvan, font=f2, fill="white")
    p = os.path.join(TMP, "isim_bandi.png"); im.save(p)
    return p, im.size

def kapanis():
    im = Image.new("RGB", (W, H), "white")
    logo = logo_kirp(); lw = 760; logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
    im.paste(logo, ((W - lw) // 2, (H - logo.height) // 2 - 40), logo)
    p = os.path.join(TMP, "kapanis.png"); im.save(p)
    return p

def main():
    ass = altyazi_yaz()
    logo_p, (lkw, lkh), lg = logo_karti()
    band_p, (bw, bh) = isim_bandi()
    son_p = kapanis()

    # Logo kartı: alt orta, alt kenardan ~150 px yukarıda (Reels/Shorts arayüzünden uzak)
    lx, ly = (W - lkw) // 2, H - 150 - lkh + lg
    # İsim bandı: sol, altyazının üstünde
    bx, by = 80, 250   # üstte, Reels/Shorts üst menüsünün altında; video boyunca sabit

    # Ses: orijinal zaman çizelgesinde kurucu sesini yükselt (yaklaşık 11 dB fark)
    vol = "1+between(t,12.30,16.05)*2.55+between(t,23.55,24.60)*4.6+between(t,24.60,30.45)*2.45"
    ses_on = (f"highpass=f=85,arnndn=m={G('kaynak','cb.rnnn')}:mix=0.85,"
              f"volume='{vol}':eval=frame,"
              "equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=2,deesser=i=0.3")

    fc = []
    fc.append(f"[0:a]{ses_on},asplit={len(KEEP)}" + "".join(f"[as{i}]" for i in range(len(KEEP))))
    fc.append(f"[0:v]scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6,eq=contrast=1.03:saturation=1.04,fps=30,format=yuv420p,split={len(KEEP)}"
              + "".join(f"[vs{i}]" for i in range(len(KEEP))))
    for i, (a, b) in enumerate(KEEP):
        fc.append(f"[vs{i}]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
        fc.append(f"[as{i}]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}]")
    # kesimleri birleştir
    vprev, aprev, uz = "v0", "a0", KEEP[0][1] - KEEP[0][0]
    for i in range(1, len(KEEP)):
        off = uz - XF
        fc.append(f"[{vprev}][v{i}]xfade=transition=fade:duration={XF}:offset={off:.3f}[vx{i}]")
        fc.append(f"[{aprev}][a{i}]acrossfade=d={XF}:c1=tri:c2=tri[ax{i}]")
        vprev, aprev = f"vx{i}", f"ax{i}"
        uz = off + (KEEP[i][1] - KEEP[i][0])
    # ses: dinamik + loudness (sosyal medya -14 LUFS)
    fc.append(f"[{aprev}]acompressor=threshold=-22dB:ratio=3:attack=8:release=200:makeup=2,"
              f"loudnorm=I=-14:TP=-1.5:LRA=7,aformat=sample_rates=48000:channel_layouts=stereo,"
              f"afade=t=out:st={uz-0.25:.3f}:d=0.25[asp]")
    # bindirmeler
    fc.append(f"[1:v]format=rgba[lk]")
    fc.append(f"[{vprev}][lk]overlay={lx}:{ly}:format=auto[vl]")
    t0 = 0.3
    x = f"if(lt(t,{t0}+0.45),{bx}-({bw}+{bx})*pow(1-(t-{t0})/0.45,3),{bx})"
    fc.append(f"[2:v]format=rgba,fade=t=out:st={uz-END_XF-0.3:.2f}:d=0.3:alpha=1[bdf]")
    fc.append(f"[vl][bdf]overlay=x='{x}':y={by}:enable='gte(t,{t0})':eval=frame[vb]")
    cur = "vb"
    fc.append(f"[{cur}]ass={ass}:fontsdir=/usr/share/fonts/opentype/inter,format=yuv420p[vmain]")
    # kapanış kartı
    fc.append(f"[3:v]scale={W}:{H},fps=30,format=yuv420p,trim=0:{END},setpts=PTS-STARTPTS[vend]")
    fc.append(f"[vmain][vend]xfade=transition=fade:duration={END_XF}:offset={uz-END_XF:.3f}[vout]")
    fc.append(f"[asp]apad=whole_dur={uz-END_XF+END:.3f}[aout]")

    cmd = ["ffmpeg", "-y", "-v", "error", "-i", G("girdi", "ham-video.mov"),
           "-loop", "1", "-i", logo_p, "-loop", "1", "-i", band_p, "-loop", "1", "-t", str(END + 1), "-i", son_p,
           "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
           "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest",
           G("yakacik-final-ertug-ertas.mp4")]
    subprocess.run(cmd, check=True)
    print("tamam:", G("yakacik-final-ertug-ertas.mp4"))

if __name__ == "__main__":
    main()
