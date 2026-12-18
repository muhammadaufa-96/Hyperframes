#!/bin/bash
# 18/12: IMG_7971 (site Jalan Kebun) + IMG_7972 b-roll. SDR 1080x1920 30fps video, light audio chain.
# Video comes from the 4K HLG originals (Drive folder 18/12/26, gdown -> dlhq/); audio from the first upload (same track).
VF="scale=1080:1920:flags=lanczos,zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.08:saturation=1.12,unsharp=5:5:0.3,fps=30"
COL="-color_primaries bt709 -color_trc bt709 -colorspace bt709"
cd /home/user/Hyperframes/f1812 && mkdir -p sdr audio wav ../assets/footage/f1812
LIGHT="highpass=f=80,afftdn=nr=6:nf=-45:tn=1,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9"
ffmpeg -nostdin -v error -y -i dlhq/7971.MOV -map 0:v:0 -an -vf "$VF" -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p $COL sdr/7971.mp4
ffmpeg -nostdin -v error -y -i dl/7971.mp4 -map 0:a:0 -ac 1 -ar 48000 -af "$LIGHT" audio/7971_clean.wav
ffmpeg -nostdin -v error -y -i audio/7971_clean.wav -ar 16000 wav/7971_c16.wav
ffmpeg -nostdin -v error -y -i dlhq/7972.MOV -map 0:v:0 -an -vf "$VF" -c:v libx264 -crf 16 -preset fast -pix_fmt yuv420p $COL ../assets/footage/f1812/broll_7972.mp4
echo prep done
