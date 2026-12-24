-- all that stands on Vulcanus by name, the ghosts, the spider and what it holds
local s=game.surfaces.vulcanus local a,g={}, {}
for _,e in pairs(s.find_entities_filtered{force="player"}) do if e.type=="entity-ghost" then g[e.ghost_name]=(g[e.ghost_name] or 0)+1 else a[e.name]=(a[e.name] or 0)+1 end end
rcon.print(serpent.line(a).."\nGHOSTS "..serpent.line(g))
for _,e in pairs(s.find_entities_filtered{name="spidertron"}) do local t={} for _,c in pairs(e.get_inventory(defines.inventory.spider_trunk).get_contents()) do t[#t+1]=c.name.."="..c.count end rcon.print("spider "..serpent.line(e.position).." "..table.concat(t," ")) local n=e.logistic_network rcon.print("robots "..(n and (n.available_construction_robots.." of "..n.all_construction_robots) or "no net")) for _,q in pairs(e.grid.equipment) do rcon.print(q.name.." "..math.floor(q.energy/1000).."kJ") end end
