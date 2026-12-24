-- how the raft stands: hub, ghosts, machines, power
for _,p in pairs(game.forces.player.platforms) do local s=p.surface local o={p.name.." "..(p.hub and "hub" or "no hub").." "..math.floor(game.tick/3600).."m"}
 if p.hub then local t={} for _,c in pairs(p.hub.get_inventory(defines.inventory.hub_main).get_contents()) do t[#t+1]=c.name.."="..c.count end o[#o+1]=table.concat(t," ") end
 local g={} for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do g[e.ghost_name]=(g[e.ghost_name] or 0)+1 end o[#o+1]="ghosts "..serpent.line(g)
 local names={} for k,v in pairs(defines.entity_status) do names[v]=k end
 for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","asteroid-collector","solar-panel"}}) do if e.type~="solar-panel" then o[#o+1]=e.name.." "..math.floor(e.position.x)..","..math.floor(e.position.y).." "..(names[e.status] or "?") end end
 local st=game.forces.player.get_item_production_statistics(s) o[#o+1]="white made "..st.get_input_count("space-science-pack")
 rcon.print(table.concat(o,"\n")) end
