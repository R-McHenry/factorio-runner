#!/bin/bash
# the real run from an empty map to the edge of its first load of ammunition: real.sh FOLDER
cd "$(dirname "$0")/.."; F=${1:-.game/main}; R="python start/real.py $F"; T=$(cd ..; pwd)
(cd $T; python -m fk sim start --kickoff --kit challenge/start/kit.lua --folder $F 2>&1 | cut -c1-400)
$R power; $R until pad 5; $R silos; $R until pad 5; $R platform; $R run 90s
$R hull stage1; $R until ship 40            # the hub asks for floor by itself; an order larger than the bare hub would stop every rocket
$R order wake; $R run 3m; $R barrels 12
$R order wake+rest; $R hull ship; $R until ship 40; $R limit 250
$R order wake+rest+raw; $R fly 60s 30
