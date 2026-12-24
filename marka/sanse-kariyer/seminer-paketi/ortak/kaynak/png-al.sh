#!/bin/bash
# Harita SVG'lerini saydam PNG'ye çevirir (Chromium). Kullanım: bash png-al.sh
C="${CHROMIUM:-$HOME/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium}"
D="$(cd "$(dirname "$0")/../harita" && pwd)"
for f in "$D"/*.svg; do
  w=$(grep -o 'width="[0-9]*"' "$f" | head -1 | tr -dc 0-9); h=$(grep -o 'height="[0-9]*"' "$f" | head -1 | tr -dc 0-9)
  "$C" --headless=old --disable-gpu --hide-scrollbars --window-size=$w,$h --default-background-color=00000000 \
    --screenshot="${f%.svg}.png" "file://$f" >/dev/null 2>&1
done
ls "$D"/*.png
