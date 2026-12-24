#!/bin/bash
# hold2.sh: by day: the western iron into the south half of home's second array
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
G="timeout 60 python -m fk game --sim --folder .game/main --file"
$G challenge/lua/decon.lua " -25,53,-25,53"; $G challenge/lua/decon.lua " -30,56,-30,57"; $G challenge/lua/decon.lua " -25,55,-25,55"; $G challenge/lua/decon.lua " -25,54,24,54"; $G challenge/lua/decon.lua "25,49,25,49"
sleep 10; challenge/lay.sh row54 oreweste ironsort; $G challenge/lua/upgrade.lua 0,0,0,0 inserter fast-inserter >/dev/null
sleep 30; challenge/lay.sh ironsort gate55 row54 oreweste
WAIT=9 timeout 100 python challenge/unclog.py copper-plate 0 49 24.9 50 | tail -1
challenge/lay.sh lasers7 lasers8 lasers12
$G challenge/lua/prio.lua 62,54 right 34,51 left   # coal to the boilers first
