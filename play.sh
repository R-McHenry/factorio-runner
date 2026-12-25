#!/bin/bash
# play.sh PLAN [SECONDS] [FOLDER]: play a plan in the background and look in for at most SECONDS, then say where it stands
cd "$(dirname "$0")/.."; F=${3:-.game/main}; P=challenge/$1.plan
python -m fk sim play $P ${FRESH---fresh} --background --folder $F 2>&1 | grep -v "read through\|not from its" | head -5
for i in 1 2 3 4 5 6 7 8 9 10; do python -m fk game --sim --folder $F --file challenge/lua/leg.lua x=1 >/dev/null 2>&1 && break; sleep 0.5; done
for i in $(seq 1 ${2:-60}); do sleep 1; python -m fk sim status --folder $F 2>/dev/null | head -1 | grep -q running || break; done
python -m fk sim status --folder $F 2>&1 | grep -v "paste\|^lines" | tail -${4:-9}
python -m fk alerts --sim --folder $F 2>/dev/null
