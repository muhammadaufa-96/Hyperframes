#!/bin/bash
# render rough cut <w> and print per-piece re-transcription
cd /home/user/Hyperframes/f0712
w=$1
python3 -I /home/user/Hyperframes/tools/edit/f0712/rough.py $w --render 2>&1 | tail -1
mkdir -p edit/chk_$w && ffmpeg -nostdin -v error -y -i edit/draft/rough_$w.mp4 -ac 1 -ar 16000 edit/chk_$w/a.wav && (cd edit/chk_$w && npx hyperframes transcribe a.wav -m large-v3-turbo -l ms --json > log.txt 2>&1)
python3 -c "
import json
segs=json.load(open('edit/segs_$w.json'))['segments']; t=json.load(open('edit/chk_$w/transcript.json'))
for i,s in enumerate(segs):
    print(i, f\"{s['out_in']:6.1f} |\", ' '.join(x['text'] for x in t if s['out_in']-0.1<=x['start']<s['out_out']-0.1))"
ffprobe -v error -show_entries format=duration -of csv=p=0 edit/draft/rough_$w.mp4
