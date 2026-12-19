#!/bin/bash
# 19/12 commercial: four Higgsfield clips (Drive 19/12/26 -> f1912/ads/c1..c4.mp4), story order c4 c3 c2 c1.
# Each clip -> 1080x1920 30 fps, native audio loudness-matched, then concatenated into ad_aroll.mp4.
cd /home/user/Hyperframes/f1912 && mkdir -p adprep ../assets/footage/f1912
for c in 4 3 2 1; do
  ffmpeg -nostdin -v error -y -i ads/c$c.mp4 -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" \
    -af "loudnorm=I=-17:TP=-1.5:LRA=9,aresample=48000" -ac 2 -c:v libx264 -crf 16 -preset fast \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -t 15 adprep/p$c.mp4
done
printf "file 'p4.mp4'\nfile 'p3.mp4'\nfile 'p2.mp4'\nfile 'p1.mp4'\n" > adprep/list.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i adprep/list.txt -c copy -movflags +faststart ../assets/footage/f1912/ad_aroll.mp4
ffmpeg -nostdin -v error -y -sseof -0.15 -i ../assets/footage/f1912/ad_aroll.mp4 -frames:v 1 -q:v 2 ../assets/footage/f1912/last_ad.jpg
echo ad prep done
