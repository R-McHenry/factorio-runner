#!/bin/bash
# the newest state of the main play (or a named save), loaded into the look game
cd /home/runner/factorio-toolkit; S=.game/main/planner/write/saves; if [ -n "$1" ]; then T=$S/$1.zip; [ -f /tmp/saves/$1.zip ] && T=/tmp/saves/$1.zip; else T=$(ls -t $S/play-*.zip | grep -v tmp | sed -n ${N:-1}p); fi
python -m fk sim status --folder .game/look 2>&1 | grep -q "not running" && python -m fk sim start --folder .game/look 2>&1 | tail -1
cp $T .game/look/planner/write/saves/now.zip; cp ${T%.zip}.record.jsonl .game/look/planner/write/saves/now.record.jsonl; python -m fk sim load now --folder .game/look 2>&1 | tail -1
