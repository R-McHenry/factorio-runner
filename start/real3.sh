#!/bin/bash
# the real run, quickest form: real3.sh FOLDER. From an empty map to under way, nothing waited for that the ship can make on the way.
cd "$(dirname "$0")/.."; F=${1:-.game/real3}; R="python start/real.py $F"; T=$(cd ..; pwd)
(cd $T; python -m fk sim start --kickoff --kit challenge/start/kit.lua --folder $F 2>&1 | cut -c1-400)
$R power; $R until pad 5; $R silos; $R until pad 6; $R platform; $R run 60s
$R hull stage1; $R until ship 40
$R order wake; $R run 90s; $R barrels 12
$R order care+rest; $R hull ship; $R until ship 60; $R sulfur 300 700; $R rockets 1000; $R limit 250
$R order care+rest+raw; $R ready 950 14; $R rockets 0; $R sulfur 1200 2000; $R depart; $R fly 30s 900 20 leg
