#!/bin/bash
# go.sh FOLDER [rows from]: opening rebuilt and played on from the last checkpoint that still holds; the tail of what matters
cd ~/factorio-toolkit/challenge; python opening.py >/dev/null && CK=1 FRESH= ./try.sh $1 opening.plan ${2:-80} | cut -c1-900; cd ..; export PYTHONPATH=$PWD; python -m fk game --sim --folder .game/$1 --file challenge/insp.lua | cut -c1-160 | grep "assem\|chest\|ghost" | head -${3:-60}; ./challenge/net.sh $1
