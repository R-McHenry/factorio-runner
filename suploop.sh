#!/bin/bash
# suploop.sh: lua/supply.lua every few seconds while a play runs (the plan's own rule fires every three game minutes, too seldom for the pack makers)
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
while true; do python -m fk game --file challenge/lua/supply.lua --sim --folder .game/main >/dev/null 2>&1; sleep 7; done
