-- every spider: where, what it carries, robots, health
for _, s in pairs(game.surfaces) do for _, e in pairs(s.find_entities_filtered{name = "spidertron"}) do local t = {} for _, i in pairs(e.get_inventory(defines.inventory.spider_trunk).get_contents()) do t[#t+1] = i.name .. "=" .. i.count end
rcon.print(s.name .. " " .. math.floor(e.position.x) .. "," .. math.floor(e.position.y) .. " to " .. serpent.line(e.autopilot_destinations) .. " " .. table.concat(t, " ")) end end
