#!/bin/sh
cd "$(dirname "$0")"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="../Iletisim-Becerileri-Final-Calisma.pdf" "file://$(pwd)/final-calisma.html"
