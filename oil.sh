#!/bin/bash
# oil.sh FOLDER : the second plan, from save rg, in the background; a play still running there is ended first
cd ~/factorio-toolkit/challenge; python oil.py; pkill -KILL -f "sim play.*--folder .game/$1\$"; sleep 1; (LOOK=300 CK=1 FRESH= nohup ./play.sh $1 oil.plan > /tmp/play_$1.txt 2>&1 &)
