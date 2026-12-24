"""Değişken fontlardan sabit kalınlık üretir: Chromium bunları baskıya uygun TrueType olarak gömer (değişken font Type3 olur)."""
import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
ortak, hazir = sys.argv[1:]
for dosya, ad, ws in (("Montserrat-VF.ttf", "Montserrat", (700,)), ("OpenSans-VF.ttf", "OpenSans", (400, 700))):
    for w in ws:
        hedef = f"{hazir}/{ad}-{w}.ttf"
        if os.path.exists(hedef): continue
        f = TTFont(f"{ortak}/fontlar/{dosya}")
        ek = {"wght": w}
        if "wdth" in {a.axisTag for a in f["fvar"].axes}: ek["wdth"] = 100
        f = instantiateVariableFont(f, ek)
        for n in f["name"].names:
            if n.nameID in (4, 6): n.string = f"{ad}-{'Bold' if w == 700 else 'Regular'}"
        f.save(hedef)
