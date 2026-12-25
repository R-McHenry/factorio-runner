#!/bin/bash
# bench_gleba.sh N: N minutes of the Gleba bench, the spider's errands each minute
cd "$(dirname "$0")"; for i in $(seq $1); do FG=.game/bench ./fg lua gwalk.lua x=112 y=2 yumako=600 jellynut=250 low=60 eggs=6 maker=107.5,3.5; FG=.game/bench ./fg sim run 1m >/dev/null 2>&1 || break; done
