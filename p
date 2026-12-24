#!/bin/bash
# play a plan of this folder: p NAME [options]; prints the last lines; fails when a line was never done
cd "$(dirname "$0")/.."; n=$1; shift
python -m fk sim play challenge/$n.plan --fresh --folder ${FG:-.game/main} "$@" 2>&1 | grep -v "^play:\|^record\|never started" | tail -${T:-25} | tee /tmp/last.$$
! grep -q "never done\|stopped at\|refused" /tmp/last.$$
