#!/bin/bash
# tema.html -> cikti/takip-prime-tema-onerisi.pdf
cd "$(dirname "$0")"
~/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium --headless=new --disable-gpu --allow-file-access-from-files --no-pdf-header-footer --print-to-pdf="$PWD/../cikti/takip-prime-tema-onerisi.pdf" "file://$PWD/tema.html"
