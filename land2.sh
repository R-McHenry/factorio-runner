#!/bin/bash
# the second trip: what the ship sets down beside the camp, ten stacks a pod
F=${F:-/tmp/f}; SP="$F game --file ../fk/library/spider.lua drop platform=meatball spiders=0"
$SP x=98 y=-50 steel-plate=1000 | cut -c1-120
$SP x=92 y=-55 processing-unit=260 electric-engine-unit=228 | cut -c1-120
$SP x=92 y=-52 low-density-structure=60 rocket-fuel=60 chemical-plant=2 electric-furnace=2 advanced-circuit=60 refined-concrete=20 pipe=60 gun-turret=8 transport-belt=44 | cut -c1-120
$SP x=95 y=-50 ice=200 carbon=200 firearm-magazine=80 iron-plate=60 electronic-circuit=100 | cut -c1-120
