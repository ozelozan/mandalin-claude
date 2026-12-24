#!/bin/bash
# cikti/*.svg -> seffaf zeminli PNG (genislik ~2700 / amblem 2080)
C="${CHROMIUM:-$HOME/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium}"
K="$(cd "$(dirname "$0")/.." && pwd)/cikti"; T="$(mktemp -d)"
for f in "$K"/*.svg; do b="$(basename "$f" .svg)"; case "$b" in *amblem*) w=520;h=520;; *) w=684;h=741;; esac
  echo "<body style='margin:0;background:transparent'><img src='file://$f' width=$w height=$h style='display:block'>" > "$T/a.html"
  "$C" --headless=old --disable-gpu --hide-scrollbars --default-background-color=00000000 --allow-file-access-from-files \
    --force-device-scale-factor=4 --window-size=$w,$h --screenshot="$K/$b.png" "file://$T/a.html" >/dev/null 2>&1
done
