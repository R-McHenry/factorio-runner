#!/bin/bash
# feed.sh FOLDER PLATFORM: keeps the station fed: whenever the hub is short and has room, a mixed load by hand (construction robots); runs until killed.
# A hold without a free slot is a dead station: rockets cannot unload and no hand can put anything back (chunks take a slot each)
cd "$(dirname $0)/.."; F=$1; P=$2; G="python -m fk game --sim --folder $F --file"
have() { echo "$H" | grep -oE "(^|[ ,:])$1 [0-9]+" | grep -oE "[0-9]+$" | head -1; }
while true; do
  O=$($G challenge/lua/plat.lua | grep "^$P "); H=$(echo "$O" | sed 's/ | ghosts.*//'); X=$(echo "$O" | sed 's/.*ghosts//')
  [ -z "$H" ] && sleep 5 && continue
  R=$($G challenge/lua/room.lua name=$P); i=$(have iron-plate); c=$(have carbon); r=$(have repair-pack); g=$(have gun-turret); L=""
  if [ "${R:-0}" -lt 4 ]; then echo "$(date +%T) no room: $R"; sleep 4; continue; fi
  if [ ${i:-0} -lt 700 ] || [ ${c:-0} -lt 150 ]; then L=; [ ${c:-0} -lt 150 ] && L="carbon=300"; [ ${i:-0} -lt 700 ] && L="$L iron-plate=$((R > 13 ? 700 : R > 9 ? 200 : 100))"; [ ${r:-0} -lt 60 ] && L="$L repair-pack=8"; [ ${g:-0} -lt 3 ] && L="$L gun-turret=3"
    for k in asteroid-collector:1 crusher:1 electric-furnace:1 assembling-machine-2:1 solar-panel:3 inserter:3 space-platform-foundation:10; do n=${k%:*}; echo "$X" | grep -q $n && [ -z "$(have $n)" ] && L="$L $n=${k#*:}"; done
    echo "$(date +%T) $L"; challenge/ship.sh $F $P $L | tail -2; sleep 3; fi          # the pod needs its half minute
  sleep 3
done
