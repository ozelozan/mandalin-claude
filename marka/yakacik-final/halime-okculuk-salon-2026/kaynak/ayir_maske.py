# Öğrencinin maskesi (sol-kirp 150x380 koordinatı): Vision insan maskesi ∩ elle sınır.
# Komşu kızların omuz/saç parçaları dışarıda kalacak biçimde sınırlar içeride tutuldu.
from PIL import Image, ImageChops
def maske(alfa):
    W, H = alfa.size
    m = Image.new("L", (W, H), 0); p = m.load()
    for y in range(min(H, 342)):
        if y < 58:    a, b = 29, 88       # saç
        elif y < 78:  a, b = 30, 86       # omuz hizası: komşu omuzları hariç
        elif y < 150: a, b = 13, 104      # kollar, kupa, eller
        else:         a, b = 20, 96       # bacaklar
        for x in range(a, min(W, b)): p[x, y] = 255
    return ImageChops.multiply(alfa, m)
