#!/bin/bash
# fly.sh NAME TO STEPS: send the bench ship and report every 30 s until it is lost or steps end
cd /home/runner/factorio-toolkit; B="--sim --folder .game/bench"
python -m fk game $B --file challenge/lua/benchship.lua go to=$2 >/dev/null
for i in $(seq 1 $3); do python -m fk sim run 30s --folder .game/bench >/dev/null; r=$(python -m fk game $B --file challenge/lua/benchship.lua look 2>&1 | head -2); echo "$r" | grep -q "nil value" && { echo LOST; break; }; echo "$r" | sed 's/ghosts.*//' | tr '\n' ' ' | cut -c1-110; echo "$r" | grep -oE "firearm-magazine=[0-9]+|piercing-rounds-magazine=[0-9]+" | tr '\n' ' '; echo; done
