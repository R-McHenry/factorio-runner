#!/bin/bash
cd /home/runner/factorio-toolkit; B="--sim --folder .game/bench"; python -m fk game $B --file challenge/lua/benchland.lua on=fulgora x=-45 y=-104 r=80
for f in camp scrap works silo; do python -m fk paste challenge/out/fulgora_$f.fkp @0,0 force on fulgora $B 2>&1 | tail -3 | cut -c1-300; done
python -m fk game $B --file challenge/lua/pic.lua on=fulgora -74,-134,-18,-72 | tail -64
