#!/bin/bash
# play.sh PLAN : check, play, print what matters
cd /home/runner/factorio-toolkit; F=${F:-.game/main}
python -m fk sim play challenge/$1.plan --check --folder $F || exit 1
timeout ${T:-590} python -m fk sim play challenge/$1.plan --folder $F 2>&1 | grep -v "carry coal\|never started" | tail -${N:-60} | cut -c1-220
python -m fk alerts --sim --folder $F 2>/dev/null
