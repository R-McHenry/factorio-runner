#!/bin/bash
# bench: flytest.sh SAVE PLANET MINUTES: the ship from a bench save to a planet, a line a minute
cd "$(dirname "$0")"; export FG=.game/bench
./fg sim load $1 2>&1 | tail -1; ./fg lua bench_add.lua mags=${4:-0} speed=${5:-15} | tail -1; ./fg lua ../../fk/library/platform.lua go name=ember to=$2 | cut -c1-60
for i in $(seq $3); do ./fg sim run 60s >/dev/null 2>&1; ./fg lua fly.lua | cut -c1-330; done
