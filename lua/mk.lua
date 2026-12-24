-- machines of a recipe: status, what they hold. ARGS x RECIPE...
local n = {} for k, v in pairs(defines.entity_status) do n[v] = k end
for _, s in pairs(game.surfaces) do for _, e in pairs(s.find_entities_filtered{type = "assembling-machine", force = "player"}) do local r = e.get_recipe() for i = 2, #ARGS.words do if r and r.name == ARGS.words[i] then rcon.print(s.name .. " " .. r.name .. " " .. e.name .. " " .. e.position.x .. "," .. e.position.y .. " " .. n[e.status] .. " made " .. e.products_finished .. " in " .. serpent.line(e.get_inventory(2) and e.get_inventory(2).get_contents() or {}):gsub("quality = \"normal\"", "")) end end end end
rcon.print("piercing known " .. tostring(game.forces.player.recipes["piercing-rounds-magazine"].enabled))
