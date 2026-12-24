#!/bin/bash
# the Fulgora bench (second game): play f1.plan, print what did not paste and the last looks
cd /home/runner/factorio-toolkit; timeout 280 python -m fk sim play challenge/${1:-f1}.plan --fresh --folder .game/look 2>&1 | grep "left\|Error\|error" | cut -c1-200 | head; cd challenge; python - ${1:-f1} <<'P'
import json,sys
for l in open('../.game/look/plays/%s.jsonl'%sys.argv[1]):
    d=json.loads(l); c=d.get('changed') or {}
    if isinstance(c,dict):
        for f in c.get('findings') or []: print(f['msg'][:200],f['where'])
P
G=look python flook.py ${1:-f1} ${2:-1}
