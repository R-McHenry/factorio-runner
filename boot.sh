#!/bin/bash
# iron from nothing: a share of the scarce plates into circuits by hand, the rest into drills at bench b3
F=${F:-/tmp/f}
for i in $(seq 1 ${1:-6}); do
$F carry iron-plate 21 out @31,20 --name requester-chest | tail -1 | cut -c1-40
$F carry iron-plate 21 in @58,12 --name assembling-machine-2 >/dev/null; sleep 3
$F carry electronic-circuit 24 out @58,12 --name assembling-machine-2 | tail -1 | cut -c1-44
sleep 3; done
$F game --file /tmp/dr.lua | grep "^256"; $F game --file lua/iron.lua | grep iron-plate
