#!/bin/bash
# sunum.html -> PDF (Chrome headless)
cd "$(dirname "$0")/.."
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=8000 --print-to-pdf="Terapötik Rekreasyon - Yaşlılarda Alzheimer Örnek Çalışma.pdf" \
  "file://$PWD/kaynak/sunum.html"
