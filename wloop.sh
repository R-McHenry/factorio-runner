#!/bin/bash
# wloop.sh: brings Wren home from Fulgora when its list is full or its rounds low (stands in for the plan's rule)
cd "$(dirname "$0")"; for i in $(seq 200); do r=$(./fg lua shuttle.lua name=wren a=nauvis b=fulgora full=99999 low=1000 </dev/null); echo "$r"; case "$r" in *leaves*) exit;; esac; sleep 0.5; done
