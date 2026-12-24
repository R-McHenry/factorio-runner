#!/bin/bash
# restart.sh PLAN: stop the main play and go on from its latest checkpoint before the first changed line
cd /home/runner/factorio-toolkit; pkill -f "[c]hain.sh"; pkill -f "folder .game/main"; sleep 1; python -m fk sim stop --folder .game/main | tail -1; python -m fk sim start --folder .game/main | tail -1
(Y= setsid /tmp/chain.sh $1 > /dev/null 2>&1 &)
