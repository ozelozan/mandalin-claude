#!/bin/bash
C="${CHROMIUM:-$HOME/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium}"
K="$(cd "$(dirname "$0")/.." && pwd)"
"$C" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="$K/cikti/takip-prime-web-sitesi-icerik-taslagi.pdf" "file://$K/kaynak/icerik.html" >/dev/null 2>&1; ls -la "$K/cikti"
