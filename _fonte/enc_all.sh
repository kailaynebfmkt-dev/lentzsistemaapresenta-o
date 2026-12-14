#!/bin/bash
cd /c/Users/Pichau/Documents/Sites/lentz-apresentacao
for f in _fonte/horizontal/0[2-9]*.mp4; do ./_fonte/enc.sh "$f"; done
for v in assets/video/*.mp4; do b=$(basename "$v" .mp4); ffmpeg -v error -y -ss 8 -i "$v" -frames:v 1 -vf scale=1280:720 -q:v 3 assets/poster/$b.jpg; done
echo done > _fonte/enc_done.txt
