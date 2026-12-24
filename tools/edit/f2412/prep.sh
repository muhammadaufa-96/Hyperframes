#!/bin/bash
# 24/12: 4K60 HLG originals (Drive "24/12/26" -> f2412/raw) to SDR 1080x1920 30 fps. F1 look with the reds pulled back (red shop walls).
# Voice: denoise.py (max 26 dB) then the chain below -> f2412/audio/<clip>_clean.wav. $PY = py3.11 venv, $M = deepfilter.onnx (see denoise.py)
cd /home/user/Hyperframes/f2412 && mkdir -p sdr audio wav
VF="fps=30,scale=1080:1920:flags=lanczos,zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=150,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.05:saturation=0.9,unsharp=5:5:0.3"
V="highpass=f=85,equalizer=f=250:t=q:w=1.1:g=-1.5,equalizer=f=3200:t=q:w=1.1:g=2.5,speechnorm=p=0.7:e=6:c=2:r=0.0005:f=0.0005,acompressor=threshold=-21dB:ratio=3:attack=6:release=140:makeup=2,alimiter=limit=0.8,loudnorm=I=-15:TP=-1.5:LRA=7"
one() { ffmpeg -nostdin -v error -y -i raw/IMG_$1.MOV -map 0:v:0 -an -vf "$VF" -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 sdr/$1.mp4; echo "sdr $1"; }
for c in 8398 8401; do
  [ -f audio/${c}_clean.wav ] || { ffmpeg -nostdin -v error -y -i raw/IMG_$c.MOV -map 0:a:0 -ac 1 -ar 48000 wav/$c.wav && $PY ../tools/edit/f2412/denoise.py wav/$c.wav wav/${c}_dn.wav $M 26 && ffmpeg -nostdin -v error -y -i wav/${c}_dn.wav -af "$V" -ar 48000 -ac 1 audio/${c}_clean.wav; }
done
one 8405 & one 8398 & wait -n; one 8401 & wait
