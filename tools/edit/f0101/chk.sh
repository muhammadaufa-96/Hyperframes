#!/bin/bash
# full hyperframes check of one composition: chk.sh <compid>
R=/home/user/Hyperframes; d=$R/f0101/chk/c_$1; mkdir -p $d; ln -sfn $R/assets $d/assets; sed 's|\.\./assets|assets|g' $R/compositions/$1.html > $d/index.html; cd $d
timeout 900 npx --yes hyperframes@0.8.164 check > ../$1.log 2>&1; echo "exit $?" >> ../$1.log
