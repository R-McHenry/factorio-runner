#!/bin/bash
# oil.sh FOLDER : the second plan, from save rg, in the background
cd ~/factorio-toolkit/challenge; python oil.py; (CK=1 FRESH= nohup ./play.sh $1 oil.plan > /tmp/play_$1.txt 2>&1 &)
