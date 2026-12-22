#!/usr/bin/env python3
"""beste.py notalarini Logic'in Steinway ornekleriyle calar (numpy+scipy: ~/tools/venv-rembg).
Kullanim: seslendir.py <notalar.txt> <cikti.wav> <sure>"""
import struct, subprocess, sys, numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.io import wavfile
SR = 44100; L = "/Library/Application Support/Logic/"
exs = open(L+"Sampler Instruments/01 Acoustic Pianos/Steinway Grand Piano 2.exs", "rb").read()
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", L+"EXS Factory Samples/01 Acoustic Pianos/Steinway Piano_consolidated.caf",
                      "-f", "s16le", "-"], capture_output=True, check=True).stdout
W = np.frombuffer(raw, "<i2").reshape(-1, 2)
Z, i = [], 0
while i+84 <= len(exs):
    sig, sz = struct.unpack_from("<II", exs, i)
    if (sig >> 24) & 15 == 1:
        b = exs[i:i+84+sz]; st, _, _, en = struct.unpack_from("<4I", b, 96)
        Z.append((b[85], struct.unpack("b", b[86:87])[0], b[90], b[91], st, en, struct.unpack_from("<i", b, 172)[0]))
    i += 84+sz
def bul(p, gr): return next(z for z in Z if z[2] <= p <= z[3] and z[6] in gr)
sure = float(sys.argv[3]); T = int(sure*SR); mix = np.zeros((T+SR*20, 2), np.float32)
for l in open(sys.argv[1]):
    t, d, p, v = map(float, l.split()); p = int(p)
    k, fine, _, _, st, en, _ = bul(p, range(4, 8))          # tek, yumusak-orta katman: tini hep ayni
    r = 2**((p-k+fine/100)/12); m = min(int((d+1.2)*SR), int((en-st-4)/r)); x = np.arange(m)*r
    j = x.astype(int); fr = (x-j)[:, None].astype(np.float32); s = W[st:en].astype(np.float32)/32768
    y = s[j]*(1-fr) + s[j+1]*fr
    env = np.ones(m, np.float32); q = min(int(d*SR), m); env[q:] = np.exp(-np.arange(m-q)/(SR*.28))
    env[-400:] *= np.linspace(1, 0, 400); a = int(t*SR); mix[a:a+m] += y*env[:, None]*(v/60)**1.7
mix = mix[:T]
mix = sosfilt(butter(1, 5200, "low", fs=SR, output="sos"), mix, axis=0)*.75 + mix*.25   # kece yumusakligi
rng = np.random.default_rng(3); n = int(3.2*SR); tt = np.arange(n)/SR
ir = rng.standard_normal((n, 2))*np.exp(-tt*2.1)[:, None]; ir[:int(.02*SR)] = 0
ir = sosfilt(butter(2, [180, 3800], "band", fs=SR, output="sos"), ir, axis=0); ir /= np.sqrt((ir**2).sum(0))
wet = np.stack([fftconvolve(mix[:, c], ir[:, c])[:T] for c in (0, 1)], 1)
o = mix + wet*.32; f = int(2.6*SR); o[-f:] *= (np.cos(np.linspace(0, np.pi, f))[:, None]+1)/2
o *= .7/np.abs(o).max(); wavfile.write(sys.argv[2], SR, (o*32767).astype(np.int16))
