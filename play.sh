#!/bin/bash
# play.sh PLAN : check, play, print what matters
cd /home/runner/factorio-toolkit; F=${F:-.game/main}
python -m fk sim play challenge/$1.plan --check --folder $F || exit 1
timeout ${T:-590} python -m fk sim play challenge/$1.plan --fresh --folder $F > /tmp/$1.log 2>&1
grep -v "carry coal\|never started" /tmp/$1.log | tail -${N:-60} | cut -c1-220
if grep -q "never done: when" /tmp/$1.log; then echo "STUCK: $1"; exit 1; fi
python -m fk alerts --sim --folder $F 2>/dev/null
exit 0
