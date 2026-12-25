#!/bin/bash
# loads.sh SURFACE X Y SHIP < loads: sends mixed rockets one after another, each line a load for lua/cargo.lua, as the ship is overhead and rockets come ready (while a play runs)
cd "$(dirname "$0")"; while read -r l; do [ -z "$l" ] && continue; for t in $(seq 900); do r=$(./fg lua cargo.lua surface=$1 x=$2 y=$3 platform=$4 $l </dev/null 2>&1); case "$r" in *"sent: true"*) echo "$r"; break;; esac; sleep 0.4; done; done; echo done
