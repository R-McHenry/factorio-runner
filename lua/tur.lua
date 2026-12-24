-- the turrets that stand, their ammunition, and the roboports
local s = game.surfaces.nauvis local o = {}
for _, t in pairs(s.find_entities_filtered{name = "gun-turret", force = "player"}) do o[#o + 1] = math.floor(t.position.x) .. "," .. math.floor(t.position.y) .. ":" .. t.get_inventory(defines.inventory.turret_ammo).get_item_count() end
rcon.print("turrets " .. #o .. " " .. table.concat(o, " "))
o = {} for _, t in pairs(s.find_entities_filtered{name = "roboport", force = "player"}) do o[#o + 1] = math.floor(t.position.x) .. "," .. math.floor(t.position.y) end
rcon.print("ports " .. table.concat(o, " "))
