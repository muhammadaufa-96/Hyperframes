#!/bin/bash
# wait for each composition's check; render only the ones that passed -> renders/<id>.mp4, log f0101/render.log
cd /home/user/Hyperframes; mkdir -p renders
for id in "$@"; do
  until grep -q "^exit" f0101/chk/$id.log 2>/dev/null; do sleep 3; done
done
for id in "$@"; do
  grep -q "^exit 0" f0101/chk/$id.log || { echo "CHECK FAILED $id"; continue; }
  npx --yes hyperframes@0.8.164 render -c compositions/$id.html -o renders/$id.mp4 --sdr --quiet >f0101/r_$id.log 2>&1 && echo "done $id $(date +%T)" || echo "RENDER FAIL $id"
done
