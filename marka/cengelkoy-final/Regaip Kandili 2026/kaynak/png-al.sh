#!/bin/bash
# Kullanim: bash kaynak/png-al.sh   (kaynak/hikaye.html -> cikti/regaip-kandili-hikaye.png, 1080x1920)
C="${CHROMIUM:-$HOME/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium}"
KOK="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p "$KOK/cikti"
"$C" --headless=old --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
  --window-size=1080,1920 --virtual-time-budget=8000 \
  --screenshot="$KOK/cikti/regaip-kandili-hikaye.png" "file://$KOK/kaynak/hikaye.html" >/dev/null 2>&1
echo "$KOK/cikti/regaip-kandili-hikaye.png"
