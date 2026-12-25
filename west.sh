#!/bin/bash
# the west mine whole: port, poles, belts, sixteen drills and a ring of guns with rounds in them
F=${F:-/tmp/f}; W="roboport@-140,92"
for p in -141.5,79.5 -142.5,81.5 -143.5,72.5 -155.5,72.5 -157.5,78.5 -141.5,88.5 -148.5,74.5 -148.5,87.5; do W="$W small-electric-pole@$p"; done
W="$W medium-electric-pole@-147.5,71.5 medium-electric-pole@-150.5,86.5"
G=""; for g in -161,73 -161,77 -161,81 -161,85 -159,89 -155,91 -157,69 -152,69 -147,69 -143,69 -138,72 -138,84 -150,92 -146,95 -140,97 -134,92 -164,75 -164,79 -164,83 -150,66 -145,66 -154,66; do G="$G gun-turret@$g"; done
B=""; for y in 74 75 76 77 78 79 80 81 82 83 84; do B="$B transport-belt@-153.5,$y.5/0"; done
for x in 153 152 151 150 149 148 147; do B="$B transport-belt@-$x.5,73.5/4"; done
for y in 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88; do B="$B transport-belt@-146.5,$y.5/8"; done
for x in $(seq 146 -1 104); do B="$B transport-belt@-$x.5,89.5/4"; done
D=""; for y in 75 78 81 84; do D="$D electric-mining-drill@-155.5,$y.5/4 electric-mining-drill@-151.5,$y.5/12"; done; for y in 76 79 82 85; do D="$D electric-mining-drill@-148.5,$y.5/4 electric-mining-drill@-144.5,$y.5/12"; done
$F game --file lua/ghost.lua surface=nauvis $W; $F game --file lua/ghost.lua surface=nauvis $G
$F game --file ../spine/lua/arm.lua -170,60,-103,102 piercing-rounds-magazine=20
[ "$1" = guns ] || { $F game --file lua/ghost.lua surface=nauvis $B; $F game --file lua/ghost.lua surface=nauvis $D; }
