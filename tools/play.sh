#!/bin/bash
# play.sh PLAN [grep-out lines]
cd /home/runner/factorio-toolkit; timeout ${T:-115} python challenge/tools/fk5.py sim play challenge/$1 --folder ${F:-.game/main} $X 2>&1 | grep -v "crawl.lua\|bar.lua\|bench.lua\|state.lua\|spider.lua go\|carry\|it never started\|at +[0-9]*s; " | tail -${2:-25} | cut -c1-230; python /tmp/L.py < /tmp/st.lua
