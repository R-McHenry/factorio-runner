#!/bin/bash
# circuits and lasers by hand in the workshop, N turns
F=${F:-/tmp/f}; A="--name assembling-machine-2"
for i in $(seq 1 ${1:-20}); do
 $F carry iron-plate 60 in @58,12 $A; $F carry copper-cable 180 in @58,12 $A; $F carry electronic-circuit 200 out @58,12 $A
 $F carry steel-plate 60 in @62,12 $A; $F carry electronic-circuit 60 in @62,12 $A; $F carry battery 36 in @62,12 $A; $F carry laser-turret 10 out @62,12 $A
 sleep 2; done >/tmp/ec.log 2>&1
