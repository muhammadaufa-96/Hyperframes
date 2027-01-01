#!/bin/bash
# remix.sh <c|k|t> <compid> <name> <music dB> [gain dB]: music bed under the render, ducks lightly under the voice; crf-25 delivery copy
cd /home/user/Hyperframes; F=assets/footage/f0101; mkdir -p f0101/fin
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 renders/$2.mp4); ST=$(python3 -c "print($D-2.5)")
ffmpeg -nostdin -v error -y -stream_loop -1 -i $F/music_$1.wav -i $F/aroll_$1.mp4 -filter_complex "[0:a]highpass=f=45,volume=$4dB,atrim=0:$D,afade=t=in:d=0.6,afade=t=out:st=$ST:d=2.5[m];[1:a]aformat=channel_layouts=stereo,apad=whole_dur=$D[k];[m][k]sidechaincompress=threshold=0.06:ratio=2:attack=40:release=500[o]" -map "[o]" f0101/fin/bed_$1.wav
ffmpeg -nostdin -v error -y -i renders/$2.mp4 -i f0101/fin/bed_$1.wav -filter_complex "[0:a][1:a]amix=inputs=2:normalize=0,volume=${5:-0}dB,alimiter=limit=0.82:level=0[o]" -map 0:v -map "[o]" -c:v libx264 -crf 25 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -t $D -movflags +faststart f0101/deliver/$3.mp4 && echo "ok $3 $D"
