#!/bin/bash
# feed.sh FOLDER PLATFORM: keeps the station fed: whenever a rocket is ready and the hub is short, a mixed load by hand (construction robots); runs until killed
cd "$(dirname $0)/.."; F=$1; P=$2
have() { echo "$H" | grep -oE "(^|[ ,:])$1 [0-9]+" | grep -oE "[0-9]+$" | head -1; }
while true; do
  H=$(python -m fk game --sim --folder $F --file challenge/lua/plat.lua | grep "^$P " | sed 's/ | ghosts.*//')
  [ -z "$H" ] && sleep 5 && continue
  i=$(have iron-plate); c=$(have carbon); r=$(have repair-pack); g=$(have gun-turret); L=""
  if [ ${i:-0} -lt 1800 ]; then L="iron-plate=700"; [ ${c:-0} -lt 300 ] && L="$L carbon=100"; [ ${r:-0} -lt 60 ] && L="$L repair-pack=10"; [ ${g:-0} -lt 3 ] && L="$L gun-turret=3"
    X=$(python -m fk game --sim --folder $F --file challenge/lua/plat.lua | grep "^$P " | sed 's/.*ghosts//'); for k in asteroid-collector:1 crusher:1 electric-furnace:1 assembling-machine-2:1; do n=${k%:*}; echo "$X" | grep -q $n && [ -z "$(have $n)" ] && [ $n != asteroid-collector ] && L="$L $n=1"; done
    echo "$(date +%T) $L"; challenge/ship.sh $F $P $L | tail -2; fi
  sleep 3
done
