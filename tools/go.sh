#!/bin/bash
# go.sh PLAN...: stop what plays, then play the plans fresh one after another in the background (chain.sh)
cd /home/runner/factorio-toolkit; pkill -f "^/bin/bash /tmp/[c]hain.sh"
pgrep -f "sim play .*--folder .game/[m]ain" > /dev/null && python -m fk sim stop --folder .game/main | tail -1
pgrep -f "[m]ain/planner/config" > /dev/null || python -m fk sim start --folder .game/main | tail -1
setsid /tmp/chain.sh "$@" > /dev/null 2>&1 &
