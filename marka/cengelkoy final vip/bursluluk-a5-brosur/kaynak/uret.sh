#!/bin/zsh
# A5 broşür (148x210 mm, 3 mm taşmalı = 154x216 mm) baskı PDF'i ve 300 dpi PNG önizlemesi üretir.
# Kullanım: ./uret.sh   (kaynak/ klasöründen)
set -e
cd "${0:A:h}"
CH=~/tools/chromium/browsers/chromium_headless_shell-1148/chrome-mac/headless_shell
PY=~/tools/venv-img/bin/python
OUT=../cikti
mkdir -p $OUT ara
$PY hazirla.py
for yuz in on arka; do
  $CH --headless --disable-gpu --allow-file-access-from-files --no-pdf-header-footer \
      --print-to-pdf="ara/$yuz.pdf" "file://$PWD/$yuz.html" 2>/dev/null
  $CH --headless --disable-gpu --allow-file-access-from-files --hide-scrollbars \
      --force-device-scale-factor=3.125 --window-size=582,816 \
      --screenshot="$OUT/bursluluk-a5-$yuz-300dpi.png" "file://$PWD/$yuz.html" 2>/dev/null
done
$PY birlestir.py "$OUT/cengelkoy-vip-bursluluk-a5-on-arka-baski.pdf" ara/on.pdf ara/arka.pdf
