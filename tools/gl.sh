#!/bin/bash
# gl.sh SECONDS: the Gleba landing on the bench, stopped after so many seconds
cd /home/runner/factorio-toolkit; (cd challenge; python s12.py); python -m fk sim stop --folder .game/bench >/dev/null 2>&1
python -m fk sim start --folder .game/bench >/dev/null 2>&1; python -m fk sim play challenge/gland.plan --folder .game/bench ${FRESH---fresh} --background >/dev/null; for i in $(seq 1 $(($1/3))); do sleep 3; python -m fk sim status --folder .game/bench 2>&1 | grep -q 'ended at' && break; done; python -m fk sim stop --folder .game/bench | tail -1 | cut -c1-200
python -m fk game --sim --folder .game/bench --file /tmp/gs.lua | cut -c1-1500; grep -vE "fort.lua|arm.lua|deploy|drop" .game/bench/plays/gland.log | tail -${2:-5} | cut -c1-140
