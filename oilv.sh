#!/bin/bash
# oilv.sh FOLDER NAME : a variant NAME.in of the second plan, from that folder's own `rg`
cd ~/factorio-toolkit/challenge; OIL=$2 python oil.py | grep -v "FALL\|guard3"; pkill -KILL -f "sim play.*--folder .game/$1\$"; sleep 1; (LOOK=300 CK=1 FRESH= nohup ./play.sh $1 $2.plan > /tmp/play_$1.txt 2>&1 &)
