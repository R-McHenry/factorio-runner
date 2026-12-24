#!/usr/bin/env bash
# Orders a stage on the ship and sees its floor laid.  build.sh FOLDER STAGE   (the floor first, then the pieces as ghosts, then what the hub forgets)
cd "$(dirname "$0")/.."; D=.game/$1; ST=$2; S=platform-1; G="python -m fk game --sim --folder $D --file"
$G challenge/out/${ST}_floor.lua surface=$S
python -m fk sim run ${3:-2m} --folder $D >/dev/null; $G challenge/lua/floorfix.lua surface=$S
python -m fk paste challenge/out/$ST.fkp @0,0 ghosts on $S --sim --folder $D 2>&1 | tail -6 | cut -c1-250
$G challenge/out/${ST}_floor.lua surface=$S tidy=1
$G challenge/lua/hubwire.lua surface=$S
