#!/bin/zsh
# kesimler.json'daki bölümleri ikişer paralel işle taban videoya çevirir (verilen indeksler)
S=/private/tmp/claude-501/s/154152643333/scratchpad/m
V="/Volumes/Mini_MAN/mandalin-claude/marka/sanse-kariyer/video/melisa-polat-video-1/sanse reel - melisa polat-v1.mp4"
PY=~/tools/venv-rembg/bin/python
n=0
for i in "$@"; do
  read b e <<< "$(python3 -c "import json;o=json.load(open('$S/kesimler.json'))[$i];print(o['bas'],o['son'])")"
  $PY -I $S/kaynak/kur_taban.py "$V" $b $e $S/taban/seg$i.mp4 $S/taban/qc$i.json < /dev/null 2>&1 | grep -iv "broken\|mux\|trailer" &
  n=$((n+1)); if (( n % 2 == 0 )); then wait; fi
done
wait; echo BITTI
