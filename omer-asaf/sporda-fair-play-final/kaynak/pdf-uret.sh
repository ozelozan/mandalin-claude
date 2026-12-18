#!/bin/sh
# final-ezber.html -> ../Sporda-Fair-Play-Final-Ezber.pdf
cd "$(dirname "$0")"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="../Sporda-Fair-Play-Final-Ezber.pdf" "file://$(pwd)/final-ezber.html"
