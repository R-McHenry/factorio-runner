-- every robot net: ports, robots idle and all, and what it stocks of the words given. ARGS x ITEM...
for _, n in pairs(game.forces.player.logistic_networks.nauvis or {}) do local o = {} for i = 2, #ARGS.words do o[#o + 1] = ARGS.words[i] .. " " .. n.get_item_count(ARGS.words[i]) end
 local c = n.cells[1] and n.cells[1].owner.position or {x = 0, y = 0}
 rcon.print("ports " .. #n.cells .. " at " .. c.x .. "," .. c.y .. " build " .. n.available_construction_robots .. "/" .. n.all_construction_robots .. " carry " .. n.available_logistic_robots .. "/" .. n.all_logistic_robots .. " | " .. table.concat(o, ", ")) end
local s = game.surfaces.nauvis for _, e in pairs(s.find_entities_filtered{name = "roboport"}) do if e.energy < 2e7 then rcon.print("low port " .. e.position.x .. "," .. e.position.y .. " " .. math.floor(e.energy / 1e6) .. " MJ") end end
