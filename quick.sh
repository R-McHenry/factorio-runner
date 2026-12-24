#!/bin/bash
# quick.sh FOLDER : opening rebuilt and played; the tail of what matters
cd ~/factorio-toolkit/challenge; python opening.py >/dev/null && ./play.sh p0 x --check >/dev/null; ./try.sh $1 opening.plan ${2:-60}; cd ..; python -m fk game --sim --folder .game/$1 --file challenge/insp.lua | cut -c1-160 | grep "assem\|chest\|ghost" | head -${3:-40}; ./challenge/net.sh $1
