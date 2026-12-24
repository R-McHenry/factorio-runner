#!/bin/sh
# job.sh LOGNAME SCRIPT ARGS...: a script in the background, its lines in /tmp/LOGNAME.log
name=$1
shift
nohup setsid python "$@" > /tmp/$name.log 2>&1 < /dev/null &
