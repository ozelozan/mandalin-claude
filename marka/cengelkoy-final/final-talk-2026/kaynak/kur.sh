#!/bin/zsh
# Final Talk - Çengelköy Final: tüm sahnelerde alt orta logo + sonda logolu kapanış sahnesi.
# Kaynak HLG HDR 10-bit HEVC; çıktı da aynı formatta (renk/dinamik aralık korunur).
# Kullanım: ./kur.sh "<kaynak.MP4>" "<cikti.mp4>" [test_sure_sn]
set -e
export LC_ALL=C  # ondalık ayırıcı nokta olsun (Türkçe yerel virgül yazar)
export PATH=~/tools/bin:$PATH
K=${0:A:h}
SRC=$1; OUT=$2; TEST=$3
TMP=${TMPDIR:-/tmp}/final-talk-logo; mkdir -p $TMP

ALT_W=160      # alt bant logo genişliği (px)
SON_W=360      # kapanış logosu (ekranın ~1/3'ü)
ALT_BOTTOM=220 # gölge kenar payı dahil logonun alt kenarı ile ekran altı arası (Reels arayüzünün üstü)
SON_D=3.6      # kapanış sahnesi süresi
XF=0.6         # geçiş

ALT_WH=$(python3 $K/logo_hlg.py $K/logo-beyaz-yazi.png $TMP/alt $ALT_W)
SON_WH=$(python3 $K/logo_hlg.py $K/logo-beyaz-yazi.png $TMP/son $SON_W)
ALT_H=${ALT_WH#*x}

DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SRC")
[[ -n $TEST ]] && DUR=$TEST
f() { printf "%.3f" $(( $1 )) }
OFF=$(f "DUR - XF")
TAIL=4.0
ASTART=$(f "DUR - TAIL")
FADE_ST=$(f "DUR + SON_D - XF - 2.0")
TOTAL=$(f "DUR + SON_D - XF")
LOGO_Y=$(( 1920 - ALT_BOTTOM - ALT_H ))

CM="out_color_matrix=bt2020:out_range=tv"
ffmpeg -hide_banner -y -t $DUR -i "$SRC" \
  -f rawvideo -pix_fmt rgba64le -s $ALT_WH -i $TMP/alt.rgba64 \
  -f rawvideo -pix_fmt rgba64le -s $SON_WH -i $TMP/son.rgba64 \
  -ss $ASTART -t $TAIL -i "$SRC" \
  -filter_complex "
    [1]scale=$CM,format=yuva420p10le,loop=-1:1,setpts=N/30/TB,trim=duration=$DUR,fade=in:st=0.3:d=0.6:alpha=1[alt];
    [0:v][alt]overlay=x=(W-w)/2:y=$LOGO_Y:format=yuv420p10:shortest=1,setsar=1,fps=30,settb=1/30[v0];
    color=c=black:s=1080x1920:r=30:d=$SON_D,format=yuv420p10le[bg];
    [2]scale=$CM,format=yuva420p10le,loop=-1:1,setpts=N/30/TB,trim=duration=$SON_D,fade=in:st=0.4:d=0.8:alpha=1[son];
    [bg][son]overlay=x=(W-w)/2:y=(H-h)/2:format=yuv420p10,setsar=1,settb=1/30[v1];
    [v0][v1]xfade=transition=fade:duration=$XF:offset=${OFF},format=yuv420p10le[v];
    [0:a][3:a]acrossfade=d=1.0:c1=tri:c2=tri,afade=out:st=$FADE_ST:d=2.0,atrim=duration=${TOTAL}[a]" \
  -map "[v]" -map "[a]" \
  -c:v libx265 -preset medium -crf 12 -pix_fmt yuv420p10le -tag:v hvc1 \
  -x265-params "colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc:range=limited:chromaloc=0:log-level=error" \
  -color_primaries bt2020 -color_trc arib-std-b67 -colorspace bt2020nc -color_range tv \
  -r 30 -c:a aac -b:a 256k -ar 44100 -movflags +faststart "$OUT"
