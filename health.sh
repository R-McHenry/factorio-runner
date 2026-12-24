#!/bin/bash
# the newest state (or save $1): rates, power, dead islands, idle machines
/tmp/now.sh $1; H=/home/runner/factorio-toolkit/challenge/lua; /tmp/lk.sh $H/stats.lua; /tmp/lk.sh $H/power.lua; /tmp/lk.sh $H/isles.lua; /tmp/lk.sh $H/idle.lua | grep -v full_out | cut -c1-120 | head -${2:-40}; /tmp/lk.sh $H/ghg.lua | head -12
