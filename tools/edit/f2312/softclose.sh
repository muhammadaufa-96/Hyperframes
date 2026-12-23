#!/bin/bash
# 23/12 video 2: close-up of a drawer closing on its own. Real speed for the push, then ~0.35x once the hand lets go.
# -> f2312/sdr/softclose.mp4 + f2312/audio/softclose_clean.wav (read by cut2312.py like any other clip)
set -e; cd /home/user/Hyperframes
V=assets/footage/f2312/broll_tc.mp4; R=f2312/raw/TC_00025.MOV
A=39.5; M=40.43; E=41.03; K=2.8
ffmpeg -nostdin -v error -y -ss $A -to $E -i $V -filter_complex "[0:v]split[a][b];
[a]trim=0:$(python3 -c "print($M-$A)"),setpts=PTS-STARTPTS,fps=30[x];
[b]trim=$(python3 -c "print($M-$A)"),setpts=(PTS-STARTPTS)*$K,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1[y];
[x][y]concat=n=2:v=1:a=0,fps=30,setsar=1,format=yuv420p[v]" -map "[v]" -an -c:v libx264 -crf 16 -preset fast -color_primaries bt709 -color_trc bt709 -colorspace bt709 f2312/sdr/softclose.mp4
# the real push sound, then quiet room tone under the slow part so it never drops to dead silence
ffmpeg -nostdin -v error -y -ss $A -t 1.4 -i $R -f lavfi -i "anoisesrc=c=brown:a=0.05:r=48000:d=4:seed=7" -filter_complex "[0:a]aresample=48000,pan=mono|c0=c0,highpass=f=90,afade=t=in:d=0.05,afade=t=out:st=1.0:d=0.4,apad=whole_dur=4[a];[1:a]highpass=f=120,lowpass=f=3000,volume=0.8[n];[a][n]amix=inputs=2:normalize=0[o]" -map "[o]" -ac 1 -t 4 f2312/audio/softclose_clean.wav
ffprobe -v error -show_entries stream=nb_frames,duration,width,height -of csv=p=0 f2312/sdr/softclose.mp4
