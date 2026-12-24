#!/bin/bash
# bship.sh NAME PLANET MINUTES ITEM=N...: a free ship of out/NAME.fkp on the bench
cd /home/runner/factorio-toolkit; B="--sim --folder .game/bench"; N=$1; shift; PL=$1; shift; M=$1; shift
T="solar-energy space-platform rocket-silo space-platform-thruster gun-turret advanced-material-processing-2 $TECH"
python -m fk game $B --file challenge/lua/benchship.lua make name=$N planet=$PL $T
(cd challenge && python ship.py $N >/dev/null)
S=$(python -m fk game $B 'for _,p in pairs(game.forces.player.platforms) do if p.surface then p.paused=false rcon.print(p.surface.name) end end' | grep platform | tail -1)
python -m fk paste challenge/out/$N.fkp @0,0 on $S $B 2>&1 | grep -E "refuses|short"
(cd challenge; python -m fk game --help >/dev/null 2>&1); L=$(cd challenge && python ship.py $N | grep collectors.lua | grep "on=$N " | sed 's/game --file lua/--file challenge\/lua/')
python -m fk game $B $L
python -m fk game $B --file challenge/lua/benchship.lua fill "$@" asteroid-collector=2 space-platform-foundation=40 >/dev/null
python -m fk sim run ${M}m --folder .game/bench >/dev/null; python -m fk game $B --file challenge/lua/benchship.lua look
