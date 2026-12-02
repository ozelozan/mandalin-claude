#!/bin/zsh
# secim.txt'deki kesitleri keser ve Magnific'e gidecek toplu videoları hazırlar (her tip için bir tane).
# Reels'lerde üst "POV" yazı bandı kırpılır; "sarki" tipi Kling'de fotoğraftan üretilmiş 852x1076 videodur.
# Kullanım: kaynak/hazirla.sh [tip ...]   (varsayılan: ikili tek sarki)
cd "$(dirname $0)/.." && mkdir -p ara
tipler=(${@:-ikili tek sarki})
for tip in $tipler; do
  case $tip in
    sarki) vf="crop=852:650:0:380,fps=25,setsar=1" ;;
    *)     vf="scale=720:1280,crop=720:940:0:340,fps=25,setsar=1" ;;
  esac
  : > ara/$tip.txt
  grep -v '^#' kaynak/secim.txt | awk -v t=$tip '$5==t && $2 !~ /^=/' | while read n s a b t; do
    n=${n#-}
    ffmpeg -nostdin -v error -y -ss $a -to $b -i ham/$s.mp4 \
      -vf "$vf" -an -c:v libx264 -crf 14 -pix_fmt yuv420p ara/$n.mp4
    echo "file '$n.mp4'" >> ara/$tip.txt
  done
  (cd ara && ffmpeg -nostdin -v error -y -f concat -i $tip.txt -c copy toplu-$tip.mp4)
done
