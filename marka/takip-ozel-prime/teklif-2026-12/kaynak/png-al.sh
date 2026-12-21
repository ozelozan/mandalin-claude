#!/bin/bash
# Kullanim: bash kaynak/png-al.sh   (kaynak/teklif.html -> cikti/takip-ozel-prime-teklif.png, A4 2480x3508)
C="${CHROMIUM:-$HOME/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium}"
KOK="$(cd "$(dirname "$0")/.." && pwd)"; mkdir -p "$KOK/cikti"
"$C" --headless=old --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
  --window-size=1240,1754 --virtual-time-budget=5000 \
  --screenshot="$KOK/cikti/takip-ozel-prime-teklif.png" "file://$KOK/kaynak/teklif.html" >/dev/null 2>&1
echo "$KOK/cikti/takip-ozel-prime-teklif.png"
