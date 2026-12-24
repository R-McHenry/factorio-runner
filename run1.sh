#!/usr/bin/env bash
# Starts a game of this run and orders its first ship.  run1.sh FOLDER [STAGE]
cd "$(dirname "$0")/.."; D=.game/$1; ST=${2:-s1}; G="python -m fk game --sim --folder $D --file"
export FK_CHECKPOINT_HOURS=0
python -m fk sim start --kickoff --kit challenge/lua/start.lua --folder $D | tail -2
S=platform-1
$G challenge/out/${ST}_floor.lua surface=$S
python -m fk paste challenge/out/$ST.fkp @0,0 ghosts on $S --sim --folder $D 2>&1 | tail -4
$G challenge/out/${ST}_floor.lua surface=$S tidy=1
$G challenge/lua/hubwire.lua surface=$S
