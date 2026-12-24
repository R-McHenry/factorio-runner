#!/bin/bash
cd /home/runner/factorio-toolkit; B="--sim --folder .game/bench"
.game/gbench.sh | grep paste; python -m fk game $B --file challenge/lua/fbench.lua on=gleba robots=20 firearm-magazine=400 solid-fuel=400 spoilage=400 yumako-seed=20 jellynut-seed=30 iron-plate=200 electronic-circuit=50 landfill=10
python -m fk game $B --file challenge/lua/arm.lua on=gleba >/dev/null
python -m fk sim run 12m --folder .game/bench >/dev/null; python -m fk game $B --file challenge/lua/fbench.lua on=gleba pentapod-egg=15; python -m fk paste challenge/out/gleba_eggs.fkp @0,0 force on gleba $B 2>&1 | tail -1; python -m fk sim run 2m --folder .game/bench >/dev/null; python -m fk game $B --file challenge/tools/e.lua | head -7; python -m fk sim run ${1}m --folder .game/bench >/dev/null; python -m fk game $B --file challenge/lua/fbench.lua look on=gleba | cut -c1-1900
