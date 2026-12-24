#!/bin/bash
# start.sh [FOLDER]: the Vulcanus start in a game folder (default .game/main), run from the toolkit's folder.
F=${1:-.game/main}
python -m fk sim start --kickoff --kit challenge/lua/kit.lua --folder $F || exit 1
python -m fk sim stop --folder $F
sed -i 's/"surface": "nauvis"/"surface": "vulcanus"/' $F/planner/world.json
python -m fk sim start --folder $F
