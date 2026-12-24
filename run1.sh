#!/usr/bin/env bash
# Starts a game of this run and orders its first ship.  run1.sh FOLDER [STAGE]
cd "$(dirname "$0")/.."; D=.game/$1; ST=${2:-s1}
export FK_CHECKPOINT_HOURS=0
python -m fk sim start --kickoff --kit challenge/lua/start.lua --folder $D | tail -2
challenge/build.sh $1 $ST
