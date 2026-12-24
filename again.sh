#!/bin/bash
# again.sh PLAN SAVE [NEXTPLAN]: save the running game as SAVE (while it plays: a play takes its own planner down when it is stopped), stop PLAN,
# play PLAN (or NEXTPLAN) from it. Does nothing if the save fails.
cd "$(dirname "$0")"
r=$(cd ..; python -m fk sim save $2 --folder .game/main 2>&1 | tail -1); echo "$r"
case "$r" in saved*) ;; *) echo "NOT SAVED: nothing stopped"; exit 1;; esac
./stop.sh $1 | tail -1; sleep 1
(N=12 ./play.sh ${3:-$1}; ./rings.sh; ./lanes.sh; ./state.sh; date +%T) > /tmp/chain.log 2>&1 &
