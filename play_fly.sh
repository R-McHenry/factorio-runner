#!/usr/bin/env bash
# Engines and guns, a full hold of rounds and floor to mend with, then PLANET and home.  play_fly.sh FOLDER PLANET [built]   ("built": the ship has its engines already)
cd "$(dirname "$0")/.."; f=$1; to=$2; g() { python -m fk game --sim --folder .game/$f --file challenge/lua/"$@"; }; run() { python -m fk sim run $1 --folder .game/$f >/dev/null; }
L="research=$([ $f = main ] && echo challenge/research.txt || echo challenge/research_all.txt)"; d() { python challenge/drive.py $f "$@" $L | tail -1; }
if [ -z "$3" ]; then
 g bill.lua u=1 pipe=60 iron-stick=60 pipe-to-ground=14 chemical-plant=3; g bill.lua u=2 inserter=70 transport-belt=130 fast-inserter=6 bulk-inserter=3 medium-electric-pole=14 thruster=2 gun-turret=40 space-platform-foundation=480
 d 40 20m until=gun-turret:36 until=space-platform-foundation:470 until=thruster:2 until=tech:space-platform-thruster until=pipe-to-ground:12 until=chemical-plant:3
 (cd challenge; python make_ship.py s13 | head -1); python challenge/sync.py $f s13 | grep paste; run 5m; g floorfix.lua surface=platform-1
fi
g bill.lua u=1 pipe=60 iron-stick=60; g bill.lua u=2 inserter=30 transport-belt=40 pipe=40 gun-turret=8 space-platform-foundation=60 firearm-magazine=3000; g bill.lua ring=N firearm-magazine=240 | wc -c
d 40 10m until=firearm-magazine:2950 until=space-platform-foundation:40 until=tech:planet-discovery-$to
g route.lua $to nauvis wait=20
for i in $(seq 14); do run 60s; g flight.lua; [ $i -gt 5 ] && g flight.lua | grep -q " nauvis speed 0 " && break; [ $i = 8 ] && g route.lua nauvis wait=99999; done
g route.lua nauvis wait=99999; g bill.lua ring=N firearm-magazine=20 | wc -c; g bill.lua u=2 inserter=30 transport-belt=40 pipe=40 gun-turret=8 space-platform-foundation=60 firearm-magazine=400
