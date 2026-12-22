#!/bin/bash
# Kullanim: uret.sh ham.mp4 cikti.mp4
set -e; K="$(cd "$(dirname "$0")" && pwd)"; T=$(mktemp -d)
python3 "$K/beste.py" > "$T/n.txt"
~/tools/venv-rembg/bin/python "$K/seslendir.py" "$T/n.txt" "$T/p.wav" 72.9
G=$(ffmpeg -hide_banner -i "$T/p.wav" -af ebur128 -f null - 2>&1 | awk '/I:/{x=$2}END{print -16-x}')
ffmpeg -v error -y -i "$T/p.wav" -af "volume=${G}dB,alimiter=limit=0.84:level=0,aresample=48000" "$K/muzik.wav"
python3 "$K/kurgu.py" "$1" "$K/muzik.wav" "$2"
