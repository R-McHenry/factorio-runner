#!/bin/bash
cd /home/runner/factorio-toolkit; pkill -f "bash ./play.sh ${1:-o}"; python -m fk sim stop --folder ${F:-.game/main} | tail -1
