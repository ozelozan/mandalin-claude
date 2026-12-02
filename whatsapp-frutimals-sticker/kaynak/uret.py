"""Frutimals Reels kesitlerinden WhatsApp hareketli çıkartması (512x512 animasyonlu WebP) üretir.

Hat:
  1. kaynak/hazirla.sh  -> secim.txt'deki kesitleri ara/<ad>.mp4 olarak keser (üst yazı bandı kırpılır,
                           25 fps) ve ara/toplu-ikili.mp4, ara/toplu-tek.mp4 olarak birleştirir.
  2. Magnific "video_remove_background" (General Use Heavy, refine) -> ara/seffaf-ikili.webm, ara/seffaf-tek.webm
  3. Bu betik: şeffaf videoyu kesitlere geri böler, kadrajlar, WebP'ye çevirir.

Kullanım:  ~/tools/venv-rembg/bin/python kaynak/uret.py [ad ...]
Çıktı:     cikti/<ad>.webp, cikti/tray.png, onizleme/<ad>.gif
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

KOK = Path(__file__).resolve().parent.parent
KAYNAK_FPS = 25
BOYUT = 512
KENAR = 14
MAKS_KB = 495


def secimler():
    for satir in (KOK / "kaynak/secim.txt").read_text().splitlines():
        if not satir.strip() or satir.startswith("#"):
            continue
        p = satir.split()
        ad, tip = p[0], p[4]
        bas = float(p[5]) if len(p) > 5 else 0.0   # kesitin başından atılacak saniye
        son = float(p[6]) if len(p) > 6 else 0.0   # kesitin sonundan atılacak saniye
        alan = tuple(map(float, p[7].split("-"))) if len(p) > 7 else (0.0, 1.0)  # yatay alan (oran)
        yield ad, p[1], tip, bas, son, alan


def kare_sayisi(yol):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
                          "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(yol)],
                         capture_output=True, text=True, check=True).stdout
    return int(out.strip())


def seffaf_kareler(tip):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-c:v", "libvpx-vp9",
                        "-i", str(KOK / "ara" / f"seffaf-{tip}.webm"),
                        "-pix_fmt", "rgba", f"{d}/%04d.png"], check=True)
        return [np.array(Image.open(p).convert("RGBA")) for p in sorted(Path(d).glob("*.png"))]


def kirintilari_at(arr):
    """Ana karakter(ler)e bağlı olmayan küçük lekeleri sil."""
    alfa = arr[..., 3]
    etiket, n = ndimage.label(alfa > 30)
    if n <= 1:
        return arr
    boyut = ndimage.sum(np.ones_like(alfa), etiket, range(1, n + 1))
    esik = max(boyut.max() * 0.06, 400)
    tut = np.isin(etiket, [i + 1 for i, s in enumerate(boyut) if s >= esik])
    tut = ndimage.binary_dilation(tut, iterations=3)
    arr = arr.copy()
    arr[..., 3] = np.where(tut, alfa, 0)
    return arr


def cikartma_kareleri(kesik):
    kesik = [kirintilari_at(a) for a in kesik]
    birlesik = np.zeros(kesik[0].shape[:2], bool)
    for arr in kesik:
        birlesik |= arr[..., 3] > 60
    ys, xs = np.where(birlesik)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    kenar = max(x1 - x0, y1 - y0)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    kutu = (int(cx - kenar / 2), int(cy - kenar / 2), int(cx + kenar / 2), int(cy + kenar / 2))
    son = []
    for arr in kesik:
        im = Image.fromarray(arr).crop(kutu).resize((BOYUT - 2 * KENAR,) * 2, Image.LANCZOS)
        tuval = Image.new("RGBA", (BOYUT, BOYUT), (0, 0, 0, 0))
        tuval.paste(im, (KENAR, KENAR), im)
        son.append(tuval)
    return son


def webp_kaydet(kareler_, yol):
    """libwebp'in img2webp aracı kareler arası farkı Pillow'dan çok daha iyi sıkıştırıyor.
    500 KB sınırına sığmak için önce kalite, sonra kare hızı düşürülür (10 -> 8.3 -> 6.25 fps)."""
    with tempfile.TemporaryDirectory() as d:
        for j, k in enumerate(kareler_):
            k.save(f"{d}/{j:04d}.png")
        for fps in (10, 25 / 3, 6.25):
            sec = sorted({round(i * KAYNAK_FPS / fps) for i in range(int(len(kareler_) * fps / KAYNAK_FPS))})
            dosyalar = [f"{d}/{j:04d}.png" for j in sec if j < len(kareler_)]
            for kalite in (75, 60, 45):
                hedef = f"{d}/out.webp"
                subprocess.run(["img2webp", "-loop", "0", "-min_size", "-lossy", "-q", str(kalite),
                                "-m", "6", "-d", str(round(1000 / fps)), *dosyalar, "-o", hedef],
                               check=True, capture_output=True)
                boyut = Path(hedef).stat().st_size
                if boyut <= MAKS_KB * 1024:
                    yol.write_bytes(Path(hedef).read_bytes())
                    return kalite, round(fps, 1), boyut // 1024, dosyalar
    raise RuntimeError(f"{yol.name} 500 KB altına inmedi")


def onizleme(kareler_, yol, fps):
    zemin = []
    for k in kareler_:
        z = Image.new("RGBA", k.size, (225, 245, 220, 255))  # WhatsApp sohbet zemini benzeri
        z.alpha_composite(k)
        zemin.append(z.convert("RGB").resize((256, 256)))
    zemin[0].save(yol, save_all=True, append_images=zemin[1:],
                  duration=round(1000 / fps), loop=0)


def main():
    istenen = set(sys.argv[1:])
    (KOK / "cikti").mkdir(exist_ok=True)
    (KOK / "onizleme").mkdir(exist_ok=True)
    liste = list(secimler())
    tipler = list(dict.fromkeys(t for _, _, t, *_ in liste))
    for tip in tipler:
        grup = [x for x in liste if x[2] == tip]
        if istenen and not any(x[0] in istenen for x in grup):
            continue
        kareler_ = seffaf_kareler(tip)
        i = 0
        bolum = {}  # ad -> (baslangic, kare sayisi) toplu videoda
        for ad, kod, t, bas, son_kirp, alan in grup:
            if kod.startswith("="):
                # Aynı kesitin başka kadrajı: kare tüketmez, adı verilen kesitin karelerini kullanır
                i0, n = bolum[kod[1:]]
            else:
                n = kare_sayisi(KOK / "ara" / f"{ad.lstrip('-')}.mp4")
                i0 = i
                bolum[ad] = (i, n)
                i += n
            b0 = i0 + round(bas * KAYNAK_FPS)
            b1 = i0 + n - round(son_kirp * KAYNAK_FPS)
            parca = kareler_[b0:b1]
            if alan != (0.0, 1.0):
                w = parca[0].shape[1]
                x0, x1 = int(alan[0] * w), int(alan[1] * w)
                parca = [a.copy() for a in parca]
                for a in parca:
                    a[:, :x0, 3] = 0
                    a[:, x1:, 3] = 0
            if ad.startswith("-") or (istenen and ad not in istenen):
                continue
            son = cikartma_kareleri(parca)
            k, fps, kb, dosyalar = webp_kaydet(son, KOK / "cikti" / f"{ad}.webp")
            onizleme(son[::round(KAYNAK_FPS / fps)], KOK / "onizleme" / f"{ad}.gif", fps)
            print(f"{ad}: kalite {k}, {fps} fps, {kb} KB", flush=True)
            if ad == "ikili-opucuk":
                son[len(son) // 2].resize((96, 96), Image.LANCZOS).save(KOK / "cikti" / "tray.png")
        assert i == len(kareler_), f"{tip}: {i} kare bölündü, videoda {len(kareler_)} var"


if __name__ == "__main__":
    main()
