# Boş oda plakası: 1 fps örnek kareler, rembg ile kişi maskesi, maskesiz piksellerin medyanı
import sys, subprocess, numpy as np, cv2
from rembg import new_session, remove
from PIL import Image
V, OUT = sys.argv[1], sys.argv[2]
W, H = 1080, 1920
raw = subprocess.run([sys.argv[3], '-v', 'error', '-i', V, '-vf', 'fps=1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
s = new_session('isnet-general-use')
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (81, 81))
stack = np.zeros(fr.shape, np.float32); valid = np.zeros(fr.shape[:3], bool)
for i, f in enumerate(fr):
    m = np.array(remove(Image.fromarray(f), session=s, only_mask=True)) > 20
    m = cv2.dilate(m.astype(np.uint8), k) > 0
    stack[i] = f; valid[i] = ~m
np.save(OUT.replace('.png','_gecerli.npy'), valid.sum(0) >= 6)
stack[~valid] = np.nan
plate = np.nanmedian(stack, axis=0)
print('boş kalan piksel', np.isnan(plate[..., 0]).sum())
plate = np.nan_to_num(plate, nan=128).astype(np.uint8)
Image.fromarray(plate).save(OUT)
