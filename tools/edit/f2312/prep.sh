#!/bin/bash
# 23/12: 4K60 HLG originals (Drive "23/12/26" -> f2312/raw) to SDR 1080x1920 30 fps with the F1 look + light audio chain.
VF="fps=30,scale=1080:1920:flags=lanczos,zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.08:saturation=1.12,unsharp=5:5:0.3"
COL="-color_primaries bt709 -color_trc bt709 -colorspace bt709"
LIGHT="highpass=f=80,afftdn=nr=6:nf=-45:tn=1,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9"
cd /home/user/Hyperframes/f2312 && mkdir -p sdr audio edit deliver
one() { ffmpeg -nostdin -v error -y -i raw/IMG_$1.MOV -map 0:v:0 -an -vf "$VF" -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p $COL sdr/$1.mp4; }
aud() { ffmpeg -nostdin -v error -y -i raw/IMG_$1.MOV -map 0:a:0 -ac 1 -ar 48000 -af "$LIGHT" audio/$1_clean.wav; }
for c in 8110 8111 8159; do aud $c & done
(one 8111; one 8159) & one 8110 & wait
# crop hides the burned-in address/time stamp (top right)
ffmpeg -nostdin -v error -y -i raw/TC_00025.MOV -map 0:v:0 -map 0:a:0 -vf "crop=iw*0.8:ih*0.8:iw*0.1:ih*0.2,scale=1080:1920:flags=lanczos,eq=contrast=1.08:saturation=1.12,unsharp=5:5:0.5,fps=30" -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -c:a aac ../assets/footage/f2312/broll_tc.mp4
echo prep done

# hook b-roll for video 2: unused take of the install
ffmpeg -nostdin -v error -y -ss 37.9 -t 3 -i sdr/8159.mp4 -an -c:v libx264 -crf 17 -preset fast -g 15 -pix_fmt yuv420p ../assets/footage/f2312/broll_hook.mp4
