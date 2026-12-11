#!/bin/bash
# rough cut <w> + per-piece re-transcription (whisper on the cut)
cd /home/user/Hyperframes/f1112d
w=$1
python3 -I /home/user/Hyperframes/tools/edit/f1112d/cuts.py $w --rough | tail -1 >/dev/null
mkdir -p edit/chk_$w && ffmpeg -nostdin -v error -y -i edit/draft/rough_$w.mp4 -ac 1 -ar 16000 edit/chk_$w/a.wav && (cd edit/chk_$w && npx hyperframes transcribe a.wav -m large-v3-turbo -l ms --json > log.txt 2>&1)
python3 -I -c "
import json
segs=json.load(open('edit/segs_$w.json'));d=segs['duration'];segs=segs['segments']; t=json.load(open('edit/chk_$w/transcript.json'))
t=t['words'] if isinstance(t,dict) else t
for i,s in enumerate(segs):
    print(i, f\"{s['out_in']:6.1f} |\", ' '.join(x['text'] for x in t if s['out_in']-0.1<=x['start']<s['out_out']-0.1))
print('dur',d)"
