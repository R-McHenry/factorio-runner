-- why a platform stands still: timetable, state, hold, thrusters' fluids, floor holes
for _,p in pairs(game.forces.player.platforms) do local s=p.surface
 rcon.print(p.name.." state "..p.state.." paused "..tostring(p.paused).." "..serpent.line(p.schedule,{comment=false}))
 local o={} for _,c in pairs(p.hub.get_inventory(defines.inventory.hub_main).get_contents()) do o[#o+1]=c.name.."="..c.count end rcon.print(table.concat(o," "))
 for _,t in pairs(s.find_entities_filtered{type="thruster"}) do local f={} for i=1,2 do local b=t.get_fluid(i) f[#f+1]=b and (b.name..":"..math.floor(b.amount)) or "none" end rcon.print("thruster "..t.position.x..","..t.position.y.." "..table.concat(f," ").." status "..t.status) end
 for _,g in pairs(s.find_entities_filtered{type="entity-ghost"}) do rcon.print("ghost "..g.ghost_name.." "..g.position.x..","..g.position.y) end
 rcon.print("tile ghosts "..s.count_entities_filtered{type="tile-ghost"}) end
