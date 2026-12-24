#!/bin/bash
# w.sh FOLDER [N] [items] : where the second plan stands
cd ~/factorio-toolkit; export PYTHONPATH=$PWD; date +%T
grep "^\[" /tmp/play_$1.txt | grep -v "upgrade\|carry\|sp.lua" | cut -c1-120|tail -${2:-12}
python -m fk sim table $(ls -t .game/$1/plays/*.jsonl | head -1) --items ${3:-automation-science-pack,logistic-science-pack,chemical-science-pack,steel-plate,plastic-bar,advanced-circuit,engine-unit,electronic-circuit,speed-module,iron-plate,copper-plate} | awk '/^time/||/^[0-9]h/&&NR%3==0'|cut -c1-300 | tail -${4:-14}
python -m fk alerts --sim --folder .game/$1 | cut -c1-260
