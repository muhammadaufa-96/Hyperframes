#!/bin/bash
# mixa.sh <w> <compid> <music dB> <gain dB>: sound only (bed under the render, lifted to about -13.5 LUFS) -> f0101/fin/a_<w>.m4a
cd /home/user/Hyperframes; F=assets/footage/f0101
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 renders/$2.mp4); ST=$(python3 -c "print($D-2.5)")
ffmpeg -nostdin -v error -y -stream_loop -1 -i $F/music_$1.wav -i $F/aroll_$1.mp4 -i renders/$2.mp4 -filter_complex "[0:a]aresample=48000,highpass=f=45,volume=$3dB,atrim=0:$D,afade=t=in:d=0.6,afade=t=out:st=$ST:d=2.5[m];[1:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=whole_dur=$D[k];[m][k]sidechaincompress=threshold=0.06:ratio=2:attack=40:release=500,volume=$4dB,asplit[b1][b2];[2:a]aresample=48000,volume=$4dB[v];[v][b1]amix=inputs=2:normalize=0,aresample=192000,alimiter=limit=0.8:level=0:attack=3:release=60,aresample=48000[o]" -map "[o]" -t $D -c:a aac -b:a 192k f0101/fin/a_$1.m4a -map "[b2]" f0101/fin/b_$1.wav
for f in a_$1.m4a b_$1.wav; do echo "$f $(ffmpeg -nostdin -hide_banner -i f0101/fin/$f -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +I:|Peak:" | tr -d '\n')"; done
