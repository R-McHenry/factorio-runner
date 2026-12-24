#!/usr/bin/env bash
# BENCH ONLY: the whole ship built free on a fresh platform.  lab_free.sh FOLDER STAGE
cd "$(dirname "$0")/.."; F="--sim --folder .game/$1"; G="python -m fk game $F --file"
[ -d .game/$1 ] || FK_CHECKPOINT_HOURS=0 python -m fk sim start --kickoff --folder .game/$1 | tail -1
S=$($G challenge/lua/bench_free.lua name=b$RANDOM | tail -1); echo "surface $S"; echo $S > .game/$1/surface
python -m fk sim run 1s --folder .game/$1 >/dev/null
python -m fk paste challenge/out/$2.fkp @0,0 on $S $F 2>&1 | tail -15
$G challenge/lua/hubwire.lua surface=$S
$G challenge/lua/bench_free.lua fill=1 iron-plate=1000 copper-plate=1000 steel-plate=400 stone=300 stone-brick=500 electronic-circuit=400 plastic-bar=200 iron-gear-wheel=200
