"""Portreyi dekupe eder (rembg, isnet-general-use). Kullanım: ~/tools/venv-rembg/bin/python kaynak/dekupe.py"""
from rembg import remove, new_session
from PIL import Image
s = new_session("isnet-general-use")
im = Image.open("girdi/portre.jpg")
out = remove(im, session=s, alpha_matting=True, alpha_matting_foreground_threshold=240,
             alpha_matting_background_threshold=15, alpha_matting_erode_size=8)
out.save("girdi/portre-dekupe.png")
print(out.size)
