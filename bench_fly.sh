#!/usr/bin/env bash
# BENCH ONLY: runs a bench ship at rest, sends it off and reads it every STEP.  bench_fly.sh FOLDER REST STEPS STEP STOP STOP...
cd "$(dirname "$0")/.."; f=$1; R=$2; n=$3; st=$4; shift 4; G="python -m fk game --sim --folder .game/$f --file"
[ "$R" != 0 ] && python -m fk sim run $R --folder .game/$f >/dev/null; $G challenge/lua/flight.lua; $G challenge/lua/route.lua "$@" wait=${WAIT:-5}
for i in $(seq $n); do python -m fk sim run $st --folder .game/$f >/dev/null; $G challenge/lua/flight.lua; done
