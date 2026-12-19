#!/bin/bash
# 19/12 commercial, story 7 ("Pinterest vs Bajet", user's script): three Higgsfield clips (Drive 19/12/26 "Pinterest vs bajet klip1-3"
# -> f1912/ads7/p1..p3.mp4, 720x1280 24 fps) -> adprep7/w1..w3.mp4 at 1080x1920 30 fps (scale only, no crop), loudness-matched.
# Then run cut_ad7_1912.py.
cd /home/user/Hyperframes/f1912 && mkdir -p adprep7 ../assets/footage/f1912
for e in 1 2 3; do
  ffmpeg -nostdin -v error -y -i ads7/p$e.mp4 -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" \
    -af "loudnorm=I=-17:TP=-1.5:LRA=9,aresample=48000" -ac 2 -c:v libx264 -crf 16 -preset fast \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -t 15 adprep7/w$e.mp4
done
echo ad7 prep done
