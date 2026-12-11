#!/bin/bash
# 11/12 audio: site clips are clean (noise floor ~-50 dB) -> light chain; street food clips -> RNNoise heavy chain.
# writes f1112d/audio/<b>_clean.wav (48k mono) + f1112d/wav/<b>_c16.wav
cd /home/user/Hyperframes/f1112d && mkdir -p audio wav
HEAVY="highpass=f=90,lowpass=f=11000,arnndn=m=/root/models/sh.rnnn:mix=0.85,afftdn=nr=8:nf=-42:tn=1,equalizer=f=200:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=3,loudnorm=I=-16:TP=-1.5:LRA=9"
LIGHT="highpass=f=80,afftdn=nr=6:nf=-45:tn=1,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9"
for b in "$@"; do
  af=$LIGHT; case $b in 7611|7612|7613) af=$HEAVY;; esac
  ffmpeg -nostdin -v error -y -i dl/$b.MOV -map 0:a:0 -ac 1 -ar 48000 -af "$af" audio/${b}_clean.wav && ffmpeg -nostdin -v error -y -i audio/${b}_clean.wav -ar 16000 wav/${b}_c16.wav && echo "audio $b"
done
