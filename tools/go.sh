#!/bin/bash
# go.sh PLAN...: end what plays and its watchers, then play these one after another in the background
pkill -f tools/chain.sh; pkill -f .game/run.sh; sleep .5
cd /home/runner/factorio-toolkit/challenge; (STALL=${STALL:-60} setsid nohup tools/chain.sh "$@" >/dev/null 2>&1 &)
