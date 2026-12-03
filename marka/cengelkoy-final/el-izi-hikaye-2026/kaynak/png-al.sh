#!/bin/sh
# hikaye.html -> png/hikaye.png (1080x1920). Kullanım: sh kaynak/png-al.sh  (el-izi-hikaye-2026 klasöründen)
CH="$HOME/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium"
"$CH" --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,2100 \
  --virtual-time-budget=6000 --screenshot="$PWD/png/ham.png" "file://$PWD/hikaye.html" >/dev/null 2>&1
"$HOME/tools/venv-img/bin/python" -c "from PIL import Image;Image.open('png/ham.png').convert('RGB').crop((0,0,1080,1920)).save('png/hikaye.png');Image.open('png/hikaye.png').save('png/hikaye.jpg',quality=95)"
rm -f png/ham.png
