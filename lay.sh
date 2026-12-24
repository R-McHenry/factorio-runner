#!/bin/bash
# lay.sh LAYER...: paste layers as ghosts in the running game and string their hook wires
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
for l in "$@"; do python -m fk paste --sim --folder .game/main challenge/layouts/$l.fkp @0,0 ghosts; H=$(cat challenge/layouts/$l.hook 2>/dev/null); [ -n "$H" ] && python -m fk game --file challenge/lua/hook.lua --sim --folder .game/main $H && echo; done
