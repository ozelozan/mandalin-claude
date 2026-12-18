#!/bin/zsh
# Ozan'ın Mac'indeki 4K iPhone videolarını (marka/yakacik-final/Yerli malı haftası - Yakacık Final/) TAM uzunlukta,
# 1600x900, 30 fps, sessiz olarak ham/ içine kopyalar. Bozuk anlar build.py'deki KES listesiyle çıkarılır.
IS=${0:A:h}; KOK=${IS:h}; KAY="/Volumes/Mini_MAN/mandalin-claude/marka/yakacik-final/Yerli malı haftası - Yakacık Final"
for ad in IMG_6983 IMG_6984 IMG_6985 IMG_6987 IMG_6988 IMG_6989 IMG_6990; do
  ~/tools/bin/ffmpeg -v error -y -i "$KAY/$ad.MOV" -an -vf "fps=30,scale=1600:900:flags=lanczos" \
    -c:v libx264 -preset slow -crf 21 -pix_fmt yuv420p "$KOK/ham/$ad.mp4" &
done
# Doğu Anadolu (18 Ara 2026'da geldi) dikey çekilmiş: 1080x1920, videonun başında tam ekran
~/tools/bin/ffmpeg -v error -y -i "$KAY/IMG_6976.MOV" -an -vf "fps=30,scale=1080:1920:flags=lanczos" \
  -c:v libx264 -preset slow -crf 21 -pix_fmt yuv420p "$KOK/ham/IMG_6976.mp4" &
wait; echo tamam
