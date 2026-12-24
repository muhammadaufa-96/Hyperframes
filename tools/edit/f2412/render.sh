#!/bin/bash
# render compositions -> renders/<id>.mp4, then crf-25 delivery copy -> f2412/deliver/<name>.mp4
cd /home/user/Hyperframes && mkdir -p renders f2412/deliver
for pair in "$@"; do
  id=${pair%%:*}; name=${pair#*:}
  npx --yes hyperframes@0.8.164 render -c compositions/$id.html -o renders/$id.mp4 --sdr --quiet >/dev/null 2>&1 || { echo "RENDER FAIL $id"; continue; }
  ffmpeg -nostdin -v error -y -i renders/$id.mp4 -c:v libx264 -crf 25 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart f2412/deliver/$name.mp4 && echo "done $name $(ffprobe -v error -show_entries format=duration -of csv=p=0 f2412/deliver/$name.mp4)"
done
