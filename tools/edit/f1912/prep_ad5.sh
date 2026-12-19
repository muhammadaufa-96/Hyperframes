#!/bin/bash
# 19/12 commercial, story 5 ("Cantik Luar Je", user's script): three Higgsfield clips (Drive 19/12/26 "Cantik luar je klip1-3"
# -> f1912/ads5/k1..k3.mp4, 720x1280 24 fps) -> adprep5/t1..t3.mp4 at 1080x1920 30 fps (scale only, no crop), loudness-matched.
# Then run cut_ad5_1912.py.
cd /home/user/Hyperframes/f1912 && mkdir -p adprep5 ../assets/footage/f1912
for e in 1 2 3; do
  ffmpeg -nostdin -v error -y -i ads5/k$e.mp4 -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" \
    -af "loudnorm=I=-17:TP=-1.5:LRA=9,aresample=48000" -ac 2 -c:v libx264 -crf 16 -preset fast \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -t 15 adprep5/t$e.mp4
done
echo ad5 prep done
