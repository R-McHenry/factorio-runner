#!/bin/bash
# gears, belts, inserters and green packs, turn after turn, with military packs besides
F=${F:-/tmp/f}; A="--name assembling-machine-2"; L=($(cat /tmp/labs.txt)); j=0
while [ "$(date -u +%H%M)" -lt 0148 ]; do j=$((j+1))
 $F carry iron-plate 100 in @62,9 $A; $F carry iron-gear-wheel 100 out @62,9 $A
 if [ $((j%4)) = 0 ]; then for p in 38,4 38,10 39,16 43,6 44,12 45,18; do $F carry transport-belt 12 in @$p $A;  $F carry inserter 12 in @$p $A; done; fi
 sleep 2; done >/tmp/gears.log 2>&1
