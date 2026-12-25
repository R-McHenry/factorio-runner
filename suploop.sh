#!/bin/bash
# suploop.sh: every few seconds while a play runs: lua/safe.lua (no robots into a raid) and lua/supply.lua
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
G="timeout 60 python -m fk game --sim --folder .game/main --file"
while true; do
  $G challenge/lua/safe.lua 2 38 2>/dev/null | grep held | sed "s/^/$(date +%T) /"
  $G challenge/lua/supply.lua 2>/dev/null | grep "ghosts off" | sed "s/^/$(date +%T) /"
  sleep 3
done
