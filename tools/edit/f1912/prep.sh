#!/bin/bash
# 19/12: IMG_8076 (4K HLG talking head) + two news screenshots (IMG_8079/8080). Drive folder 19/12/26 -> f1912/dl via gdown.
cd /home/user/Hyperframes/f1912 && mkdir -p sdr audio wav ../assets/footage/f1912
VF="scale=1080:1920:flags=lanczos,zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.08:saturation=1.12,unsharp=5:5:0.3,fps=30"
COL="-color_primaries bt709 -color_trc bt709 -colorspace bt709"
LIGHT="highpass=f=80,afftdn=nr=6:nf=-45:tn=1,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9"
ffmpeg -nostdin -v error -y -i dl/8076.MOV -map 0:a:0 -ac 1 -ar 48000 -af "$LIGHT" audio/8076_clean.wav
ffmpeg -nostdin -v error -y -i audio/8076_clean.wav -ar 16000 wav/8076_c16.wav
ffmpeg -nostdin -v error -y -i dl/8076.MOV -map 0:v:0 -an -vf "$VF" -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p $COL sdr/8076.mp4
echo prep done
