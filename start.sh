#!/bin/bash
# a fresh start of this run in game folder $1 (default .game/main)
cd "$(dirname "$0")/.."; f=${1:-.game/main}
(cd challenge && python make_kit.py)
python -m fk sim start --kickoff --kit challenge/kickoff_gleba.lua --folder $f
sed -i 's/"surface": "nauvis"/"surface": "gleba"/' $f/planner/world.json
