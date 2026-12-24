#!/usr/bin/env bash
# The first five hours, from nothing: play1.sh FOLDER
cd "$(dirname "$0")/.."; f=$1; B="python -m fk game --sim --folder .game/$f --file challenge/lua/bill.lua"; M="python -m fk game --sim --folder .game/$f --file challenge/lua/putmods.lua"
(cd challenge; python make_ship.py s1 | head -1; python make_ship.py s9 | head -1)
./challenge/run1.sh $f | tail -3
python challenge/drive.py $f 0.3 9m
$B u=1 oil-refinery=1 chemical-plant=10 lab=4 long-handed-inserter=20
python challenge/drive.py $f 0.5 10m until=tech:automation-2
challenge/build.sh $f s9 1m | grep paste
$B u=1 assembling-machine-2=8 chemical-plant=2 lab=1 oil-refinery=1 medium-electric-pole=6 long-handed-inserter=10
python challenge/drive.py $f 2 20m until=tech:productivity-module
$B u=1 productivity-module=30 lab=1 assembling-machine-2=2
python challenge/drive.py $f 1.5 15m until=productivity-module:28
$M module=productivity-module plastic-bar:3 advanced-circuit:2 simple-coal-liquefaction:3 heavy-oil-cracking:3 light-oil-cracking:3 coal-synthesis:3 carbonic-asteroid-crushing:2 advanced-carbonic-asteroid-crushing:2 chemical-science-pack:2
