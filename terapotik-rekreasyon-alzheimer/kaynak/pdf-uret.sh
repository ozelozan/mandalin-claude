#!/bin/bash
# HTML -> PDF (Chrome headless): uzun sunum, kısa sunum, anlatım metni
cd "$(dirname "$0")/.."
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
uret(){ "$CH" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf="$2" "file://$PWD/kaynak/$1" 2>&1 | grep -o "[0-9]* bytes.*"; }
uret sunum.html "Terapötik Rekreasyon - Yaşlılarda Alzheimer Örnek Çalışma.pdf"
uret kisa-sunum.html "Kısa Sunum - Yaşlılarda Alzheimer ve Rekreasyon.pdf"
uret anlatim-metni.html "Anlatım Metni - Kısa Sunum.pdf"
