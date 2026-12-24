#!/bin/bash
# all.sh FOLDER : opening then oil.plan in one background chain
cd ~/factorio-toolkit/challenge; python opening.py >/dev/null; python oil.py; pkill -KILL -f "bash -c CK=1 FRESH= ./play.sh $1 "; pkill -KILL -f "sim play.*--folder .game/$1\$"; sleep 1
(nohup bash -c "CK=1 FRESH= ./play.sh $1 opening.plan > /tmp/play0_$1.txt 2>&1; LOOK=300 CK=1 FRESH= ./play.sh $1 oil.plan > /tmp/play_$1.txt 2>&1" >/dev/null 2>&1 &)
