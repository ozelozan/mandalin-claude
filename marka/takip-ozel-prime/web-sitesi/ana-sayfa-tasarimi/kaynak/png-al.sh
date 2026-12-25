#!/bin/bash
# cikti/index.html -> tam boy bilgisayar ve telefon görüntüsü ($1 = çıktı klasörü)
K="$(cd "$(dirname "$0")/.." && pwd)"; O="${1:-$K/cikti}"; T=$(mktemp -d); C=~/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium
cek(){ "$C" --headless=new --user-data-dir=$T/$1 --disable-gpu --hide-scrollbars --force-color-profile=srgb --force-prefers-reduced-motion --allow-file-access-from-files --virtual-time-budget=5000 --window-size=$2,$3 --screenshot=$O/$1.png "$4" >/dev/null 2>&1 & p=$!; for i in $(seq 40); do sleep .5; [ -s $O/$1.png ] && break; done; sleep .5; kill $p 2>/dev/null; }
# Google haritası ekran görüntüsünde yüklenmez; çizilmiş harita görünsün
python3 -c "import re,sys;s=open(sys.argv[1]).read();open(sys.argv[2],'w').write(s.replace('if(navigator.onLine)Q(','if(0)Q('))" "$K/cikti/index.html" "$T/s.html"
echo "<body style='margin:0'><iframe src='file://$T/s.html' style='border:0;width:390px;height:${MH:-12900}px'>" > $T/m.html
cek bilgisayar 1440 ${DH:-8400} "file://$T/s.html" & cek telefon 500 ${MH:-12900} "file://$T/m.html" & wait
