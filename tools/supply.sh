#!/bin/bash
# asks lua/supply.lua every half minute of real time (about ten to fifteen game minutes) while a plan without that line plays
cd /home/runner/factorio-toolkit; while sleep 25; do python -m fk game --sim --folder .game/main --file challenge/lua/supply.lua robots=14 turrets=20 >> /tmp/supply.log 2>&1; python -m fk game --sim --folder .game/main --file challenge/lua/dry.lua >/dev/null 2>&1; done
