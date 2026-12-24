#!/bin/bash
# hold1.sh: by hand right after the start of `keep` (from h1630): guns, batteries and the units for the rocket; nothing that keeps robots busy at night
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
G="timeout 60 python -m fk game --sim --folder .game/main --file"
for i in $(seq 40); do python -m fk sim read --folder .game/main 2>/dev/null | tail -1 | grep -q "running.* at 16h" && break; sleep 1; done
$G challenge/lua/pause.lua on rail production-science-pack electric-furnace@E productivity-module utility-science-pack logistic-robot speed-module flying-robot-frame accumulator solar-panel
challenge/lay.sh lasers9 lasers11
$G challenge/lua/decon.lua "287,41,287,41"; $G challenge/lua/decon.lua 192,96,192,96; $G challenge/lua/decon.lua "290,36,297,42"
for x in 204 211 218 225; do $G challenge/lua/decon.lua "$x,49,$x,49" long-handed-inserter; done
$G challenge/lua/modules.lua speed-module battery sulfur@E processing-unit laser-turret electronic-circuit@E
$G challenge/lua/upgrade.lua 62,11,80,20 inserter fast-inserter
python -m fk game --sim --folder .game/main 'for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type="splitter",position={189.5,-25}}) do e.splitter_output_priority="left" end'
challenge/lay.sh lasermake padbench acidhands pufast lasers9 lasers11
