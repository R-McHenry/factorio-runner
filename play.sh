#!/bin/bash
# play.sh FOLDER PLAN : a fresh start map in that folder, then the plan
cd ~/factorio-toolkit; export PYTHONPATH=$PWD FK_CHECKPOINT_HOURS=${CK:-0}; F=.game/$1
[ -d $F/planner ] || python -m fk sim start --kickoff --folder $F | tail -1
python challenge/run.py sim play challenge/$2 ${FRESH---fresh} --folder $F 2>&1
