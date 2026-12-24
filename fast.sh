#!/bin/bash
# fast.sh BOX...: belts, undergrounds and splitters of a box go over to fast ones
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
for b in "$@"; do python -m fk game --file challenge/lua/upgrade.lua --sim --folder .game/main $b transport-belt fast-transport-belt underground-belt fast-underground-belt splitter fast-splitter; done
sleep 6; python -m fk game --file challenge/lua/lone.lua --sim --folder .game/main
