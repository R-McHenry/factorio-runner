#!/bin/bash
# sunloop.sh FROM TO: solar tiles laid one after another, each when the robots hold what it takes
cd /home/runner/factorio-toolkit; export PYTHONPATH=$PWD FK_PACK=base-game
cat > /tmp/stock.lua <<'L'
local c={} for _,l in pairs(game.forces.player.logistic_networks) do for _,n in pairs(l) do for _,i in pairs{"solar-panel","accumulator","substation"} do c[i]=(c[i] or 0)+n.get_item_count(i) end end end
for _,g in pairs(game.surfaces.nauvis.find_entities_filtered{type="entity-ghost"}) do if c[g.ghost_name] then c[g.ghost_name]=c[g.ghost_name]-1 end end
rcon.print((c["solar-panel"]>=24 and c["accumulator"]>=26 and c["substation"]>=1) and "GO" or "WAIT "..c["solar-panel"].." "..c["accumulator"].." "..c["substation"])
L
k=$1; while [ $k -le $2 ]; do if python -m fk game --file /tmp/stock.lua --sim --folder .game/main | grep -q GO; then challenge/lay.sh sun$k; echo "sun$k $(date -u +%T)"; k=$((k+1)); sleep 10; else sleep 20; fi; done
