-- the kit's spidertron walks: ARGS x X,Y X,Y ... ("here" alone: where it is)
local v = game.surfaces.nauvis.find_entities_filtered{type = "spider-vehicle"}[1]
if not v then return rcon.print("no spider") end
if ARGS.words[2] ~= "here" then v.autopilot_destination = nil for i = 2, #ARGS.words do local a, b = ARGS.words[i]:match("(-?%d+),(-?%d+)") v.add_autopilot_destination{tonumber(a), tonumber(b)} end end
rcon.print("spider at " .. math.floor(v.position.x) .. "," .. math.floor(v.position.y) .. " health " .. v.health .. " stops left " .. #v.autopilot_destinations .. " trunk " .. serpent.line(v.get_inventory(defines.inventory.spider_trunk).get_contents()):sub(1, 400) .. " ammo " .. serpent.line(v.get_inventory(defines.inventory.spider_ammo).get_contents()))
