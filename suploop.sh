#!/bin/bash
# suploop.sh: every few seconds while a play runs: lua/safe.lua (no robots into a raid), lua/supply.lua, and once a minute the regions laid again, what fell in them
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
G="timeout 60 python -m fk game --sim --folder .game/main --file"; k=0; R=(westall westroad mallnorth sunall steamall)
while true; do
  $G challenge/lua/safe.lua 2 38 2>/dev/null | grep off | sed "s/^/$(date +%T) /"
  $G challenge/lua/supply.lua 2>/dev/null | grep "ghosts off" | sed "s/^/$(date +%T) /"
  k=$((k+1)); if [ $((k%3)) = 0 ]; then l=${R[$(((k/3)%5))]}; challenge/lay.sh $l 2>&1 | grep "ghosts built" | grep -v " 0 ghosts" | sed "s/^/$(date +%T) /"; $G challenge/lua/safe.lua 2 38 >/dev/null 2>&1; fi
  sleep 4
done
