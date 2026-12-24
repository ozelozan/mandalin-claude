#!/bin/bash
# iç sayfaların ekran görüntüsü: sayfa-al.sh klasör sayfa... (GEN=genişlik, YUK=yükseklik; 390 telefon için iframe)
K="$(cd "$(dirname "$0")/.." && pwd)"; O=$1; shift; C=~/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium; G=${GEN:-1440}; Y=${YUK:-5000}
for s in "$@"; do n=${s//\//_}; u="file://$K/cikti/index.html#/$s"; T=$(mktemp -d)
[ $G = 390 ] && { echo "<body style='margin:0'><iframe src='$u' style='border:0;width:390px;height:${Y}px'>" > $T/m.html; u="file://$T/m.html"; }
( "$C" --headless=new --user-data-dir=$T/u --disable-gpu --hide-scrollbars --force-color-profile=srgb --force-prefers-reduced-motion --allow-file-access-from-files --virtual-time-budget=4000 --window-size=$([ $G = 390 ] && echo 500 || echo $G),$Y --screenshot=$O/$n-$G.png "$u" >/dev/null 2>&1 & p=$!; for i in $(seq 60); do sleep .5; [ -s $O/$n-$G.png ] && break; done; sleep .7; kill $p 2>/dev/null ) & while [ $(jobs -r | wc -l) -ge 5 ]; do sleep .3; done; done; wait
