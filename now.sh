#!/bin/bash
# the newest state of the main play, loaded into the look game
cd /home/runner/factorio-toolkit; S=.game/main/planner/write/saves; T=${1:+$S/$1.zip}; T=${T:-$(ls -t $S/*.zip | sed -n 2p)}
cp $T .game/look/planner/write/saves/now.zip; cp ${T%.zip}.record.jsonl .game/look/planner/write/saves/now.record.jsonl; python -m fk sim load now --folder .game/look | tail -1
