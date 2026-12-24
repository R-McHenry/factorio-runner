#!/bin/sh
# bg.sh NAME MINUTES [from SAVE]: a run in the background, its lines in /tmp/NAME.log
pkill -f "run.py $1 " ; sleep 1
nohup setsid python run.py "$@" > /tmp/$1.log 2>&1 < /dev/null &
