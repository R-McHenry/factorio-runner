#!/bin/bash
# frun.sh MINUTES: the Fulgora base put down whole and free on the bench, its robots, modules and home goods given, run and read
cd /home/runner/factorio-toolkit; B="--sim --folder .game/bench"
.game/fbench.sh | grep paste; python -m fk game $B --file challenge/lua/fbench.lua on=fulgora robots=25 refined-concrete=200 electric-engine-unit=200 pipe=100 efficiency-module=200 quality-module=100
python -m fk sim run 30s --folder .game/bench >/dev/null
python -m fk game $B --file challenge/lua/modules.lua on=fulgora in=electric-mining-drill item=efficiency-module n=3
python -m fk game $B --file challenge/lua/modules.lua on=fulgora in=recycler item=quality-module n=4 box=-54,-108,-28,-96
python -m fk game $B --file challenge/lua/modules.lua on=fulgora in=recycler item=efficiency-module n=3 box=-72,-108,-55,-96
python -m fk sim run ${1}m --folder .game/bench >/dev/null; python -m fk game $B --file challenge/lua/fbench.lua look on=fulgora | cut -c1-1900
