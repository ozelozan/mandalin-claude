#!/bin/zsh
# Altın Yıl miksi: VO +0,6 sn, müzik 35,5 sn'ye kesilip sona doğru söner, geçişlerde whoosh, madalyalarda vuruş, SIRADAKİ'de damga
export PATH=$HOME/tools/bin:$PATH
zmodload zsh/mathfunc
cd "${0:A:h}"
K=../kaynak/ses; D=35.5
W=(5.05 8.05 12.5 16.2 19.2 22.15 25.25 27.75 31.45)
args=(-i $K/vo-emre-v1.mp3 -i $K/muzik-v1.mp3)
f="[0]adelay=600:all=1,apad=whole_dur=${D},asplit=2[vo][sc];[1]atrim=0:${D},afade=t=out:st=33.6:d=1.9,volume=0.5[mus];[mus][sc]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=300[duck];"
mixin="[vo][duck]"; n=2; i=2
for t in $W; do args+=(-i ses/whoosh$(( (i%2)+1 )).mp3); f+="[$i]volume=0.35,adelay=$(( int(t*1000) )):all=1[w$i];"; mixin+="[w$i]"; i=$((i+1)); n=$((n+1)); done
for t in 14.5 15.15 15.95 28.6 28.9 29.2; do args+=(-i ses/vurus.mp3); f+="[$i]volume=0.5,adelay=$(( int(t*1000) )):all=1[w$i];"; mixin+="[w$i]"; i=$((i+1)); n=$((n+1)); done
args+=(-i ses/damga.mp3); f+="[$i]volume=0.7,adelay=29950:all=1[w$i];"; mixin+="[w$i]"; n=$((n+1))
f+="${mixin}amix=inputs=${n}:normalize=0,atrim=0:${D}[out]"
ffmpeg -y -loglevel error $args -filter_complex "$f" -map "[out]" -ar 48000 -ac 2 ses/miks-ham.wav
J=$(ffmpeg -hide_banner -i ses/miks-ham.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
read ii itp ilra ith off <<< "$(echo $J | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['input_i'],d['input_tp'],d['input_lra'],d['input_thresh'],d['target_offset'])")"
ffmpeg -y -loglevel error -i ses/miks-ham.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=${ii}:measured_TP=${itp}:measured_LRA=${ilra}:measured_thresh=${ith}:offset=${off}:linear=true -ar 48000 ses/miks.wav
ffmpeg -hide_banner -i ses/miks.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:"
