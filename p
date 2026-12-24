#!/bin/bash
# play a plan of this folder: p NAME [options]; prints the last lines
cd "$(dirname "$0")/.."; n=$1; shift
python -m fk sim play challenge/$n.plan --folder ${FG:-.game/main} "$@" 2>&1 | grep -v "^play:\|^record" | tail -25
