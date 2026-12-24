#!/bin/bash
# play.sh PLAN [SECONDS]: play a plan in .game/main (from its last good checkpoint) and say how it went
cd "$(dirname "$0")/.."; export PYTHONPATH=$PWD FK_PACK=base-game; F=${GAMEDIR:-.game/main}
python -m fk sim stop --folder $F >/dev/null 2>&1
python challenge/mkplan.py $1 || exit 1
python -m fk sim start --folder $F >/dev/null 2>&1
python -m fk sim play challenge/plans/$1.plan --folder $F $3 --background 2>&1 | grep -i "line \|error" | cut -c1-400
for i in $(seq ${2:-50}); do sleep 1; python -m fk sim status --folder $F 2>/dev/null | tail -30 | grep -q "ended at" && break; done
grep -o "MISSING[^\"]*" $F/plays/$(basename $1).jsonl | sort -u | head -5
python -m fk sim read --folder $F | grep -v "never started\|carry\|^record\|read through Lua" | tail -${4:-10} | cut -c1-260
python -m fk sim status --folder $F | tail -1 | cut -c1-200
python -m fk alerts --sim --folder $F 2>/dev/null | head -7 | cut -c1-250
