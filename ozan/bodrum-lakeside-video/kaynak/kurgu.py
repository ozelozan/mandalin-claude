#!/usr/bin/env python3
"""Bodrum Lakeside ev turu: insansiz planlar, yumusak gecis, sadece muzik.
Kullanim: kurgu.py <ham.mp4> <muzik.wav> <cikti.mp4>   (muzik '-' ise yalniz sureyi yazar)"""
import subprocess, sys
XF = 0.6
# (baslangic, bitis, not) - ham videodaki saniyeler
P = [
 (3.6, 12.8, "balkon: koltuk > manzara > masa"),
 (21.3, 26.6, "gol manzarasi"),
 (33.2, 37.4, "balkon masa"),
 (47.6, 54.0, "salon"),
 (61.2, 66.0, "salon > kahve kosesi"),
 (73.0, 76.4, "mutfak > salon"),
 (79.6, 83.8, "mutfak tezgah"),
 (167.8, 170.5, "hol, isikli ayna"),
 (101.6, 105.2, "banyo"),
 (129.7, 133.2, "banyo isikli ayna"),
 (182.7, 186.3, "yatak odasi"),
 (193.0, 198.6, "giyinme odasi"),
 (209.6, 212.6, "giyinme odasi ayna"),
 (225.6, 228.0, "ikinci yatak odasi"),
 (232.2, 235.4, "ikinci yatak odasi yataklar"),
 (254.6, 257.8, "bahce masa"),
 (267.7, 270.7, "bahce agac"),
 (322.4, 326.6, "teras"),
 (306.0, 309.8, "cimen, begonvil"),
 (298.6, 303.6, "begonvil, kapanis"),
]
top = sum(b - a for a, b, _ in P) - XF * (len(P) - 1)
if __name__ == "__main__":
    ham, muzik, cikti = sys.argv[1:4]
    print("sure %.2f" % top)
    t = 0
    for a, b, n in P:
        print("%5.1f  %s" % (t, n)); t += b - a - XF
    if muzik == "-": sys.exit()
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for a, b, _ in P: cmd += ["-ss", str(a), "-t", "%.3f" % (b - a), "-i", ham]
    cmd += ["-i", muzik]
    f = []
    for i in range(len(P)):
        # hol planinda 169.70-169.84 arasi anlik netlik kaybi: o kareler atilip ara kare uretilir
        fix = "select='not(between(t,1.87,2.07))',minterpolate=fps=25:mi_mode=mci," if P[i][2].startswith("hol") else ""
        # deshake KULLANMA: olculdu, ham cekimden 3-5 kat fazla titreme ve tirtikli kenar yapiyor
        f.append(f"[{i}:v]fps=25,{fix}"
                 "scale=1080:1920:flags=lanczos,setsar=1,cas=0.35,"
                 "eq=contrast=1.03:saturation=1.07:gamma=1.03,"
                 f"format=yuv420p,settb=AVTB,setpts=PTS-STARTPTS[v{i}]")
    o, last = 0, "v0"
    for i in range(1, len(P)):
        o += P[i-1][1] - P[i-1][0] - XF
        f.append(f"[{last}][v{i}]xfade=transition=fade:duration={XF}:offset={o:.3f}[x{i}]"); last = f"x{i}"
    f.append(f"[{last}]fade=out:st={top-1.8:.3f}:d=1.8[v]")
    cmd += ["-filter_complex", ";".join(f), "-map", "[v]", "-map", f"{len(P)}:a", "-t", "%.3f" % top,
            "-c:v", "libx264", "-preset", "slow", "-crf", "19", "-maxrate", "9M", "-bufsize", "18M",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", cikti]
    subprocess.run(cmd, check=True)
