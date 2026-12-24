#!/usr/bin/env bash
# The whole run again, from nothing, without a hand on it: play_all.sh FOLDER   (about 75 game hours a real hour). Each step waits for what it needs.
cd "$(dirname "$0")/.."; f=$1; g() { python -m fk game --sim --folder .game/$f --file challenge/lua/"$@"; }; L=research=challenge/research_play.txt
d() { python challenge/drive.py $f "$@" $L | tail -2; }; say() { echo "== $* ($(date +%H:%M))"; }
draw() { (cd challenge; python make_ship.py $1 | head -1); }
say start; draw s1; ./challenge/run1.sh $f | tail -3; d 0.3 9m
g bill.lua u=1 oil-refinery=1 chemical-plant=10 lab=4 long-handed-inserter=20; d 0.6 10m until=tech:automation-2
say the full ship; draw s9; challenge/build.sh $f s9 1m | grep paste
g bill.lua u=1 assembling-machine-1=4 assembling-machine-2=8 chemical-plant=2 lab=1 oil-refinery=1 medium-electric-pole=6 long-handed-inserter=10; d 3 20m until=tech:productivity-module; d 6 20m until=none:assembling-machine-2
# the 285 red circuits of the start must become the blue packs for advanced oil first: without it no plastic, and no red circuit, is ever made
d 6 10m until=tech:advanced-oil-processing
g bill.lua u=1 productivity-module=30 lab=1 assembling-machine-1=2 assembling-machine-2=2 pipe=60; d 3 15m until=productivity-module:28
g putmods.lua module=productivity-module plastic-bar:3 advanced-circuit:2 simple-coal-liquefaction:3 heavy-oil-cracking:3 light-oil-cracking:3 coal-synthesis:3 carbonic-asteroid-crushing:2 advanced-carbonic-asteroid-crushing:2 chemical-science-pack:2
g bill.lua u=1 pipe=60 productivity-module=18 fast-inserter=6 lab=1; d 8 20m until=tech:bulk-inserter until=productivity-module:18; g putmods.lua module=productivity-module lab:2
say quick belts; g bill.lua ring=N underground-belt=2 fast-inserter=1
g bill.lua u=1 pipe=60 fast-inserter=6 bulk-inserter=8 lab=1; g bill.lua u=2 inserter=30 transport-belt=40 pipe=80 underground-belt=4 fast-underground-belt=2 fast-transport-belt=190
d 12 20m until=fast-transport-belt:185 until=fast-underground-belt:2 until=bulk-inserter:8; draw s11; challenge/build.sh $f s11 1m | grep paste
say collectors; d 40 20m until=tech:low-density-structure until=tech:electric-energy-distribution-1
g bill.lua u=1 pipe=60 asteroid-collector=10 iron-stick=60; g bill.lua u=2 pipe=80 inserter=50 transport-belt=160 medium-electric-pole=24 iron-stick=10; g bill.lua ring=N low-density-structure=20
d 20 20m until=asteroid-collector:10 until=medium-electric-pole:20 until=transport-belt:125; draw s12; python challenge/sync.py $f s12 | grep paste; d 0.2 6m; g floorfix.lua surface=platform-1
say better modules; d 20 20m until=tech:productivity-module-2; g bill.lua u=1 pipe=60 productivity-module=8 productivity-module-2=8; g bill.lua ring=N productivity-module=8
for job in lab:2:18 plastic-bar:3:3 simple-coal-liquefaction:3:3 heavy-oil-cracking:3:3 light-oil-cracking:3:3 coal-synthesis:3:6 chemical-science-pack:2:2 advanced-circuit:2:4 military-science-pack:2:2 production-science-pack:2:2; do
 IFS=: read r c n <<< "$job"; g bill.lua u=1 pipe=60 productivity-module=8 productivity-module-2=$((n+2)); d 30 20m until=productivity-module-2:$n; g putmods.lua module=productivity-module-2 $r:$c; done
say "done: play_stone.sh is next"; g bill.lua u=1 pipe=60
