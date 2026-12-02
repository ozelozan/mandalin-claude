#!/bin/bash
# Ses efektleri + konuşma + çok hafif fon müziği. Çıktı: uretim/ses/miks.wav
set -e; export PATH=~/tools/bin:$PATH
P="$(cd "$(dirname "$0")/.." && pwd)"; S="$P/uretim/ses"; mkdir -p "$S"
F="ffmpeg -nostdin -v error -y"
# kısa whoosh (0,4 sn) ve tokmak vuruşu (ahşap "tok")
$F -f lavfi -i "anoisesrc=color=pink:d=0.4:a=0.6" -af "bandpass=f=1100:w=1.3,afade=t=in:d=0.25:curve=exp,afade=t=out:st=0.25:d=0.15,volume=1.6" -ar 48000 -ac 2 "$S/whoosh.wav"
$F -f lavfi -i "aevalsrc='0.9*sin(2*PI*170*t)*exp(-t*28)+0.5*sin(2*PI*410*t)*exp(-t*45)+0.35*(random(0)-0.5)*exp(-t*220)':s=48000:d=0.6" -af "lowpass=f=4000,aecho=0.6:0.4:40:0.15" -ac 2 "$S/tok.wav"
G=2.8
GEC=$(python3 -c "import json;print(' '.join(str(round($G+t-0.05,3)) for t in json.load(open('$P/uretim/zaman.json'))['gecis']))")
# efekt zamanları: başlık harfleri (tok x1, son harf), başlık çıkışı, köprü, kapanış perdesi, logo
EF="0.84:tok:0.55 2.72:whoosh:0.30 45.78:whoosh:0.30 48.85:whoosh:0.30 49.40:tok:0.40"
for t in $GEC; do EF="$EF $t:whoosh:0.16"; done
inp=(-i "$P/uretim/hf/assets/konusma.wav" -i "$P/kaynak/fon-muzik-magnific.mp3"); fc=""; i=2; mixin=""
for e in $EF; do IFS=: read t n v <<< "$e"; inp+=(-i "$S/$n.wav"); ms=$(python3 -c "print(int($t*1000))")
  fc="$fc[$i:a]adelay=$ms:all=1,volume=$v[e$i];"; mixin="$mixin[e$i]"; i=$((i+1)); done
# müzik: başlıkta 0.30, konuşmalar altında 0.085, köprü/kapanışta 0.30, sonda sönme
MV="volume='if(lt(t,2.9),0.30,if(lt(t,3.3),0.30-(t-2.9)/0.4*0.215,if(lt(t,45.9),0.085,if(lt(t,46.4),0.085+(t-45.9)/0.5*0.215,0.30))))':eval=frame"
fc="$fc[0:a]adelay=2800:all=1,volume=1.0[sp];[1:a]atrim=0:52.4,asetpts=PTS-STARTPTS,$MV,afade=t=in:d=0.4,afade=t=out:st=50.6:d=1.8[mu];[sp][mu]${mixin}amix=inputs=$((i)):normalize=0:duration=longest,atrim=0:52.4[out]"
$F "${inp[@]}" -filter_complex "$fc" -map "[out]" -ar 48000 -ac 2 "$S/miks-ham.wav"
echo "efektler: $EF"
