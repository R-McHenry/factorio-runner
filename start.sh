#!/bin/bash
# makes the start: the kit on fulgora, then the planner told that it plays there. Usage: challenge/start.sh .game/main
F=${1:-.game/main}
python -m fk sim start --kickoff --kit challenge/kit/fulgora.lua --folder $F && python -m fk sim stop --folder $F
python - "$F" <<'P'
import json,sys
p=sys.argv[1]+'/planner/world.json'; w=json.load(open(p)); w['surface']='fulgora'; json.dump(w,open(p,'w'),indent=1)
P
python -m fk sim start --folder $F
