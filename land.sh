#!/bin/bash
# the landing on Vulcanus once s27.plan's three pods are down: the spider out of the first, the rocks round it, the camp's ghosts (camp.txt)
F=${F:-/tmp/f}; SP="$F game --file ../fk/library/spider.lua"
$SP deploy surface=vulcanus x=98 y=-56 radius=6 label=spider-v
sleep 4; $SP empty x=98 y=-56 radius=12 unit=spider-v; $SP clear x=98 y=-56 radius=21 unit=spider-v
sleep 6; $F game --file lua/ghost.lua $(cat camp.txt)
