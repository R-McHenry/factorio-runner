#!/bin/bash
# loads.sh SURFACE X Y SHIP < loads: sends mixed rockets one after another, each line a load for lua/cargo.lua, as rockets come ready (while a play runs)
cd "$(dirname "$0")"; while read -r l; do [ -z "$l" ] && continue; for t in $(seq 60); do r=$(./fg lua cargo.lua surface=$1 x=$2 y=$3 platform=$4 $l); case "$r" in *"sent: true"*) echo "$r"; break;; *"not overhead"*) echo "$r"; exit 1;; esac; sleep 1; done; done; ./fg lua where.lua
