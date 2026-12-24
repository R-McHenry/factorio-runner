#!/bin/bash
# skip.sh FOLDER NAME: builds skip.py's ship over Vulcanus, rocket by rocket, each loaded by hand with a mix. Wants in the network first: 1 starter pack, 580 foundation, 12 guns, 600 piercing rounds,
# 32 inserters, 16 poles, 24 belts, 16 panels, 44 pipes, 4 pipes to ground, 2 crushers, 2 collectors, 3 chemical plants, 2 tanks, 2 thrusters, 60 repair packs, 900 carbon
F=$1; P=$2; cd "$(dirname $0)/.."; S="--sim --folder $F"; X="@0,-55 --name rocket-silo --inventory rocket_silo_attached_cargo_unit"
g() { f=$1; shift; python -m fk game $S --file $f "$@"; }
s() { challenge/ship.sh $F $P "$@" | tail -2 | tr '\n' ' '; date +%T; }
g challenge/lua/ship.lua auto=no
for i in $(seq 60); do g challenge/lua/ship.lua s=1 | grep -q "status 7" && break; sleep 1; done
g fk/library/platform.lua create name=$P planet=vulcanus | cut -c1-120
python -m fk carry space-platform-starter-pack 1 in $X $S
for i in $(seq 60); do g fk/library/platform.lua launch name=$P x=0 y=-55 | tee /tmp/l.out | grep -q '"ok":true' && break; sleep 0.5; done; cut -c1-160 /tmp/l.out
U=$(grep -o "\"surface\":\"[^\"]*" /tmp/l.out | cut -d\" -f4); echo "on $U"; echo $U > /tmp/ship.surface
g fk/library/platform.lua go name=$P to=vulcanus | cut -c1-60
g challenge/out/skip1_floor.lua name=$P
python -m fk paste challenge/out/skip1.fkp @0,0 ghosts on $U $S
python -m fk wire @-1,-1 space-platform-hub @-1,-5 inserter red on $U $S
s space-platform-foundation=50
s gun-turret=6 inserter=10 medium-electric-pole=8 solar-panel=5 piercing-rounds-magazine=20
s space-platform-foundation=50
s transport-belt=24 gun-turret=6 inserter=8 medium-electric-pole=8 piercing-rounds-magazine=16
for i in 1 2 3 4 5 6; do s space-platform-foundation=50; done
s piercing-rounds-magazine=30 repair-pack=30 assembling-machine-2=1
s space-platform-foundation=50
g challenge/out/skip_floor.lua name=$P; python -m fk paste challenge/out/skip.fkp @0,0 ghosts on $U $S
s space-platform-foundation=50
s inserter=12 solar-panel=11 crusher=2 pipe=44 repair-pack=10
s space-platform-foundation=40 asteroid-collector=2
s chemical-plant=3 storage-tank=2 thruster=2 pipe-to-ground=6 carbon=200
for i in 1 2 3; do s piercing-rounds-magazine=50; done
s carbon=800 repair-pack=20
for i in 1 2 3 4 5 6; do s piercing-rounds-magazine=50; done
g challenge/lua/plat.lua
