local s=game.surfaces[1] local o={}
for _,r in pairs(s.find_entities_filtered{name="nuclear-reactor"}) do o[#o+1]=string.format("reactor %d,%d fuel %d burning %d temp %d",r.position.x,r.position.y,r.get_fuel_inventory().get_item_count(),r.burner.remaining_burning_fuel/1e6,r.temperature) end
local t=0 for _,e in pairs(s.find_entities_filtered{type={"container","logistic-container","inserter","transport-belt","assembling-machine"}}) do local n=e.get_item_count("uranium-fuel-cell") if n>0 then o[#o+1]=e.name.." "..e.position.x..","..e.position.y.." "..n end end
rcon.print(table.concat(o,"\n"))
