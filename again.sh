#!/bin/bash
# again.sh PLAN SAVE: stop the running play of PLAN, save the game as SAVE by hand, play PLAN once more from it (its log: /tmp/PLAN.log)
cd "$(dirname "$0")"; ./stop.sh $1 | tail -1; sleep 1
(cd ..; python -m fk sim save $2 --folder .game/main | tail -1)
(N=12 ./play.sh ${3:-$1}; ./rings.sh; ./lanes.sh; ./state.sh; date +%T) > /tmp/chain.log 2>&1 &
