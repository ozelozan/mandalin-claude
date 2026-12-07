"""Final Okulları 2026 videosunun son sahnesindeki 4 logoyu silip
Çengelköy Final Okulları logosunu ortalı koyar.
Kullanım: python logo_degistir.py <girdi.mp4> <logo.png> <cikti.mp4>
"""
import subprocess, sys
import cv2, numpy as np

GIRDI, LOGO, CIKTI = sys.argv[1:4]
FF = "ffmpeg"
W, H, FPS = 368, 640, 25

# Her logonun sütun aralığı ve belirmeye başladığı kare
# (x0, x1, belirdiği kare, kayan kırmızı bandın bu sütunları terk ettiği kare)
LOGOLAR = [(66, 126, 733, 734), (124, 183, 734, 735), (181, 241, 737, 737), (239, 304, 740, 740)]
Y0, Y1, Y1_SON = 272, 326, 333   # bant geçerken alt sınır Y1, geçtikten sonra Y1_SON (elmas uçları)
YENI_BASLA, YENI_SURE = 733, 14  # yeni logonun giriş karesi ve süresi (kare)

# Yeni logo: genişliğin ~1/3'ü, yatayda ortalı, alttaki hashtag'e eski boşlukla otursun
lw = 124
src = cv2.imread(LOGO, cv2.IMREAD_UNCHANGED)
lh = round(src.shape[0] * lw / src.shape[1])
LOGO_ALT = 329
def logo_hazirla(olcek):
    w = max(2, round(lw * olcek)); h = max(2, round(lh * olcek))
    im = cv2.resize(src, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    return im
def bindir(kare, alfa_carpan, olcek):
    im = logo_hazirla(olcek)
    h, w = im.shape[:2]
    cx, cy = W / 2, LOGO_ALT - lh / 2
    x0, y0 = round(cx - w / 2), round(cy - h / 2)
    a = im[..., 3:4] * alfa_carpan
    bolge = kare[y0:y0 + h, x0:x0 + w].astype(np.float32) / 255
    bolge = im[..., :3] * a + bolge * (1 - a)
    kare[y0:y0 + h, x0:x0 + w] = np.clip(bolge * 255 + 0.5, 0, 255).astype(np.uint8)

def temizle(kare, n):
    mask = np.zeros((H, W), np.uint8)
    for x0, x1, bas, bant in LOGOLAR:
        if n >= bas:
            mask[Y0:(Y1_SON if n >= bant else Y1), x0:x1] = 255
    if not mask.any():
        return kare
    dolu = cv2.inpaint(kare, mask, 6, cv2.INPAINT_TELEA)
    # dolgu sınırını yumuşat, dolgu içini hafif bulanıklaştır (çizgi izlerini sil)
    yum = cv2.GaussianBlur(dolu, (0, 0), 4)
    m = cv2.GaussianBlur(mask.astype(np.float32) / 255, (0, 0), 1.5)[..., None]
    m = np.minimum(m * 1.0, 1)
    ic = dolu.astype(np.float32) * 0.35 + yum.astype(np.float32) * 0.65
    sonuc = kare.astype(np.float32) * (1 - m) + ic * m
    return np.clip(sonuc + 0.5, 0, 255).astype(np.uint8)

def ease(t):
    return 1 - (1 - t) ** 3

# Kaynak BT.709 sınırlı aralık. Değişmeyen kareler/pikseller YUV olarak aynen aktarılır.
def yuv2bgr(Y, U, V):
    y = (Y.astype(np.float32) - 16) * (255 / 219)
    u = (np.repeat(np.repeat(U, 2, 0), 2, 1).astype(np.float32) - 128) * (255 / 224)
    v = (np.repeat(np.repeat(V, 2, 0), 2, 1).astype(np.float32) - 128) * (255 / 224)
    r = y + 1.5748 * v; g = y - 0.1873 * u - 0.4681 * v; b = y + 1.8556 * u
    return np.clip(np.stack([b, g, r], -1) + 0.5, 0, 255).astype(np.uint8)
def bgr2yuv(bgr):
    b, g, r = [bgr[..., i].astype(np.float32) for i in range(3)]
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    u = (b - y) / 1.8556; v = (r - y) / 1.5748
    Y = y * 219 / 255 + 16
    U = u * 224 / 255 + 128; V = v * 224 / 255 + 128
    U = U.reshape(H // 2, 2, W // 2, 2).mean((1, 3)); V = V.reshape(H // 2, 2, W // 2, 2).mean((1, 3))
    c = lambda a: np.clip(a + 0.5, 0, 255).astype(np.uint8)
    return c(Y), c(U), c(V)

oku = subprocess.Popen([FF, "-v", "error", "-i", GIRDI, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"],
                       stdout=subprocess.PIPE)
yaz = subprocess.Popen([FF, "-v", "error", "-y",
                        "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-i", GIRDI, "-map", "0:v", "-map", "1:a", "-c:a", "copy",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "8", "-profile:v", "high",
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                        "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", CIKTI],
                       stdin=subprocess.PIPE)
n = 0
boy = W * H * 3 // 2
while True:
    b = oku.stdout.read(boy)
    if len(b) < boy:
        break
    if n >= 733:
        a = np.frombuffer(b, np.uint8)
        Y = a[:W * H].reshape(H, W); U = a[W * H:W * H * 5 // 4].reshape(H // 2, W // 2)
        V = a[W * H * 5 // 4:].reshape(H // 2, W // 2)
        orj = yuv2bgr(Y, U, V)
        kare = temizle(orj.copy(), n)
        if n >= YENI_BASLA:
            t = min(1, (n - YENI_BASLA + 1) / YENI_SURE)
            bindir(kare, ease(t), 0.9 + 0.1 * ease(t))
        deg = (kare != orj).any(-1)
        Yn, Un, Vn = bgr2yuv(kare)
        dc = deg.reshape(H // 2, 2, W // 2, 2).any((1, 3))
        Y = np.where(deg, Yn, Y); U = np.where(dc, Un, U); V = np.where(dc, Vn, V)
        b = Y.tobytes() + U.tobytes() + V.tobytes()
    yaz.stdin.write(b)
    n += 1
yaz.stdin.close(); yaz.wait(); oku.wait()
print("kare:", n)
