#!/bin/bash
# see.sh: the raids at a glance: robots, stock, enemies in the north-west, ghosts, dry turrets
cd /home/runner/factorio-toolkit; M="timeout 50 python -m fk game --sim --folder .game/main --file"
$M challenge/lua/nets.lua x construction-robot gun-turret firearm-magazine piercing-rounds-magazine repair-pack | tail -1; $M challenge/lua/near.lua -140,-90,-40,20 | cut -d' ' -f1 | sort | uniq -c | tr '\n' ' '; echo
$M challenge/lua/gh.lua x | grep -v "spawner\|worm\|units\|acid" | cut -c1-200; $M challenge/lua/foe.lua x | grep dry; $M spider.lua list | grep -o '"health":[0-9]*'
