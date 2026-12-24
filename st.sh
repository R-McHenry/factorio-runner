#!/bin/bash
# how the game stands: faults, stock, the spider (folder $1)
cd "$(dirname "$0")/.."; F="--sim --folder ${1:-.game/main}"
python -m fk alerts $F 2>&1 | cut -c1-330; python -m fk stock $F 2>&1 | tail -n +3 | awk '{n=$1; s=""; t=0; for(i=2;i<=NF;i++) if ($i ~ /^[0-9]+$/) t+=$i; printf "%s %d | ", n, t} END{print ""}'; python -m fk game $F --file challenge/lua/spi.lua
python -m fk game $F 'local f=game.forces.player local o={} for _,t in pairs(f.technologies) do if t.researched then o[#o+1]=t.name end end rcon.print(#o.." techs; now "..(f.current_research and f.current_research.name.." "..math.floor(f.research_progress*100).."%" or "none").." queue "..#f.research_queue)'
