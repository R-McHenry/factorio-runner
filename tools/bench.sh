#!/bin/bash
# bench.sh FOLDER PLAN: stop the bench game's play and play PLAN there fresh in the background
cd /home/runner/factorio-toolkit; pgrep -f "sim play .*--folder .game/$1" >/dev/null && python -m fk sim stop --folder .game/$1 | tail -1 | cut -c1-90
pgrep -f "$1/planner/config" >/dev/null || python -m fk sim start --folder .game/$1 | tail -1 | cut -c1-90
setsid python -m fk sim play challenge/$2.plan --folder .game/$1 --fresh > /tmp/$2.log 2>&1 &
