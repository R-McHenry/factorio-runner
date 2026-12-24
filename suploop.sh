#!/bin/bash
# suploop.sh: every few seconds while a play runs: lua/supply.lua, and the western watch (no robots into a raid; what fell is laid again when it has passed)
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
L=x; k=0
while true; do
  timeout 60 python -m fk game --file challenge/lua/supply.lua --sim --folder .game/main 2>&1 | grep -v "^supply {}" 
  D=$(timeout 60 python -m fk game --file challenge/lua/danger.lua --sim --folder .game/main " -450,165,-358,248" 3 2>/dev/null | grep -o "DANGER.*\|CALM.*")
  [ "${D%% *}" != "${L%% *}" ] && echo "$(date +%T) $D"
  k=$((k+1))
  if [ "${D%% *}" = CALM ] && { [ "${L%% *}" = DANGER ] || [ $((k%12)) = 0 ]; }; then challenge/lay.sh westall 2>&1 | grep "ghosts built" ; fi
  L=$D; sleep 6
done
