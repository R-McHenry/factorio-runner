#!/bin/bash
# a free bench: bench.sh FOLDER stage stage ... : fresh map, everything known, the stages pasted free, cells in the reactor
cd ~/factorio-toolkit; export PYTHONPATH=$PWD FK_CHECKPOINT_HOURS=0; F=.game/$1; shift
python -m fk sim stop --folder $F >/dev/null 2>&1; rm -rf $F; python -m fk sim start --kickoff --folder $F | tail -1
G="python -m fk game --sim --folder $F"
$G 'local f=game.forces.player for n in pairs(f.technologies) do if not n:find("productivity") and not n:find("speed") then f.technologies[n].researched=true end end f.enable_all_recipes() for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name="storage-chest",force="player"}) do c.insert{name="stone",count=0} end'
for s in "$@"; do python -m fk paste --sim --folder $F challenge/out/$s.fkp @0,0 force | grep -v "^paste $s: [0-9]* ghosts built"; done
$G 'for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{type = "reactor"}) do e.insert{name="uranium-fuel-cell",count=50} e.temperature=900 end'
