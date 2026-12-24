#!/bin/bash
# ring.sh: what was done by hand at the start of `ring`, in this order
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
G="timeout 60 python -m fk game --sim --folder .game/main --file"
for i in laser-turret speed-module fast-inserter medium-electric-pole; do echo "$i $($G challenge/lua/uses.lua $i | tail -1)"; done
challenge/lay.sh lasers9 lasers8 lasers10
$G challenge/lua/pause.lua on rail production-science-pack electric-furnace@E productivity-module utility-science-pack logistic-robot speed-module flying-robot-frame
$G challenge/lua/modules.lua speed-module processing-unit electronic-circuit@E electric-mining-drill@E
$G challenge/lua/upgrade.lua 62,11,80,20 inserter fast-inserter
python -m fk game --sim --folder .game/main 'for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type="splitter",position={189.5,-25}}) do e.splitter_output_priority="left" end'
challenge/lay.sh oreweste lasers7 enginetap
for b in " -29,40,-29,45" " -28,40,-28,40" "25,49,25,49"; do $G challenge/lua/decon.lua "$b"; done
sleep 8; challenge/lay.sh ironsort lasers9 lasers8 lasers10 oreweste lasers7 enginetap
$G challenge/lua/ghosts.lua
$G challenge/lua/decon.lua "287,41,287,41"   # the satellite is in the silo: its bench would take a hundred more processing units
