#!/bin/bash
# look.sh [SECONDS] [GREP]: wait, then one page on how the game stands
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
sleep ${1:-0}; G="python -m fk game --sim --folder .game/main --file challenge/lua"
python -m fk sim read --folder .game/main | tail -1 | cut -c50-200
python -m fk alerts --sim --folder .game/main | cut -c1-170
$G/prog.lua; $G/power.lua; $G/ghosts.lua; $G/status.lua | grep -E "${2:-utility|rocket|low-dens|processing-unit|production-s|electronic|copper-plate|iron-plate|^lab@|drill@}"
$G/made.lua | tr '"' ' ' | cut -c1-1200
