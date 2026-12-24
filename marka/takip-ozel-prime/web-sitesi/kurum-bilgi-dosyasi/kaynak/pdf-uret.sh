#!/bin/bash
C="${CHROMIUM:-$HOME/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium}"
K="$(cd "$(dirname "$0")/.." && pwd)"; python3 "$K/kaynak/bilgi.py"
"$C" --headless=new --disable-gpu --allow-file-access-from-files --no-pdf-header-footer --print-to-pdf="$K/cikti/takip-prime-kurum-bilgi-dosyasi.pdf" "file://$K/kaynak/bilgi.html" >/dev/null 2>&1; ls -la "$K/cikti"
