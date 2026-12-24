#!/bin/bash
# chain.sh PLAN...: play them one after another in the background; stop at the first that has a line never done or stands still
cd /home/runner/factorio-toolkit
for p in "$@"; do STALL=${STALL:-240} .game/run.sh $p 400 30 > /tmp/$p.out 2>&1; grep -qE "never done|: line [0-9]+:|STALLED|refused|error" /tmp/$p.out && { echo "$p failed"; break; }; echo "$p done"; done > /tmp/chain.out 2>&1
