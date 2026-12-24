-- machines with fluids: status and what each box holds. ARGS x
local names = {} for k, v in pairs(defines.entity_status) do names[v] = k end
local s = game.surfaces[ARGS.kv.surface or "nauvis"]
for _, e in pairs(s.find_entities_filtered{force = "player", name = {"oil-refinery", "chemical-plant", "pumpjack", "offshore-pump", "assembling-machine-2", "electromagnetic-plant", "boiler", "steam-engine"}}) do
  local fc = e.get_fluid_contents() do local t = {} for k, v in pairs(fc) do t[#t + 1] = k .. " " .. math.floor(v) end
    rcon.print(e.name .. " " .. math.floor(e.position.x) .. "," .. math.floor(e.position.y) .. " " .. (e.type == "assembling-machine" and e.get_recipe() and e.get_recipe().name or "") .. " " .. (names[e.status] or "?") .. ": " .. table.concat(t, " | ")) end end
