#!/bin/bash
# construction robots by hand from the frames in store (bench b1 makes the frames), until there are $1 made
F=${F:-/tmp/f}; A="--name assembling-machine-2"; m=0; t=0
while [ $m -lt ${1:-60} ] && [ $t -lt ${2:-60} ]; do t=$((t+1))
 $F carry flying-robot-frame 15 in @62,9 $A >/dev/null 2>&1; $F carry electronic-circuit 30 in @62,9 $A >/dev/null 2>&1; sleep 1
 $F carry construction-robot 50 out @62,9 $A >/dev/null 2>&1
 n=$($F game --file lua/chests.lua construction-robot|grep ^net | cut -d' ' -f3); [ "${n:-0}" -gt 0 ] && { $F carry construction-robot $n in @8,8 --name roboport >/dev/null 2>&1; m=$((m+n)); }
 echo "$t $n $m"; done
