#!/bin/bash
# sets.sh: the settings by hand that a paste over standing machines undoes
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
G="timeout 60 python -m fk game --sim --folder .game/main --file"
$G challenge/lua/pause.lua on low-density-structure speed-module repair-pack utility-science-pack logistic-robot productivity-module@W rail electric-furnace solar-panel
$G challenge/lua/limit.lua rail 200 firearm-magazine 600 advanced-circuit 0 construction-robot 100 solar-panel 200 accumulator 200
$G challenge/lua/prio.lua 62,54 none 34,51 left 189,-25 left
