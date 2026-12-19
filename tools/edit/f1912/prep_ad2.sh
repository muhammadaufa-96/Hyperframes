#!/bin/bash
# 19/12 commercial, story 2: four Higgsfield clips (Drive 19/12/26 -> f1912/ads2/d1..d4.mp4, 720x1280 24 fps)
# -> adprep2/q1..q4.mp4 at 1080x1920 30 fps, native audio loudness-matched. Then run cut_ad2_1912.py.
cd /home/user/Hyperframes/f1912 && mkdir -p adprep2 ../assets/footage/f1912
for d in 1 2 3 4; do
  ffmpeg -nostdin -v error -y -i ads2/d$d.mp4 -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" \
    -af "loudnorm=I=-17:TP=-1.5:LRA=9,aresample=48000" -ac 2 -c:v libx264 -crf 16 -preset fast \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -t 15 adprep2/q$d.mp4
done
echo ad2 prep done
