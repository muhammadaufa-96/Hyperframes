#!/bin/bash
# 19/12 commercial, story 4 ("Janji Pukul 9", user's script): three Higgsfield clips (Drive 19/12/26 "Drama jam 9 klip1-3"
# -> f1912/ads4/j1..j3.mp4, 720x1280 24 fps) -> adprep4/s1..s3.mp4 at 1080x1920 30 fps (scale only, no crop), loudness-matched.
# Then run cut_ad4_1912.py.
cd /home/user/Hyperframes/f1912 && mkdir -p adprep4 ../assets/footage/f1912
for e in 1 2 3; do
  ffmpeg -nostdin -v error -y -i ads4/j$e.mp4 -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" \
    -af "loudnorm=I=-17:TP=-1.5:LRA=9,aresample=48000" -ac 2 -c:v libx264 -crf 16 -preset fast \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -t 15 adprep4/s$e.mp4
done
echo ad4 prep done
