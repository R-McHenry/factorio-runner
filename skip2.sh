#!/bin/bash
# skip2.sh FOLDER NAME: the second ship: a fresh platform, rounds first, the whole hold before any plan, then the finished ship in one paste
F=$1; P=$2; cd "$(dirname $0)/.."; S="--sim --folder $F"; X="@0,-55 --name rocket-silo --inventory rocket_silo_attached_cargo_unit"
g() { f=$1; shift; python -m fk game $S --file $f "$@"; }
s() { challenge/ship.sh $F $P "$@" | tail -2 | cut -c1-150 | tr '\n' ' '; date +%T; }
U=$3; if [ -z "$U" ]; then      # with a third word (the platform's surface) it goes on from the loading
exec 8> /tmp/silo.lock; flock 8
for i in $(seq 200); do g challenge/lua/ship.lua s=1 | grep -q "status 7.*aboard *$" && break; sleep 1; done
g fk/library/platform.lua create name=$P planet=vulcanus | cut -c1-120
python -m fk carry space-platform-starter-pack 1 in $X $S
for i in $(seq 90); do g fk/library/platform.lua launch name=$P x=0 y=-55 > /tmp/l.out; grep -qE '"ok":true|stands already' /tmp/l.out && break; sleep 0.5; done; cut -c1-160 /tmp/l.out
flock -u 8; exec 8>&-
echo "for _,p in pairs(game.forces.player.platforms) do if p.name=='$P' then rcon.print(p.surface.name) end end" > /tmp/sn1.lua; U=$(g /tmp/sn1.lua); echo "on $U"; [ -z "$U" ] && exit 1; fi
g fk/library/platform.lua go name=$P to=vulcanus | cut -c1-60
s repair-pack=40 gun-turret=12 solar-panel=6 inserter=10
s medium-electric-pole=16 inserter=10 transport-belt=24 assembling-machine-2=1 pipe=20 piercing-rounds-magazine=10
for i in 1 2 3 4 5 6 7 8 9 10 11 12; do s space-platform-foundation=50; done
s inserter=12 solar-panel=10 crusher=2 asteroid-collector=2 pipe=24 
s chemical-plant=3 storage-tank=2 thruster=2 pipe-to-ground=6 carbon=200
for i in 1 2 3 4; do s piercing-rounds-magazine=50; done
g challenge/out/skip_floor.lua name=$P; python -m fk paste challenge/out/skip.fkp @0,0 ghosts on $U $S
python -m fk wire @-1,-1 space-platform-hub @-1,-5 inserter red on $U $S
for i in 1 2 3 4; do s piercing-rounds-magazine=50; done
s carbon=500 repair-pack=20
for i in 1 2 3 4; do s piercing-rounds-magazine=50; done
echo READY
