#!/bin/bash
# 11/12 raw: HLG 4K HEVC -> 1080x1920 SDR 30 fps working copy (keyframe every second), video only.
# usage: enc.sh 7624   (reads f1112d/dl/7624.MOV, writes f1112d/sdr/7624.mp4)
cd /home/user/Hyperframes/f1112d && mkdir -p sdr
b=$1
VF="scale=1080:1920:flags=lanczos,zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.05:saturation=1.08,unsharp=5:5:0.3,fps=30"
ffmpeg -nostdin -v error -y -i dl/$b.MOV -map 0:v:0 -an -vf "$VF" -c:v libx264 -crf 19 -preset fast -g 30 -keyint_min 30 \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart sdr/$b.mp4 && echo "enc $b done" || echo "enc $b FAIL"
