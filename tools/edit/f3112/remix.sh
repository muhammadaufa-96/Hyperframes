#!/bin/bash
# remix.sh <in.mp4> <out.mp4> <music dB> : lay the brighter bed under a finished render (picture copied, not re-rendered); ducks lightly under the voice
cd /home/user/Hyperframes
ffmpeg -nostdin -v error -y -i assets/footage/f3112/music_b.wav -i f3112/wav/draf.wav -filter_complex "[0:a]highpass=f=45,volume=$3dB[m];[1:a]aformat=channel_layouts=stereo,apad=whole_dur=89.3[k];[m][k]sidechaincompress=threshold=0.06:ratio=2:attack=40:release=500[o]" -map "[o]" f3112/fin/bed.wav
ffmpeg -nostdin -v error -y -i "$1" -i f3112/fin/bed.wav -filter_complex "[0:a][1:a]amix=inputs=2:normalize=0,alimiter=limit=0.82:level=0[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 192k -t 89.3 -movflags +faststart "$2"
