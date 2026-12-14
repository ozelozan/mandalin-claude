# B alternatifi: ChatGPT tasarımı olduğu gibi (yüz AI çizimi), 4:5 tuval + orijinal logo.
from PIL import Image
from tuval import tuval, logo
logo(tuval(Image.open("halime-post-chatgpt-1.png"))).save("../halime-okculuk-post-chatgpt-B-ai-yuz.png")
