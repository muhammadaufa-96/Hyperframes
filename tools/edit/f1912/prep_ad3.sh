#!/bin/bash
# 19/12 commercial, story 3 (Mak Dr. Nur datang): three Higgsfield clips (Drive 19/12/26 -> f1912/ads3/e1..e3.mp4, 720x1280 24 fps)
# + the replacement inspection clip (Drive 19/12/26 -> f1912/ads3new/e4.mp4)
# -> adprep3/r1..r4.mp4 at 1080x1920 30 fps, native audio loudness-matched. Then run cut_ad3_1912.py.
cd /home/user/Hyperframes/f1912 && mkdir -p adprep3 ../assets/footage/f1912
for e in 1 2 3 4; do
  src=ads3/e$e.mp4; [ $e = 4 ] && src=ads3new/e4.mp4
  ffmpeg -nostdin -v error -y -i $src -vf "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p" \
    -af "loudnorm=I=-17:TP=-1.5:LRA=9,aresample=48000" -ac 2 -c:v libx264 -crf 16 -preset fast \
    -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -t 15 adprep3/r$e.mp4
done
echo ad3 prep done
