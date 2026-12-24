#!/bin/bash
# stat.sh FOLDER PLAN : the record of the last play there, read without playing
cd ~/factorio-toolkit; export PYTHONPATH=$PWD; F=.game/$1; P=$(basename $2 .plan)
grep "^\[\|undone\|never done" $F/plays/$P.log | grep -v "carry\|never started" | cut -c1-230 | tail -${3:-40}
python -m fk sim table $F/plays/$P.jsonl --items ${4:-electronic-circuit,iron-gear-wheel,iron-plate,copper-plate,automation-science-pack,logistic-science-pack,power} | grep "^[0-9]h" | tail -${5:-28}
python -m fk game --sim --folder $F --file challenge/rates.lua | cut -c1-1500; python -m fk alerts --sim --folder $F | cut -c1-500; challenge/net.sh $1
