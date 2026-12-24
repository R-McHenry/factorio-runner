#!/bin/bash
# cmp.sh FOLDER PLANNAME : one opening's growth, minute by minute
cd ~/factorio-toolkit; export PYTHONPATH=$PWD
python -m fk sim table .game/$1/plays/$2.jsonl --items iron-plate,copper-plate,iron-gear-wheel,transport-belt,inserter,electric-mining-drill,assembling-machine-1,automation-science-pack | awk '/^time/||/^[0-9]h/' | cut -c1-240 | tail -${3:-18}
