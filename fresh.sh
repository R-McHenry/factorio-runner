#!/bin/bash
# fresh.sh FOLDER : the opening replayed from the kit in the background; stat.sh reads it
cd ~/factorio-toolkit/challenge; python opening.py >/dev/null; pgrep -f "sim play.*--folder .game/$1\$" >/dev/null && { echo busy; exit; }
(CK=1 FRESH= nohup ./play.sh $1 ${2:-opening.plan} > /tmp/play_$1.txt 2>&1 &)
