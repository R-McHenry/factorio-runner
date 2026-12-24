-- ghosts by name with places: ARGS [surface]
local by = {}
for _, g in pairs(game.surfaces.nauvis.find_entities_filtered{type = "entity-ghost"}) do by[g.ghost_name] = by[g.ghost_name] or {} table.insert(by[g.ghost_name], math.floor(g.position.x) .. "," .. math.floor(g.position.y)) end
for n, l in pairs(by) do rcon.print(n .. ": " .. table.concat(l, " ")) end
rcon.print("tick " .. game.tick / 216000)
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{force = "enemy", area = {{-150, -300}, {150, 200}}}) do if e.type ~= "unit" then rcon.print(e.name .. " " .. e.position.x .. "," .. e.position.y) end end
rcon.print("units " .. game.surfaces.nauvis.count_entities_filtered{force = "enemy", type = "unit", area = {{-200, -300}, {200, 200}}})
