#!/bin/bash
# pulse.sh [SECONDS]: a dozen lines on what matters: clock, robots, power, ghosts, silo, flows, research, watch
sleep ${1:-0}; cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game; G="timeout 60 python -m fk game --sim --folder .game/main --file"
echo "$(date -u +%T) $(python -m fk sim read --folder .game/main | tail -1 | grep -o 'at [0-9]*h.*')"
$G challenge/lua/bots.lua | tail -2; $G challenge/lua/eat.lua | cut -c1-330; $G challenge/lua/ghosts.lua; $G challenge/lua/raid.lua | sed -n 2p | cut -c1-400; $G challenge/lua/silo.lua | head -1; $G challenge/lua/flow.lua | tr '\n' ';' | sed 's/ made / /g; s/ used /-/g'; echo
$G challenge/lua/labs.lua; $G challenge/lua/prog.lua; for i in laser-turret battery steel-plate processing-unit; do echo -n "$i $($G challenge/lua/uses.lua $i | tail -1); "; done; echo; tail -${2:-3} /tmp/sup.log
