import os
# Sanse taban videosu: kesik segment -> dekupe (rembg isnet + plaka farkı + en büyük parça) -> renk/ışık/cilt -> Sanse zemini
# Kullanım: kur_taban.py <kaynak.mp4> <baslangic> <bitis> <cikti.mp4> <qc.json> [--test t1,t2,...]
import sys, json, subprocess, numpy as np, cv2
from rembg import new_session, remove
from PIL import Image
FF = '/Users/ozanmini/tools/bin/ffmpeg'
K = '/private/tmp/claude-501/s/154152643333/scratchpad/m/'
W, H, FPS = 1080, 1920, 30
src, t0, t1, out, qcf = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
KILIT = [float(x) for x in os.environ['KILIT'].split(',')] if os.environ.get('KILIT') else None
REF = None
test = [float(x) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 and sys.argv[6] == '--test' else None

# ---------- zemin: Firefly (Nano Banana 2) Sanse ofis plakası, sinematik alan derinliği ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
of = Image.open(K + 'zemin/ofis.png').convert('RGB')
of = of.resize((W, int(of.height * W / of.width)), Image.LANCZOS)
of = np.array(of).astype(np.float32)[:H] / 255
of = cv2.GaussianBlur(of, (0, 0), 5.0)                     # f/2 hissi: arka plan yumuşak
of = of * 0.94 + (of - 0.5) * 0.04                          # hafif kontrast
vig = np.clip(1 - 0.30 * (((xx - 540) / 760) ** 2 + ((yy - 900) / 1150) ** 2), 0.62, 1)[..., None]
ZEMIN = np.clip(of * vig, 0, 1)

def zemin(tg):
    return ZEMIN

# ---------- plaka ----------

import onnxruntime as ort
rvm = ort.InferenceSession('/Users/ozanmini/tools/modeller/rvm_resnet50_fp32.onnx', providers=['CoreMLExecutionProvider', 'CPUExecutionProvider'])
rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4
DR = np.array([0.3], np.float32)

def sifirla():
    global rec
    rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4

def dekupe(f8):
    global rec
    x = (f8.astype(np.float32) / 255).transpose(2, 0, 1)[None]
    fgr, pha, *rec = rvm.run(None, {'src': x, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': DR})
    a = pha[0, 0]
    global FGR
    FGR = np.clip(fgr[0].transpose(1, 2, 0), 0, 1)
    b = (a > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(b, 8)
    info = {'parca': int(n - 1)}
    if n > 1:
        big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
        info['alan'] = int(st[big, cv2.CC_STAT_AREA])
        info['kopuk_parca_px'] = [int(st[i, cv2.CC_STAT_AREA]) for i in range(1, n) if i != big and st[i, cv2.CC_STAT_AREA] > 400]
        m = cv2.dilate((lab == big).astype(np.uint8), np.ones((25, 25), np.uint8)) > 0
        a = a * m
    else:
        info['alan'] = 0
    return a, info

def renk(f, a):
    # kenar renk temizliği: yarı saydam saç uçlarında RVM'nin ön plan rengi (eski gri duvar sızmasın)
    w = np.clip((0.985 - a) / 0.25, 0, 1)
    w = np.maximum(w, cv2.GaussianBlur(w, (0, 0), 3))[..., None]
    f = f * (1 - w) + FGR * w
    # cilt: yüz bölgesi + cilt tonu maskesi, kenar koruyan yumuşatma, doku %45 geri
    ycc = cv2.cvtColor((f * 255).astype(np.uint8), cv2.COLOR_RGB2YCrCb).astype(np.float32)
    skin = ((ycc[..., 1] > 135) & (ycc[..., 1] < 175) & (ycc[..., 2] > 85) & (ycc[..., 2] < 128) & (ycc[..., 0] > 70)).astype(np.float32)
    reg = 1.0
    sm = cv2.GaussianBlur(skin * reg * (a > 0.9), (0, 0), 4)[..., None]
    smooth = cv2.bilateralFilter((f * 255).astype(np.uint8), 0, 22, 6).astype(np.float32) / 255
    hf = f - cv2.GaussianBlur(f, (0, 0), 1.2)
    f = f * (1 - sm * 0.75) + (smooth + hf * 0.45) * sm * 0.75
    # sinematik ton: hafif S eğrisi, sıcak cilt orta tonları, serin gölgeler
    l = f.mean(2, keepdims=True)
    f = f + (f - 0.5) * 0.10
    f = f + (0.5 - np.abs(l - 0.5)) * np.array([0.020, 0.006, -0.012])
    f = f + np.clip(0.35 - l, 0, 1) * np.array([-0.03, 0.0, 0.05])
    f = np.clip(f * 1.03, 0, 1)
    return f

def birlestir(f, a, tg):
    z = zemin(tg)
    a = np.clip((a - 0.04) / 0.96, 0, 1) ** 1.15
    a3 = cv2.GaussianBlur(a, (0, 0), 0.7)[..., None]
    # ışık sarması: kenar içine zemin rengi
    kenar = np.clip(a3 - cv2.GaussianBlur(a, (0, 0), 7)[..., None], 0, 1)
    zb = cv2.GaussianBlur(z, (0, 0), 15)
    f = f + (zb - f) * kenar * 0.6
    # arka sol üstten mavi-beyaz kontur ışığı
    sag = np.clip((xx - 380) / 700, 0, 1)[..., None] * np.clip((1500 - yy) / 1500, 0, 1)[..., None]
    f = f + kenar * sag * np.array([1.0, 0.97, 0.92]) * 0.16   # sağdaki pencereden gün ışığı konturu
    # zemine yumuşak gölge (sağ alta)
    sh = cv2.GaussianBlur(np.roll(np.roll(a, -22, 1), 12, 0), (0, 0), 26)[..., None]
    z = z * (1 - sh * 0.22)   # pencere sağda: gölge sola düşer
    o = z * (1 - a3) + f * a3
    o = o + (np.random.rand(H, W, 1).astype(np.float32) - 0.5) * 0.018   # ince gren, katmanları birleştirir
    return np.clip(o, 0, 1)

def oku(ts):
    cmd = [FF, '-v', 'error', '-ss', f'{ts[0]:.3f}', '-i', src, '-t', f'{ts[1]:.3f}', '-vf', f'fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)

qc = []
if test:
    for t in test:
        sifirla()
        for f8 in oku((t - 1.5, 1.5)):
            a, info = dekupe(f8)
        o = birlestir(renk(f8.astype(np.float32) / 255, a), a, t)
        Image.fromarray((o * 255).astype(np.uint8)).save(out.replace('.mp4', f'_{t}.png'))
        mg = f8.astype(np.float32) / 255 * a[..., None] + np.array([1, 0, 1]) * (1 - a[..., None])
        Image.fromarray((mg * 255).astype(np.uint8)).save(out.replace('.mp4', f'_{t}_maske.png'))
        qc.append({'t': t, **info})
else:
    enc = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    am = Image  # noqa
    sifirla()
    for _ in oku((t0 - 1.5, 1.5)): dekupe(_)   # ısınma
    for i, f8 in enumerate(oku((t0, t1 - t0))):
        a, info = dekupe(f8)
        tt = t0 + i / FPS
        # maske kilidi (KILIT=bas,y0): kişi hareketsizken RVM arka plandaki masayı/sandalyeyi
        # içeri almaya başlarsa, y0 altındaki maskeyi son temiz karenin hafif genişletilmiş maskesiyle sınırla
        if KILIT and tt >= KILIT[0]:
            if REF is None: REF = (cv2.dilate(a, np.ones((7, 7), np.uint8)), cv2.erode(a, np.ones((9, 9), np.uint8)))
            y0 = int(KILIT[1]); b = a.copy()
            b[y0:] = np.maximum(np.minimum(a[y0:], REF[0][y0:]), REF[1][y0:])   # ne delik ne taşma
            w = np.clip((np.arange(a.shape[0]) - (y0 - 60)) / 60, 0, 1)[:, None]
            a = a * (1 - w) + b * w
            info['kilit'] = True
        o = birlestir(renk(f8.astype(np.float32) / 255, a), a, tt)
        enc.stdin.write((o * 255).astype(np.uint8).tobytes())
        qc.append({'t': round(t0 + i / FPS, 3), **info})
        if i % 30 == 0:
            cv2.imwrite(out.replace('.mp4', f'_a{i:04d}.png'), (a * 255).astype(np.uint8)[::4, ::4])
    enc.stdin.close(); enc.wait()
json.dump(qc, open(qcf, 'w'))
