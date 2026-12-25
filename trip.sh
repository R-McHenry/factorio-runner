#!/bin/bash
# trip.sh SAVE [ROUNDS]: one round trip of ship2 to Fulgora: save, go, take packs, then rockets of rounds until ROUNDS lie in the hold (450), home.
cd "$(dirname "$0")/.."; M="timeout 50 python -m fk game --sim --folder .game/main --file"; W=${2:-450}
hub() { $M challenge/lua/orbit.lua x | sed -n '/^ship2 (/,/ghosts/p'; }
num() { grep -o "$1 [0-9]*" | head -1 | grep -o '[0-9]*$'; }
python -m fk sim save $1 --folder .game/main | tail -1
$M challenge/lua/unask.lua name=ship2; $M challenge/lua/askmin.lua name=ship2 from=fulgora electromagnetic-science-pack:2000:200 | cut -c1-20
$M platform.lua go name=ship2 to=fulgora | cut -c1-20
for i in $(seq 60); do sleep 1; h=$(hub); p=$(echo "$h" | num science-pack); [ "${p:-0}" -gt 0 ] && break; done
echo "packs $p rounds $(echo "$h" | num firearm-magazine) $(date +%T)"
$M challenge/lua/askmin.lua name=ship2 from=fulgora electromagnetic-science-pack:10:200 firearm-magazine:1500:100 | cut -c1-20
for i in $(seq 40); do sleep 1; h=$(hub); r=$(echo "$h" | num firearm-magazine); echo -n "${r:-0} "; [ "${r:-0}" -ge $W ] && break; done; echo
$M challenge/lua/unask.lua name=ship2; $M platform.lua go name=ship2 to=nauvis | cut -c1-20
for i in $(seq 30); do sleep 2; h=$(hub); echo -n "$(echo "$h" | num firearm-magazine) "; echo "$h" | grep -q "at nauvis" && break; done; echo; echo "$h" | cut -c1-300; date +%T
