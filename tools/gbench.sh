#!/bin/bash
cd /home/runner/factorio-toolkit; B="--sim --folder .game/bench"; python -m fk game $B --file challenge/lua/benchland.lua on=gleba x=-40 y=-310 r=110
for f in ${1:-camp far towers works guard silo}; do python -m fk paste challenge/out/gleba_$f.fkp @0,0 force on gleba $B 2>&1 | tail -3 | cut -c1-300; done
python -m fk game $B --file challenge/lua/pic.lua on=gleba -88,-396,8,-226 | tail -172 > /tmp/gleba.pic
