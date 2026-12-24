#!/bin/bash
# lk.sh LUAFILE [words]: run lua on the look game
cd /home/runner/factorio-toolkit; python - "$@" <<'P'
import sys,json; sys.path.insert(0,'/home/runner/factorio-toolkit')
from fk.api import attach_planner
g=attach_planner('/home/runner/factorio-toolkit/.game/look')
kv={w.split('=')[0]:w.split('=')[1] for w in sys.argv[2:] if '=' in w}
a="local ARGS=helpers.json_to_table([==["+json.dumps({"words":[w for w in sys.argv[2:] if '=' not in w],"kv":kv})+"]==]) ARGS.words=ARGS.words or {} ARGS.kv=ARGS.kv or {}\n"
print(g.lua(a+open(sys.argv[1]).read()))
P
