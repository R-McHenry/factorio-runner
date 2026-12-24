for _,p in pairs(game.forces.player.platforms) do local s=p.surface local h=p.hub if ARGS.kv.fill then h.insert{name="iron-plate",count=tonumber(ARGS.kv.fill)} end
local S={} for k,v in pairs(defines.entity_status) do S[v]=k end
for _,e in pairs(s.find_entities_filtered{name={"assembling-machine-2","assembling-machine-1"}}) do local r=e.get_recipe() rcon.print(e.name.." "..(r and r.name or "-").." "..e.position.x..","..e.position.y.." "..S[e.status].." energy "..math.floor(100*e.energy/e.electric_buffer_size).."% done "..e.products_finished) end
for _,e in pairs(s.find_entities_filtered{type="inserter",area={{-7,-7},{-3,7}}}) do rcon.print(e.name.." "..e.position.x..","..e.position.y.." dir "..e.direction.." "..S[e.status].." energy "..math.floor(100*e.energy/math.max(1,e.electric_buffer_size)).."%") end
rcon.print("panels "..s.count_entities_filtered{name="solar-panel"}.." plates "..h.get_item_count("iron-plate").." mags "..h.get_item_count("firearm-magazine")) end
