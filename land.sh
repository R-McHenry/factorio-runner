#!/bin/bash
# the landing on Vulcanus, order by order: three pods, the spider out of the first, the camp's ghosts (camp.txt), the rocks round it. `$F` is `python -m fk ... --sim --folder ../.game/main`.
F=${F:-/tmp/f}; SP="$F game --file ../fk/library/spider.lua"
$SP drop platform=meatball x=98 y=-56 spiders=1 construction-robot=42 logistic-robot=1 steel-chest=2 storage-chest=3 cargo-landing-pad=1 roboport=2 solar-panel=22 medium-electric-pole=16 pipe=60
$SP drop platform=meatball x=98 y=-59 spiders=0 pipe-to-ground=10 inserter=6 transport-belt=36 assembling-machine-2=4 pumpjack=1 electric-mining-drill=2 refined-concrete=30 lubricant-barrel=2 steel-plate=192 electronic-circuit=100
$SP drop platform=meatball x=98 y=-53 spiders=0 advanced-circuit=20 electric-engine-unit=20 carbon=130 iron-plate=50 gun-turret=8
sleep 5; $SP deploy surface=vulcanus x=98 y=-56 radius=6 label=spider-v
sleep 4; $SP empty x=98 y=-56 radius=12 unit=spider-v; $SP clear x=98 y=-56 radius=21 unit=spider-v
sleep 6; $F game --file lua/ghost.lua $(cat camp.txt)
