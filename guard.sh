#!/bin/bash
# guard.sh NAME: every half minute, while the plant on Gleba is whole, the running play is saved as NAME; it stops at the first loss (then the save is from before it)
cd "$(dirname "$0")"; while sleep 25; do r=$(./fg lua nut.lua </dev/null 2>/dev/null | tail -1); case "$r" in *"bio "[4-9]*"spider 1"*) ./fg sim save $1 </dev/null >/dev/null 2>&1; echo "$r saved $(./fg lua lc.lua </dev/null | tail -1)";; *) echo "$r STOP"; break;; esac; done
