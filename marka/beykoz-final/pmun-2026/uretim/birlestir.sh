#!/bin/bash
# goruntu-v1.mp4 + ses/miks-ham.wav -> cikti (iki geçişli loudnorm -14 LUFS, TP -1.5)
set -e; export PATH=~/tools/bin:$PATH
P="$(cd "$(dirname "$0")/.." && pwd)"; V="$P/uretim/goruntu-v1.mp4"; A="$P/uretim/ses/miks-ham.wav"; O="$P/cikti/Beykoz-Final-PMUN-reels-${1:-v1}.mp4"
read I TP LRA TH OF <<< "$(ffmpeg -nostdin -hide_banner -i "$A" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | python3 -c "import sys,json;t=sys.stdin.read();j=json.loads(t[t.rindex('{'):]);print(j['input_i'],j['input_tp'],j['input_lra'],j['input_thresh'],j['target_offset'])")"
ffmpeg -nostdin -v error -y -i "$V" -i "$A" -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=${I}:measured_TP=${TP}:measured_LRA=${LRA}:measured_thresh=${TH}:offset=${OF}:linear=true,aresample=48000" -c:a aac -b:a 192k -ac 2 -shortest -movflags +faststart "$O"
ffmpeg -nostdin -hide_banner -i "$O" -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary | grep -E "I:|Peak:"
ffprobe -v error -show_entries format=duration,size -of compact "$O"
ffmpeg -nostdin -hide_banner -i "$O" -vf "blackdetect=d=0.03:pix_th=0.08" -an -f null - 2>&1 | grep black_start || echo "siyah kare yok"
