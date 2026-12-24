#!/bin/bash
# watch.sh: the real run at one look: minute, benches, makers, both mines, robots, ghosts, raids, silo, research
cd /home/runner/factorio-toolkit/challenge; export G=${G:-main}; L=/tmp/lm.sh
$L lua/stats.lua roboport gun-turret flying-robot-frame logistic-robot construction-robot space-platform-foundation military-science-pack iron-ore iron-plate copper-plate firearm-magazine rocket-part 
$L lua/benches.lua | grep -E "17,"; $L lua/gsum.lua | tail -4 | cut -c1-420
for m in "435 -10 60" "-430 -10 60"; do $L lua/minesee.lua $m | grep -E "drill|turrets" | cut -c1-330; done
$L lua/raid.lua | cut -c1-260; $L lua/silosee.lua | grep parts; /tmp/up.sh grow11 1; date +%T
