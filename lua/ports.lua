-- every roboport: where, power, its network's size
local N={} for k,v in pairs(defines.entity_status) do N[v]=k end local o={}
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name={"roboport","entity-ghost"},force="player"}) do if e.name=="roboport" then local w=e.logistic_network o[#o+1]=math.floor(e.position.x)..","..math.floor(e.position.y).." "..N[e.status].." e "..math.floor(e.energy/1e6).."MJ net "..(w and (#w.cells.." cells con "..w.all_construction_robots) or "none") elseif e.ghost_name=="roboport" then o[#o+1]="ghost "..math.floor(e.position.x)..","..math.floor(e.position.y) end end
rcon.print(table.concat(o,"; "))
