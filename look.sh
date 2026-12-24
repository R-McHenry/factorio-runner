#!/bin/bash
# look.sh FOLDER TIME... : runs on by each time and prints the rates after it
cd ~/factorio-toolkit; export PYTHONPATH=$PWD; F=.game/$1; shift
for t in "$@"; do python -m fk sim run $t --folder $F >/dev/null; done; python -m fk game --sim --folder $F --file challenge/rates.lua
