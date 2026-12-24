#!/bin/bash
# the newest state (or save $1): rates, power, dead islands, idle machines
/tmp/now.sh $1; H=/home/runner/factorio-toolkit/challenge/lua; /tmp/lm.sh $H/stats.lua; /tmp/lm.sh $H/power.lua; /tmp/lm.sh $H/isles.lua; /tmp/lm.sh $H/idle.lua | grep -v full_out | cut -c1-120 | head -${2:-40}; /tmp/lm.sh $H/ghg.lua | head -12
