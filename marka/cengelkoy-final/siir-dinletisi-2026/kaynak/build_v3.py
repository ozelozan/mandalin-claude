#!/usr/bin/env python3
"""Çengelköy Final – Şiir Dinletisi 2026, v3: v2 + kullanılmayan öğrenciler müzikli ara bölümlerde;
ses↔montaj geçişleri 0,8 sn yumuşak. Önceki not (v2): ~1 dk, iyi okuyanların kendi sesiyle.

v1'den fark: montaj yerine 5 okuyucudan tam dizeler (transkript.json ile dize
sınırından kesildi), altyazılı; fon müziği çok alçakta ("duygusal şiir fon
müziği", YouTube 4v6WSGEIypg), yalnız açılışta ve kapanışta duyulur.
"""
import os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = "/Volumes/Mini_MAN/mandalin-claude/marka/cengelkoy-final/Şiir Dinletisi - Çengelköy Final 2026"
LOGO_DIR = "/Volumes/Mini_MAN/mandalin-claude/marka/cengelkoy-final/logo"
MUSIC = os.path.join(HERE, "muzik-v2.m4a")
OUT_DIR = os.path.join(RAW, "cikti")
WORK = os.environ.get("WORK", "/private/tmp/claude-501/s/638918568964/scratchpad/siir/work3")
VERSION = os.environ.get("V", "v3")
FF = os.path.expanduser("~/tools/bin/ffmpeg")
FONT_I = "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"
FONT_R = "/System/Library/Fonts/Supplemental/Georgia.ttf"
W, H, FPS, X = 1080, 1920, 30, 0.45
XV = 0.8  # okuma (ses) planına giriş/çıkış geçişi

# (dosya, başlangıç, süre, tür, altyazılar[(başla, bitir, "satır1 / satır2")] — saniyeler klip içinden)
S = [
    ("20261217_140232.mp4", 6.0, 4.2, "b", []),
    ("20261217_135600.mp4", 3.5, 2.7, "b", []),   # portre sergisi
    ("20261217_135903.mp4", 3.0, 2.8, "b", []),   # piyano
    ("20261217_141551.mp4", 0.4, 2.2, "b", []),
    ("20261217_141637.mp4", 3.0, 2.2, "b", []),
    ("20261217_141753.mp4", 5.0, 2.2, "b", []),
    ("20261217_142252.mp4", 9.45, 8.55, "v", [
        (9.62, 11.85, "Çok sevmeyeceksin mesela."),
        (11.92, 14.9, "O daha az severse kırılırsın."),
        (15.02, 17.95, "Ve zaten genellikle / o daha az sever seni.")]),
    ("20261217_141853.mp4", 6.0, 2.2, "b", []),
    ("20261217_142007.mp4", 6.0, 2.2, "b", []),
    ("20261217_142155.mp4", 5.0, 2.2, "b", []),
    ("20261217_142448.mp4", 8.0, 2.2, "b", []),
    ("20261217_143344.mp4", 0.0, 7.85, "v", [
        (0.0, 1.6, "Ben buradayım."),
        (1.68, 4.2, "İçimde köpek gibi / havlayan yalnızlık."),
        (4.3, 6.4, "Belki gelmem, gelemem."),
        (6.48, 7.85, "Beş dakika bekle, git.")]),
    ("20261217_142629.mp4", 3.0, 2.2, "b", []),
    ("20261217_142719.mp4", 9.0, 2.2, "b", []),
    ("20261217_142909.mp4", 34.15, 2.8, "b", []),
    ("20261217_143220.mp4", 7.0, 2.2, "b", []),
    ("20261217_143716.mp4", 8.05, 9.85, "v", [
        (8.24, 12.35, "Yani ben seni sevdiğim zaman / ayrılık kurşun kadar ağır,"),
        (12.46, 15.0, "gülüşün kadar / felaketiydi yaşamanın."),
        (15.14, 17.9, "Yine de bir adın / kalmalı geriye.")]),
    ("20261217_143502.mp4", 6.0, 2.2, "b", []),
    ("20261217_143823.mp4", 0.0, 9.95, "v", [
        (0.0, 3.85, "Memleket isterim. / Gök mavi, dal yeşil, tarla sarı olsun."),
        (3.92, 6.15, "Kuşların, çiçeklerin / diyarı olsun."),
        (6.26, 9.95, "Memleket isterim. / Ne başta dert, ne gönülde hasret olsun.")]),
    ("20261217_143915.mp4", 6.0, 2.2, "b", []),
    ("20261217_144015.mp4", 9.0, 2.2, "b", []),
    ("20261217_144122.mp4", 0.0, 10.15, "v", [
        (0.0, 4.0, "Dokunabilir misiniz / gözyaşlarıma, ellerinizle?"),
        (4.12, 6.35, "Bilmezdim şarkıların / bu kadar güzel,"),
        (6.44, 10.15, "kelimelerinse kifayetsiz olduğunu, / bu derde düşmeden önce.")]),
    ("20261217_144215.mp4", 10.8, 2.2, "b", []),
    ("20261217_144421.mp4", 8.0, 3.2, "b", []),
    ("20261217_141939.mp4", 1.5, 2.8, "a", []),   # salon alkışı
    ("ENDCARD", 0, 3.2, "b", []),
]
TARGET = -16.0  # ses anları hedef LUFS


def run(cmd, capture=False):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); sys.exit(1)
    return r.stderr


GRADE = "eq=contrast=1.04:saturation=1.08:gamma=0.98"


def render_segments():
    os.makedirs(WORK, exist_ok=True)
    for i, (f, st, d, k, _) in enumerate(S):
        out = f"{WORK}/seg{i:02d}.mov"
        if os.path.exists(out) and not os.environ.get("FORCE"):
            continue
        if f == "ENDCARD":
            cmd = [FF, "-y", "-i", os.path.join(LOGO_DIR, "bitis-karti-1080x1920.mp4"),
                   "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", str(d),
                   "-vf", f"fps={FPS},scale={W}:{H},format=yuv420p", "-map", "0:v", "-map", "1:a", "-shortest"]
        else:
            n = int(d * FPS)
            z = 0.03 if k == "v" else 0.04
            vf = (f"scale={W}:{H}:flags=lanczos,fps={FPS},"
                  f"scale=w='{W}*(1+{z}*n/{n})':h='{H}*(1+{z}*n/{n})':eval=frame,"
                  f"crop={W}:{H},{GRADE},format=yuv420p")
            cmd = [FF, "-y", "-ss", str(st), "-i", os.path.join(RAW, f), "-t", str(d),
                   "-vf", vf, "-af", "aresample=48000", "-ac", "2"]
        run(cmd + ["-c:v", "libx264", "-preset", "fast", "-crf", "16", "-c:a", "pcm_s16le", out])
        print("seg", i, f, d)


def lufs(path):
    e = run([FF, "-nostats", "-i", path, "-af", "highpass=f=90,ebur128", "-f", "null", "-"])
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", e)
    return float(m[-1])


def xd(i):
    """i. planın girişindeki geçiş süresi (i>=1)."""
    return XV if "v" in (S[i][3], S[i - 1][3]) else X


def starts():
    t, out = 0.0, [0.0]
    for i in range(1, len(S)):
        t += S[i - 1][2] - xd(i)
        out.append(t)
    return out, t + S[-1][2]


def esc(p):
    return p.replace("'", r"\'")


def build():
    st, total = starts()
    n = len(S)
    os.makedirs(OUT_DIR, exist_ok=True)
    inputs = []
    for i in range(n):
        inputs += ["-i", f"{WORK}/seg{i:02d}.mov"]
    inputs += ["-loop", "1", "-i", os.path.join(LOGO_DIR, "logo-beyaz-yazi.png"), "-i", MUSIC]
    LI, MI = n, n + 1

    txt = {}
    def tf(key, s):
        p = f"{WORK}/{key}.txt"
        open(p, "w").write(s); return p

    fc, prev = [], "0:v"
    for i in range(1, n):
        fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={xd(i)}:offset={st[i]:.3f}[x{i}]")
        prev = f"x{i}"
    # açılış karartması + başlık
    fc.append(f"color=black:s={W}x{H}:d={S[0][2]},format=rgba,colorchannelmixer=aa=0.32,"
              f"fade=out:st=3.3:d=0.8:alpha=1[dim]")
    fc.append(f"[{prev}][dim]overlay=eof_action=pass[pd]")
    al = "if(lt(t,0.4),0,if(lt(t,1.1),(t-0.4)/0.7,if(lt(t,3.3),1,if(lt(t,3.9),(3.9-t)/0.6,0))))"
    al2 = "if(lt(t,0.8),0,if(lt(t,1.5),(t-0.8)/0.7,if(lt(t,3.3),1,if(lt(t,3.9),(3.9-t)/0.6,0))))"
    sh = "shadowcolor=black@0.55:shadowx=0:shadowy=4"
    dt = [f"drawtext=fontfile='{FONT_I}':textfile='{tf('t1','Şiir Dinletisi')}':fontsize=128:fontcolor=white:x=(w-tw)/2:y=330:{sh}:alpha='{al}'",
          f"drawtext=fontfile='{FONT_R}':textfile='{tf('t2','17 Aralık 2026')}':fontsize=50:fontcolor=white:x=(w-tw)/2:y=500:{sh}:alpha='{al2}'",
          f"drawtext=fontfile='{FONT_R}':textfile='{tf('t3','TÜRK DİLİ VE EDEBİYATI ZÜMRESİ')}':fontsize=30:fontcolor=white@0.9:x=(w-tw)/2:y=580:{sh}:alpha='{al2}'"]
    # altyazılar: alt satırın tabanı sabit (y_alt), üst satır üstüne
    FS, LH, Y_BOT = 52, 78, 1320
    k = 0
    for i, (f, s0, d, kind, cues) in enumerate(S):
        for (a, b, text) in cues:
            ta, tb = st[i] + (a - s0), st[i] + (b - s0)
            ta = max(ta, st[i] + 0.25); tb = min(tb, st[i] + d - 0.15)
            fa = f"if(lt(t,{ta+0.18:.2f}),(t-{ta:.2f})/0.18,if(gt(t,{tb-0.18:.2f}),({tb:.2f}-t)/0.18,1))"
            lines = [x.strip() for x in text.split("/")]
            for j, line in enumerate(lines):
                y = Y_BOT - (len(lines) - 1 - j) * LH
                dt.append(f"drawtext=fontfile='{FONT_I}':textfile='{tf(f'c{k}', line)}':fontsize={FS}:"
                          f"fontcolor=white:x=(w-tw)/2:y={y}:box=1:boxcolor=black@0.42:boxborderw=14:"
                          f"shadowcolor=black@0.6:shadowx=0:shadowy=3:enable='between(t,{ta:.2f},{tb:.2f})':alpha='{fa}'")
                k += 1
    fc.append("[pd]" + ",".join(dt) + "[vt]")
    # logo
    lw = 200; lh = round(905 * lw / 956); ly = H - 290 - lh
    t_on, t_off = st[1] + 0.2, st[n - 1]
    fc.append(f"[{LI}:v]scale={lw}:-1,format=rgba,trim=duration={total:.3f},"
              f"fade=in:st={t_on:.2f}:d=0.6:alpha=1,fade=out:st={t_off-0.2:.2f}:d=0.5:alpha=1,split[lg][lgs]")
    fc.append("[lgs]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.7,boxblur=8:2[sh]")
    fc.append(f"[vt][sh]overlay=x=(W-w)/2:y={ly+3}[v1];[v1][lg]overlay=x=(W-w)/2:y={ly},format=yuv420p[vout]")

    # ses: okumalar hedef seviyeye; müzik açılışta 1, okumalarda 0.14, alkış/kapanışta 0.7
    mix = ["[mus]"]
    for i, (f, s0, d, kind, _) in enumerate(S):
        if kind == "v":
            g = TARGET - lufs(f"{WORK}/seg{i:02d}.mov")
            fc.append(f"[{i}:a]highpass=f=90,volume={g:.1f}dB,afade=t=in:d=0.12,"
                      f"afade=t=out:st={d-0.35:.2f}:d=0.35,adelay={int(st[i]*1000)}:all=1[va{i}]")
            mix.append(f"[va{i}]")
        elif kind == "a":
            g = -20 - lufs(f"{WORK}/seg{i:02d}.mov")
            fc.append(f"[{i}:a]volume={g:.1f}dB,afade=t=in:d=0.5,afade=t=out:st={d-0.6:.2f}:d=0.6,"
                      f"adelay={int(st[i]*1000)}:all=1[va{i}]")
            mix.append(f"[va{i}]")
    # müzik zarfı: ara bölümlerde 0.85, her okumada 0.14'e iner (0.6 sn rampa, son kelimeyle birlikte yükselir)
    lo, hi, r = 0.14, 0.85, 0.6
    env = f"{hi}"
    for i, x in enumerate(S):
        if x[3] != "v": continue
        a, b = st[i] - 0.05, st[i] + x[2] - 0.55
        env = (f"if(between(t,{a-r:.2f},{a:.2f}),{hi}-({hi}-{lo})*(t-{a-r:.2f})/{r},"
               f"if(between(t,{a:.2f},{b:.2f}),{lo},"
               f"if(between(t,{b:.2f},{b+r:.2f}),{lo}+({hi}-{lo})*(t-{b:.2f})/{r},{env})))")
    fc.append(f"[{MI}:a]aresample=48000,atrim=0:{total:.3f},volume='{env}':eval=frame,"
              f"afade=t=in:d=0.8,afade=t=out:st={total-2.8:.2f}:d=2.8[mus]")
    fc.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,"
              f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[aout]")

    script = f"{WORK}/fc.txt"
    open(script, "w").write(";\n".join(fc))
    out = os.path.join(OUT_DIR, f"Siir-Dinletisi-Cengelkoy-Final-2026-{VERSION}.mp4")
    run([FF, "-y", *inputs, "-filter_complex_script", script, "-map", "[vout]", "-map", "[aout]",
         "-t", f"{total:.3f}", "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "19",
         "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", out])
    print("OK", out, f"{total:.2f}s")


if __name__ == "__main__":
    render_segments()
    build()
