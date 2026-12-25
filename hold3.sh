#!/bin/bash
# hold3.sh: right after the start of `last` (from k18, 18h00): what the first go at it had found by 19h, all at once
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
G="timeout 60 python -m fk game --sim --folder .game/main --file"
$G challenge/lua/pause.lua on low-density-structure accumulator speed-module repair-pack utility-science-pack logistic-robot productivity-module@W
$G challenge/lua/pause.lua off flying-robot-frame
$G challenge/lua/limit.lua rail 200 firearm-magazine 600 advanced-circuit 0 construction-robot 100
$G challenge/lua/unmodule.lua speed-module 54 270,-80,310,-40
$G challenge/lua/prio.lua 62,54 none
$G challenge/lua/upgrade.lua 63,43,82,47 stone-furnace steel-furnace
challenge/lay.sh bricks cable3 sulfurhands steelhands enginetap lasers13 lasers14
sleep 25
$G challenge/lua/modbox.lua speed-module 28,40,62,75 electric-mining-drill
challenge/lay.sh lasers13 lasers14
