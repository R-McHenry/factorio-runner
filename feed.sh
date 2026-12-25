#!/bin/bash
# the workshop fed by hand: gears, rounds and construction robots, N turns of it
F=${F:-/tmp/f}; A="--name assembling-machine-2"
for i in $(seq 1 ${1:-5}); do
 $F carry iron-plate 100 in @58,16 $A >/dev/null 2>&1; $F carry iron-plate 100 in @62,12 $A >/dev/null 2>&1
 $F carry flying-robot-frame 10 in @62,16 $A >/dev/null 2>&1; $F carry electronic-circuit 20 in @62,16 $A >/dev/null 2>&1
 sleep 2
 $F carry iron-gear-wheel 100 out @58,16 $A 2>&1 | tail -1 | cut -c1-40; $F carry firearm-magazine 100 out @62,12 $A 2>&1 | tail -1 | cut -c1-40
 $F carry construction-robot 20 out @62,16 $A 2>&1 | tail -1 | cut -c1-40
done
