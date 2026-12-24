#!/bin/bash
# more.sh PLAN: the running plan has grown at its end: stop, and go on from the latest checkpoint before the first changed line
cd /home/runner/factorio-toolkit; python -m fk sim play challenge/$1.plan --check --folder .game/main | grep -q "the plan reads" || { python -m fk sim play challenge/$1.plan --check --folder .game/main | tail -2 | cut -c1-300; exit 1; }; pkill -f "^/bin/bash /tmp/[c]hain.sh"
pgrep -f "sim play .*--folder .game/[m]ain" > /dev/null && python -m fk sim stop --folder .game/main | tail -1
pgrep -f "[m]ain/planner/config" > /dev/null || python -m fk sim start --folder .game/main | tail -1
sleep 2
Y= setsid /tmp/chain.sh "$@" > /dev/null 2>&1 &
