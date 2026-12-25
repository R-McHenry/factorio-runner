#!/bin/bash
# military packs by hand in the workshop, N turns; also robots
F=${F:-/tmp/f}; A="--name assembling-machine-2"; c(){ $F carry "$@" $A 2>&1 | tail -1 | cut -c1-48; }
for i in $(seq 1 ${1:-5}); do
 c piercing-rounds-magazine 30 out @58,16; c grenade 20 out @62,12 
 c piercing-rounds-magazine 25 in @58,9 >/dev/null; c grenade 25 in @58,9 >/dev/null
 c coal 50 in @62,12 >/dev/null; c iron-plate 40 in @62,12 >/dev/null
 c construction-robot 30 out @62,16; c flying-robot-frame 10 in @62,16 >/dev/null; c electronic-circuit 20 in @62,16 >/dev/null
 n=$($F game --file lua/chests.lua construction-robot|grep ^net | cut -d' ' -f3); [ "$n" -gt 0 ] && $F carry construction-robot $n in @8,8 --name roboport >/dev/null
 sleep 5
done
c military-science-pack 100 out @58,9
