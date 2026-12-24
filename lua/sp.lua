local s=game.surfaces.nauvis
for _,e in pairs(s.find_entities_filtered{name={'spidertron'}}) do local t={} for _,i in pairs(e.get_inventory(defines.inventory.spider_trunk).get_contents()) do t[#t+1]=i.name..' '..i.count end local o={} for _,v in pairs(e.autopilot_destinations or {}) do o[#o+1]=math.floor(v.x)..','..math.floor(v.y) end
rcon.print(math.floor(e.position.x)..','..math.floor(e.position.y)..' speed '..e.speed..' dest '..table.concat(o,' ')..' trunk '..table.concat(t,', ')..' E '..tostring(e.energy)..' health '..e.health) local n=e.logistic_cell and e.logistic_cell.logistic_network if n then rcon.print('own robots '..n.available_construction_robots..'/'..n.all_construction_robots) end end
rcon.print(serpent.line(storage.crawl or storage))
