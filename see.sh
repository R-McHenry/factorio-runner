#!/usr/bin/env bash
# see.sh FOLDER [TIME]   run on that long, then the status
cd "$(dirname "$0")/.."; [ -n "$2" ] && python -m fk sim run $2 --folder .game/$1 | tail -1 | grep -v record
python -m fk game --sim --folder .game/$1 --file challenge/lua/status.lua
