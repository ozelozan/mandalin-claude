#!/bin/bash
# Kullanim: bash kaynak/png-al.sh   (kaynak/hikaye-N.html -> cikti/hikaye-N.png, 1080x1920)
C="${CHROMIUM:-$HOME/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium}"
KOK="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p "$KOK/cikti"
for n in 1 2 3; do
  "$C" --headless=old --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --window-size=1080,1920 --virtual-time-budget=8000 \
    --screenshot="$KOK/cikti/hikaye-$n.png" "file://$KOK/kaynak/hikaye-$n.html" >/dev/null 2>&1
  echo "$KOK/cikti/hikaye-$n.png"
done
