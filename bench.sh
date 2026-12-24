#!/bin/bash
# bench.sh SAVE FILE.lua WORDS: look at a test bench's save
cd /home/runner/factorio-toolkit; F=.game/bench
python -m fk sim start --folder $F > /dev/null 2>&1
[ "$1" = - ] || python -m fk sim load $1 --folder $F 2>&1 | tail -1; f=$2; shift 2
timeout 60 python -m fk game --sim --folder $F --file challenge/$f "$@" 2>&1
