#!/bin/bash
# uso: enc.sh arquivo.mp4  -> assets/video/<nome>.mp4 + assets/poster/<nome>.jpg
f="$1"; b=$(basename "$f" .mp4)
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
t=$(python -c "print(round(float('$d')-3.4-4.5,2))")
ffmpeg -v error -y -ss 3.4 -t $t -i "$f" -filter_complex "[0:v]split[a][b];[b]crop=420:72:36:30,boxblur=14:3[bl];[a][bl]overlay=36:30,scale=1280:720" -c:v libx264 -crf 28 -preset slow -pix_fmt yuv420p -movflags +faststart -an "assets/video/$b.mp4"
