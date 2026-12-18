#!/usr/bin/env python3
"""Çengelköy Final – Şiir Dinletisi 2026 (17 Aralık) dikey Reels.

Ham klipler: Mini_MAN/mandalin-claude/marka/cengelkoy-final/Şiir Dinletisi - Çengelköy Final 2026/
Çıktı     : aynı klasörde cikti/Siir-Dinletisi-Cengelkoy-Final-2026-v1.mp4

Akış: sahne dekoru + başlık -> afiş -> portre sergisi -> piyano -> kürsü ->
okuyucular (dosya sırası) -> iki "ses anı" (müzik kısılır, şiir duyulur) ->
geniş sahne -> standart siyah logo kapanışı. Alt ortada beyaz yazılı logo.
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = "/Volumes/Mini_MAN/mandalin-claude/marka/cengelkoy-final/Şiir Dinletisi - Çengelköy Final 2026"
LOGO_DIR = "/Volumes/Mini_MAN/mandalin-claude/marka/cengelkoy-final/logo"
MUSIC = os.path.join(HERE, "muzik.m4a")  # YouTube: Jurrivh – "First Love" (_vZOEQCYSaY)
OUT_DIR = os.path.join(RAW, "cikti")
WORK = os.environ.get("WORK", "/private/tmp/claude-501/s/638918568964/scratchpad/siir/work")
VERSION = os.environ.get("V", "v1")
FF = os.path.expanduser("~/tools/bin/ffmpeg")
FONT_I = "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"
FONT_R = "/System/Library/Fonts/Supplemental/Georgia.ttf"
W, H, FPS, X = 1080, 1920, 30, 0.45  # X = çapraz geçiş süresi

# (dosya, başlangıç sn, süre sn, tür)  tür: b=sessiz montaj, v=ses anı, a=salon sesi kısık
S = [
    ("20261217_140232.mp4", 6.0, 4.6, "b"),   # sahne dekoru + başlık
    ("POSTER", 0, 3.4, "b"),                   # afiş fotoğrafı
    ("20261217_135501.mp4", 3.0, 2.6, "b"),   # portre sergisi
    ("20261217_135600.mp4", 3.5, 2.6, "b"),
    ("20261217_135720.mp4", 4.0, 2.6, "b"),
    ("20261217_135903.mp4", 3.0, 3.0, "b"),   # piyano
    ("20261217_140445.mp4", 1.5, 2.8, "b"),   # kürsü
    ("20261217_141551.mp4", 0.4, 2.4, "b"),
    ("20261217_141637.mp4", 3.0, 2.4, "b"),
    ("20261217_141753.mp4", 5.0, 2.4, "b"),
    ("20261217_141853.mp4", 6.0, 2.4, "b"),
    ("20261217_141939.mp4", 1.5, 2.6, "a"),   # salon
    ("20261217_142007.mp4", 6.0, 2.4, "b"),
    ("20261217_142155.mp4", 5.0, 2.4, "b"),
    ("20261217_142252.mp4", 9.0, 2.4, "b"),
    ("20261217_142448.mp4", 8.0, 2.4, "b"),
    ("20261217_142629.mp4", 3.0, 2.4, "b"),
    ("20261217_142719.mp4", 9.0, 2.4, "b"),
    ("20261217_142909.mp4", 34.15, 7.85, "v"),  # bankta okuyan öğrenci (ses anı 1)
    ("20261217_143220.mp4", 7.0, 2.4, "b"),
    ("20261217_143344.mp4", 7.0, 2.4, "b"),
    ("20261217_143502.mp4", 6.0, 2.4, "b"),
    ("20261217_143616.mp4", 3.3, 9.3, "v"),   # ses anı 2
    ("20261217_143716.mp4", 8.0, 2.4, "b"),
    ("20261217_143823.mp4", 7.0, 2.4, "b"),
    ("20261217_143915.mp4", 6.0, 2.4, "b"),
    ("20261217_144015.mp4", 9.0, 2.4, "b"),
    ("20261217_144122.mp4", 7.0, 2.4, "b"),
    ("20261217_144215.mp4", 10.8, 2.4, "b"),
    ("20261217_144421.mp4", 8.0, 3.4, "b"),   # geniş sahne
    ("ENDCARD", 0, 3.2, "b"),
]
VOICE_GAIN = {"20261217_142909.mp4": 3.5, "20261217_143616.mp4": -3.0}  # dB, ~-16 LUFS'a


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); sys.exit(1)


GRADE = "eq=contrast=1.04:saturation=1.08:gamma=0.98"


def render_segments():
    os.makedirs(WORK, exist_ok=True)
    for i, (f, st, d, k) in enumerate(S):
        out = f"{WORK}/seg{i:02d}.mov"
        if os.path.exists(out) and not os.environ.get("FORCE"):
            continue
        if f == "POSTER":
            img = os.path.join(RAW, "WhatsApp Image 2026-12-17 at 14.23.49.jpeg")
            n = int(d * FPS)
            vf = (f"scale=2160:3840,zoompan=z='1.0+0.08*on/{n}':x='iw/2-(iw/zoom/2)':"
                  f"y='ih*0.42-(ih/zoom*0.42)':d={n}:s={W}x{H}:fps={FPS},{GRADE},format=yuv420p")
            cmd = [FF, "-y", "-loop", "1", "-i", img, "-f", "lavfi", "-i",
                   "anullsrc=r=48000:cl=stereo", "-t", str(d), "-vf", vf]
        elif f == "ENDCARD":
            cmd = [FF, "-y", "-i", os.path.join(LOGO_DIR, "bitis-karti-1080x1920.mp4"),
                   "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(d),
                   "-vf", f"fps={FPS},scale={W}:{H},format=yuv420p", "-map", "0:v", "-map", "1:a"]
        else:
            # hafif yavaş itme (1.00 -> 1.04) el kamerası planlarına sinematik his verir
            n = int(d * FPS)
            vf = (f"scale={W}:{H}:flags=lanczos,fps={FPS},"
                  f"scale=w='{W}*(1+0.04*n/{n})':h='{H}*(1+0.04*n/{n})':eval=frame,"
                  f"crop={W}:{H},{GRADE},format=yuv420p")
            cmd = [FF, "-y", "-ss", str(st), "-i", os.path.join(RAW, f), "-t", str(d),
                   "-vf", vf, "-af", "aresample=48000", "-ac", "2"]
        cmd += ["-c:v", "libx264", "-preset", "fast", "-crf", "16", "-c:a", "pcm_s16le",
                *(["-shortest"] if f in ("POSTER", "ENDCARD") else []), out]
        run(cmd)
        print("seg", i, f, d)


def starts():
    t, out = 0.0, []
    for (_, _, d, _) in S:
        out.append(t); t += d - X
    return out, t + X  # toplam


def duck_expr(windows, total):
    """Müzik ses zarfı: ses anlarında 0.12'ye iner, 0.6 sn rampalarla."""
    lo, r = 0.12, 0.6
    e = "1"
    for a, b in windows:
        # pencere: a-r..a rampa aşağı, b..b+r rampa yukarı
        seg = (f"if(between(t,{a-r:.3f},{a:.3f}),1-(1-{lo})*(t-{a-r:.3f})/{r},"
               f"if(between(t,{a:.3f},{b:.3f}),{lo},"
               f"if(between(t,{b:.3f},{b+r:.3f}),{lo}+(1-{lo})*(t-{b:.3f})/{r},")
        e = seg + e + ")))"
    return e


def build():
    st, total = starts()
    n = len(S)
    os.makedirs(OUT_DIR, exist_ok=True)
    inputs = []
    for i in range(n):
        inputs += ["-i", f"{WORK}/seg{i:02d}.mov"]
    inputs += ["-loop", "1", "-i", os.path.join(LOGO_DIR, "logo-beyaz-yazi.png")]
    inputs += ["-i", MUSIC]
    LI, MI = n, n + 1

    with open(f"{WORK}/title1.txt", "w") as fh: fh.write("Şiir Dinletisi")
    with open(f"{WORK}/title2.txt", "w") as fh: fh.write("17 Aralık 2026")
    with open(f"{WORK}/title3.txt", "w") as fh: fh.write("TÜRK DİLİ VE EDEBİYATI ZÜMRESİ")

    fc = []
    # görüntü: xfade zinciri
    prev = "0:v"
    for i in range(1, n):
        off = st[i]
        lab = f"x{i}"
        fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={X}:offset={off:.3f}[{lab}]")
        prev = lab
    # başlık (ilk plan)
    al = "if(lt(t,0.5),0,if(lt(t,1.3),(t-0.5)/0.8,if(lt(t,3.6),1,if(lt(t,4.2),(4.2-t)/0.6,0))))"
    al2 = "if(lt(t,1.0),0,if(lt(t,1.8),(t-1.0)/0.8,if(lt(t,3.6),1,if(lt(t,4.2),(4.2-t)/0.6,0))))"
    # başlık altı yumuşak karartma (yalnız ilk planda, sönerek)
    fc.append(f"color=black:s={W}x{H}:d={S[0][2]},format=rgba,colorchannelmixer=aa=0.32,"
              f"fade=out:st=3.6:d=0.8:alpha=1[dim]")
    fc.append(f"[{prev}][dim]overlay=eof_action=pass[pd]")
    prev = "pd"
    fc.append(
        f"[{prev}]drawtext=fontfile='{FONT_I}':textfile='{WORK}/title1.txt':fontsize=128:"
        f"fontcolor=white:x=(w-tw)/2:y=330:shadowcolor=black@0.55:shadowx=0:shadowy=4:alpha='{al}',"
        f"drawtext=fontfile='{FONT_R}':textfile='{WORK}/title2.txt':fontsize=50:"
        f"fontcolor=white:x=(w-tw)/2:y=500:shadowcolor=black@0.55:shadowx=0:shadowy=3:alpha='{al2}',"
        f"drawtext=fontfile='{FONT_R}':textfile='{WORK}/title3.txt':fontsize=30:"
        f"fontcolor=white@0.9:x=(w-tw)/2:y=580:shadowcolor=black@0.55:shadowx=0:shadowy=2:alpha='{al2}'[vt]")
    # logo: afişten kapanış kartına kadar alt ortada, yumuşak gölgeli
    lw = 200
    lh = round(905 * lw / 956)
    ly = H - 290 - lh
    t_on, t_off = st[1] + 0.2, st[n - 1]
    fc.append(f"[{LI}:v]scale={lw}:-1,format=rgba,trim=duration={total:.3f},"
              f"fade=in:st={t_on:.2f}:d=0.6:alpha=1,fade=out:st={t_off-0.2:.2f}:d=0.5:alpha=1,split[lg][lgs]")
    fc.append("[lgs]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.7,boxblur=8:2[sh]")
    fc.append(f"[vt][sh]overlay=x=(W-w)/2:y={ly+3}[v1];[v1][lg]overlay=x=(W-w)/2:y={ly},format=yuv420p[vout]")

    # ses
    windows, mix = [], ["[mus]"]
    for i, (f, s0, d, k) in enumerate(S):
        if k == "v":
            a, b = st[i] + 0.15, st[i] + d - 0.35
            windows.append((a, b))
            g = VOICE_GAIN.get(f, 0)
            fc.append(f"[{i}:a]highpass=f=90,volume={g}dB,afade=t=in:d=0.5,"
                      f"afade=t=out:st={d-0.8:.2f}:d=0.8,adelay={int(st[i]*1000)}:all=1[va{i}]")
            mix.append(f"[va{i}]")
        elif k == "a":
            fc.append(f"[{i}:a]volume=0.35,afade=t=in:d=0.4,afade=t=out:st={d-0.5:.2f}:d=0.5,"
                      f"adelay={int(st[i]*1000)}:all=1[va{i}]")
            mix.append(f"[va{i}]")
    fc.append(f"[{MI}:a]aresample=48000,atrim=0:{total:.3f},volume='{duck_expr(windows, total)}':eval=frame,"
              f"afade=t=in:d=0.8,afade=t=out:st={total-3.0:.2f}:d=3.0[mus]")
    fc.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,"
              f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[aout]")

    script = f"{WORK}/fc.txt"
    with open(script, "w") as fh: fh.write(";\n".join(fc))
    out = os.path.join(OUT_DIR, f"Siir-Dinletisi-Cengelkoy-Final-2026-{VERSION}.mp4")
    cmd = [FF, "-y", *inputs, "-filter_complex_script", script, "-map", "[vout]", "-map", "[aout]",
           "-t", f"{total:.3f}", "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "19",
           "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
           "-movflags", "+faststart", out]
    run(cmd)
    print("OK", out, f"{total:.2f}s")
    for (a, b) in windows: print("ses anı", round(a, 2), round(b, 2))


if __name__ == "__main__":
    render_segments()
    build()
