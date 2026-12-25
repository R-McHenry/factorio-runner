#!/bin/bash
# look.sh [N]: N looks at Gleba and the raft, a second apart
cd "$(dirname "$0")/.."; G="python -m fk game --sim --folder .game/replay"
for i in $(seq 1 ${1:-1}); do $G --file challenge/lua/gstate.lua x=1 | grep -o "[^0-9a-z]k = [0-9]*\|hp [0-9]*\|crop = [0-9]*\|home = [0-9]*\|trips = [0-9]*\|dead[^,]*\|leg.*" | tr '\n' ' '; $G --file challenge/lua/net2.lua on=gleba at=7,-2 | tr ' ' '\n' | grep -E "biof|nutr|yuma|jellynut=|egg|science" | tr '\n' ' '; $G --file challenge/lua/ship.lua x=1 | grep -o "firearm.*"| head -1; [ $i -lt ${1:-1} ] && sleep 0.8; done
