#!/bin/bash
# station.sh FOLDER NAME: a station from the first rocket to a full crew of guns, each rocket loaded by hand with a mix, back to back.
# Wants in the network first: 300 of each rocket part, 220 foundation, 3 packs, 12 guns, 1600 iron. The guns must be fed within the hour: the first try died.
F=$1; P=$2; cd "$(dirname $0)/.."; S="--sim --folder $F"; X="@0,-55 --name rocket-silo --inventory rocket_silo_attached_cargo_unit"
g() { f=$1; shift; python -m fk game $S --file $f "$@"; }
g challenge/lua/ship.lua auto=no
# (whatever an earlier try left aboard: `fk carry ITEM N out`)
g fk/library/platform.lua create name=$P planet=vulcanus | cut -c1-120
python -m fk carry space-platform-starter-pack 1 in $X $S
for i in $(seq 40); do g fk/library/platform.lua launch name=$P x=0 y=-55 | tee /tmp/l.out | grep -q '"ok":true' && break; sleep 0.5; done; cut -c1-160 /tmp/l.out
U=$(grep -o "\"surface\":\"[^\"]*" /tmp/l.out | cut -d\" -f4); echo "on $U"
g fk/library/platform.lua go name=$P to=vulcanus | cut -c1-60
g challenge/out/guns_floor.lua name=$P
python -m fk paste challenge/out/guns.fkp @0,0 ghosts on $U $S
python -m fk wire @-1,-1 space-platform-hub @-4,4 inserter red on $U $S
challenge/ship.sh $F $P space-platform-foundation=50
challenge/ship.sh $F $P iron-plate=300 inserter=7 medium-electric-pole=7 gun-turret=5 assembling-machine-2=1 solar-panel=4 repair-pack=22
challenge/ship.sh $F $P space-platform-foundation=50
challenge/ship.sh $F $P space-platform-foundation=15 iron-plate=600
g challenge/lua/plat.lua
