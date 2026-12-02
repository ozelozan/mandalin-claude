#!/bin/bash
# Her klibi konuşma aralığına göre keser: video (1080x1920, 30 fps, geçiş payı ±0,2 sn) + temizlenmiş ses (yalnız [a,b]).
set -e; export PATH=~/tools/bin:$PATH
P="$(cd "$(dirname "$0")/.." && pwd)"; O="$P/uretim/parca"; D=0.2
# sıra | dosya saati | a | b   (konuşma aralığı, 50 ms RMS profilinden)
cat > "$O/liste.txt" <<L
01 11.13.27 1.10 4.45
02 11.13.05 0.00 6.20
03 11.13.07 0.75 4.85
04 11.13.11 1.20 6.05
05 11.13.09 0.15 2.90
06 11.13.17 1.15 4.45
07 11.13.22 0.10 3.05
08 11.13.20 0.20 3.50
09 11.13.15 3.30 6.75
10 11.13.25 1.30 4.70
11 11.13.02 3.45 8.75
L
while read n t a b; do
  f="$P/WhatsApp Video 2026-12-02 at $t.mp4"
  dur=$(ffprobe </dev/null -v error -show_entries format=duration -of csv=p=0 "$f")
  vs=$(python3 -c "print(max(0,$a-$D))"); pre=$(python3 -c "print(max(0,$D-$a))")
  ve=$(python3 -c "print(min($dur,$b+$D))"); post=$(python3 -c "print(max(0,$b+$D-$dur))")
  # video: dikey kapla, hafif renk, keskinlik; eksik pay klonla
  ffmpeg -nostdin -v error -y -ss $vs -to $ve -i "$f" -an -vf "fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,eq=contrast=1.05:saturation=1.10:brightness=0.01,unsharp=5:5:0.6,tpad=start_mode=clone:start_duration=$pre:stop_mode=clone:stop_duration=$post,setsar=1,format=yuv420p" -c:v libx264 -crf 16 -preset medium "$O/v$n.mp4"
  # ses: gürültü azalt, konuşma bandı, varlık, kompresör
  ffmpeg -nostdin -v error -y -ss $a -to $b -i "$f" -vn -af "aresample=48000,pan=mono|c0=0.5*c0+0.5*c1,highpass=f=100,lowpass=f=9500,afftdn=nr=14:nf=-45:tn=1,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=4,acompressor=threshold=-26dB:ratio=3:attack=8:release=120:makeup=2,afade=t=in:d=0.04,areverse,afade=t=in:d=0.08,areverse" -ar 48000 "$O/a$n-ham.wav"
  # seviye eşitle: iki geçişli loudnorm, -16 LUFS
  m=$(ffmpeg -nostdin -hide_banner -i "$O/a$n-ham.wav" -af loudnorm=I=-16:TP=-2:LRA=7:print_format=json -f null - 2>&1 | python3 -c "import sys,json;t=sys.stdin.read();j=json.loads(t[t.rindex('{'):]);print(j['input_i'],j['input_tp'],j['input_lra'],j['input_thresh'],j['target_offset'])")
  set -- $m
  ffmpeg -nostdin -v error -y -i "$O/a$n-ham.wav" -af "loudnorm=I=-16:TP=-2:LRA=7:measured_I=$1:measured_TP=$2:measured_LRA=$3:measured_thresh=$4:offset=$5:linear=true,aresample=48000" -ac 1 "$O/a$n.wav"
  echo "$n $t a=$a b=$b L=$(python3 -c "print(round($b-$a,2))") vidlen=$(ffprobe </dev/null  -v error -show_entries format=duration -of csv=p=0 "$O/v$n.mp4") I=$1"
done < "$O/liste.txt"
