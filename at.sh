#!/bin/bash
# at.sh FOLDER x0 y0 x1 y1
cd ~/factorio-toolkit; export PYTHONPATH=$PWD; F=.game/$1; shift; python -m fk game --sim --folder $F --file challenge/at.lua "$@"
