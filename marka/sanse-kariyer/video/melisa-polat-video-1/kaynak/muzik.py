# Sanse fon müziği: sözsüz, tek parça, geçişsiz. D majör, 96 bpm; yumuşak pad + pluck arpej + hafif shaker. numpy sentez.
import numpy as np, subprocess, sys
SR = 48000; BPM = 96; BEAT = 60 / BPM; DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 47.0
t = np.arange(int(SR * DUR)) / SR
def hz(m): return 440 * 2 ** ((m - 69) / 12)
prog = [[50, 57, 62, 66], [45, 57, 61, 64], [47, 59, 62, 66], [43, 55, 59, 62]]  # D A Bm G
bar = 4 * BEAT
out = np.zeros_like(t); rng = np.random.default_rng(7)
# pad
for i in range(int(DUR / bar) + 1):
    s0 = i * bar; idx = (t >= s0) & (t < s0 + bar + 0.6)
    tt = t[idx] - s0
    env = np.minimum(1, tt / 0.6) * np.clip((bar + 0.6 - tt) / 0.6, 0, 1)
    for m in prog[i % 4]:
        for d in (-0.08, 0.08):
            f = hz(m + d)
            out[idx] += 0.022 * env * (np.sin(2*np.pi*f*tt) + 0.25*np.sin(4*np.pi*f*tt) + 0.08*np.sin(6*np.pi*f*tt))
# pluck arpej (8'lik)
step = BEAT / 2
for k in range(int(DUR / step)):
    s0 = k * step; ch = prog[int(s0 // bar) % 4]
    m = [ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[2] + 12][k % 4]
    n = int(SR * 0.9); i0 = int(s0 * SR); i1 = min(len(t), i0 + n); tt = np.arange(i1 - i0) / SR
    f = hz(m); v = 0.05 if k % 2 == 0 else 0.035
    out[i0:i1] += v * np.exp(-tt * 5.5) * (np.sin(2*np.pi*f*tt) + 0.3*np.sin(4*np.pi*f*tt)*np.exp(-tt*9))
# yumuşak bas (her ölçü başı + 3. vuruş)
for k in range(int(DUR / BEAT)):
    if k % 4 not in (0, 2): continue
    s0 = k * BEAT; ch = prog[int(s0 // bar) % 4]; f = hz(ch[0] - 12)
    i0 = int(s0 * SR); i1 = min(len(t), i0 + int(SR * BEAT * 1.8)); tt = np.arange(i1 - i0) / SR
    out[i0:i1] += 0.09 * np.minimum(1, tt / 0.01) * np.exp(-tt * 2.2) * np.sin(2*np.pi*f*tt)
# shaker (16'lık, çok hafif)
for k in range(int(DUR / (BEAT / 4))):
    i0 = int(k * BEAT / 4 * SR); n = int(SR * 0.05); i1 = min(len(t), i0 + n)
    nz = rng.standard_normal(i1 - i0); nz = np.diff(np.concatenate([[0], nz]))
    out[i0:i1] += (0.010 if k % 2 else 0.016) * nz * np.exp(-np.arange(i1 - i0) / SR * 70)
# giriş/çıkış
out *= np.minimum(1, t / 1.2) * np.clip((DUR - t) / 2.5, 0, 1)
# basit oda yankısı
d = int(SR * 0.11); rv = np.zeros_like(out)
for j, g in enumerate([0.35, 0.22, 0.14, 0.08]): rv[d*(j+1):] += g * out[:-d*(j+1)]
out = out + 0.5 * rv
out = out / np.abs(out).max() * 0.7
st = np.stack([out, np.roll(out, int(SR * 0.012))], 1).astype(np.float32)
subprocess.run(['/Users/ozanmini/tools/bin/ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', sys.argv[1]], input=st.tobytes(), check=True)
