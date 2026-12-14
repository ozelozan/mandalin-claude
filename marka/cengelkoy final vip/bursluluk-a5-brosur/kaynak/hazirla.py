"""A5 broşür için ara görselleri hazırlar.

- on-art.png   : ChatGPT ön yüz afişinin üst kısmı (ONLINE KAYIT ve site satırı çıkarılmış),
                 300 dpi baskı genişliğine (154 mm taşmalı = 1819 px) büyütülmüş, alt kenarı zemine yumuşak geçişli.
- arka-art.png : ChatGPT arka yüz görseli (varsa), aynı genişliğe büyütülmüş.
- logo-beyaz.png : Çengelköy Final VIP logosu; koyu zemin kuralı: yazının lacivert kısmı beyaz, amblem kendi rengi.
- qr.svg       : https://skskurs.finalegitim.com.tr/ adresine doğrudan giden statik karekod (aracı/yönlendirme yok).

Çalıştırma: ~/tools/venv-img/bin/python hazirla.py
"""
from pathlib import Path

import numpy as np
import segno
from PIL import Image, ImageFilter

K = Path(__file__).resolve().parent
ARA = K / "ara"
ARA.mkdir(exist_ok=True)

GEN_PX = 1819          # 154 mm @ 300 dpi (148 mm + 2x3 mm taşma)
NAVY = (8, 23, 82)     # ChatGPT zemininin alt rengi


def buyut(im: Image.Image, genislik: int) -> Image.Image:
    h = round(im.height * genislik / im.width)
    big = im.resize((genislik, h), Image.LANCZOS)
    return big.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))


def on_art():
    im = Image.open(K / "on-yuz-chatgpt-ham.png").convert("RGB")
    kes = 712  # v2: SINAVI'nın altı; ÜCRETSİZ mühür/şeritler ~713'te başlıyor (v1: 1082)
    im = im.crop((0, 0, im.width, kes))
    big = buyut(im, GEN_PX)
    # v2: alt kenar saydamlaşarak zemine erir; ortada kısa (SINAVI'yı kesmemek için),
    # yanlarda uzun (kenardaki ışık çizgileri yumuşak bitsin)
    a = np.asarray(big.convert("RGBA")).copy()
    h, w = a.shape[:2]
    x = np.arange(w) / w
    kenar = np.clip((0.22 - np.minimum(x, 1 - x)) / 0.22, 0, 1)  # 0 ortada, 1 kenarda
    L = 45 + 260 * kenar                                          # px cinsinden erime boyu
    y = np.arange(h)[:, None]
    alfa = np.clip((h - y) / L[None, :], 0, 1) ** 1.3
    a[:, :, 3] = (alfa * 255).astype(np.uint8)
    Image.fromarray(a).save(ARA / "on-art.png")


def arka_art():
    src = K / "arka-yuz-chatgpt-ham.png"
    if not src.exists():
        return
    im = Image.open(src).convert("RGB")
    buyut(im, 1701).save(ARA / "arka-art.png")  # v2: 144 mm @ 300 dpi (v1: 150 mm)


def logo_beyaz():
    im = Image.open(K / "logo-cengelkoy-final-vip.png").convert("RGBA")
    a = np.asarray(im).copy()
    alpha = a[:, :, 3]
    satir = (alpha > 10).sum(axis=1)
    # amblemle yazı arasındaki boş satırları bul
    bos = np.where(satir == 0)[0]
    ayrim = [y for y in bos if y > im.height * 0.5][0]
    r, g, b = a[:, :, 0].astype(int), a[:, :, 1].astype(int), a[:, :, 2].astype(int)
    lacivert = (b > r + 20) & (b > g)
    maske = lacivert.copy()
    maske[:ayrim] = False
    a[maske, 0:3] = 255
    Image.fromarray(a).save(ARA / "logo-beyaz.png")
    print("logo ayrım satırı:", ayrim)


def qr():
    q = segno.make("https://skskurs.finalegitim.com.tr/", error="q", micro=False)
    q.save(ARA / "qr.svg", scale=10, border=0, dark="#0b1a52", light=None, xmldecl=False, svgns=True)
    print("qr sürüm:", q.version, "hata düzeltme:", q.error)


if __name__ == "__main__":
    on_art()
    arka_art()
    logo_beyaz()
    qr()
