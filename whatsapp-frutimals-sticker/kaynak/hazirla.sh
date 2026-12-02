#!/bin/zsh
# secim.txt'deki kesitleri keser (üst "POV" yazı bandı kırpılır) ve Magnific'e gidecek iki toplu videoyu hazırlar.
cd "$(dirname $0)/.." && mkdir -p ara
for tip in ikili tek; do
  : > ara/$tip.txt
  grep -v '^#' kaynak/secim.txt | awk -v t=$tip '$5==t' | while read n s a b t; do
    n=${n#-}
    ffmpeg -nostdin -v error -y -ss $a -to $b -i ham/$s.mp4 \
      -vf "scale=720:1280,crop=720:940:0:340,fps=25,setsar=1" -an -c:v libx264 -crf 14 -pix_fmt yuv420p ara/$n.mp4
    echo "file '$n.mp4'" >> ara/$tip.txt
  done
  (cd ara && ffmpeg -nostdin -v error -y -f concat -i $tip.txt -c copy toplu-$tip.mp4)
done
