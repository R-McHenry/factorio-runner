#!/bin/bash
# op.sh FOLDER NAME : an opening variant NAME.in alone, in the background; compare with cmp.sh
cd ~/factorio-toolkit/challenge; OP=$2 python opening.py >/dev/null; pkill -KILL -f "sim play.*--folder .game/$1\$"; sleep 1
(CK=1 FRESH= nohup ./play.sh $1 $2.plan > /tmp/play0_$1.txt 2>&1 &)
