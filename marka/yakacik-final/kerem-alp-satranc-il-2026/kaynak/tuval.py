# 1092x1440 ChatGPT çıktısını kırpmadan 1080x1350'ye oturtur: yüksekliğe ölçekle (1024x1350),
# kenar şeritlerini hafifçe esnet. Altta logo için geniş alan kalır.
from PIL import Image, ImageOps, ImageFilter
def tuval(im):
    # orta 904 px aynen, kenarlardaki 60 px şerit 88 px'e esnetilir (ek yeri oluşmaz)
    im = im.convert("RGB").resize((1024, 1350), Image.LANCZOS)
    out = Image.new("RGB", (1080, 1350))
    out.paste(im.crop((0, 0, 60, 1350)).resize((88, 1350), Image.LANCZOS), (0, 0))
    out.paste(im.crop((60, 0, 964, 1350)), (88, 0))
    out.paste(im.crop((964, 0, 1024, 1350)).resize((88, 1350), Image.LANCZOS), (992, 0))
    return out
def logo(out, ih=96, yw=200, top=1156):
    out = out.convert("RGBA")
    isaret = Image.open("logo-isaret.png").convert("RGBA").resize((ih, ih), Image.LANCZOS)
    y = Image.open("logo-yazi.png").convert("RGBA"); a = y.getchannel("A")
    y = Image.merge("RGBA", (a.point(lambda v: 255),)*3 + (a,)).resize((yw, round(y.height*yw/y.width)), Image.LANCZOS)
    out.alpha_composite(isaret, ((1080-ih)//2, top)); out.alpha_composite(y, ((1080-yw)//2, top+ih+10))
    print("logo", top, "->", top+ih+10+y.height)
    return out.convert("RGB")
