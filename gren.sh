#!/bin/bash
# grenades and military packs, by hand, for as long as the play runs; the packs go straight into the labs
F=${F:-/tmp/f}; A="--name assembling-machine-2"; j=0; L=($(cat /tmp/labs.txt))
while [ "$(date -u +%H%M)" -lt 0148 ]; do
 $F carry grenade 20 out @62,12 $A; $F carry coal 20 in @62,12 $A; $F carry iron-plate 25 in @62,12 $A; $F carry grenade 10 in @58,9 $A
 j=$((j+1)); if [ $((j%8)) = 0 ]; then $F carry stone-wall 60 in @58,9 $A; $F carry firearm-magazine 20 in @58,16 $A; $F carry steel-plate 20 in @58,16 $A;$F carry copper-plate 80 in @58,16 $A; $F carry piercing-rounds-magazine 20 out @58,16 $A; $F carry piercing-rounds-magazine 20 in @58,9 $A; $F carry military-science-pack 60 out @58,9 $A; sleep 1
  for p in ${L[@]:0:16}; do $F carry military-science-pack 2 in @$p --name lab; done; fi
 sleep 1.5
done >/tmp/gren.log 2>&1
