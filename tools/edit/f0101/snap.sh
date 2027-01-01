#!/bin/bash
# contact sheet of a built composition: snap.sh <compid> <out> <t,t,..> [cols]  -> f0101/sheets/<out>.jpg
R=/home/user/Hyperframes; d=$R/f0101/chk/$1; mkdir -p $d; ln -sfn $R/assets $d/assets; sed 's|\.\./assets|assets|g' $R/compositions/$1.html > $d/index.html; cd $d; rm -rf s_$2
timeout 110 npx --yes hyperframes@0.8.164 snapshot --no-end --at $3 -o s_$2 > snap_$2.log 2>&1
ls s_$2/frame*.png | sort -V | sed "s/.*/file '&'/" > l_$2.txt; n=$(wc -l < l_$2.txt); c=${4:-6}; ffmpeg -nostdin -v error -y -f concat -safe 0 -i l_$2.txt -vf "scale=360:-1,tile=${c}x$(( (n+c-1)/c ))" -frames:v 1 $R/f0101/sheets/$2.jpg; echo $2 $n
