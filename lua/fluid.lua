-- machines with fluids: status and what each box holds. ARGS x
local names = {} for k, v in pairs(defines.entity_status) do names[v] = k end
local s = game.surfaces[ARGS.kv.surface or "nauvis"]
for _, e in pairs(s.find_entities_filtered{force = "player", name = {"oil-refinery", "chemical-plant", "pumpjack", "offshore-pump", "assembling-machine-2", "electromagnetic-plant", "boiler", "steam-engine"}}) do
  if #e.fluidbox > 0 then local t = {} for i = 1, #e.fluidbox do local f = e.fluidbox[i] t[#t + 1] = f and (f.name .. " " .. math.floor(f.amount)) or "-" end
    rcon.print(e.name .. " " .. math.floor(e.position.x) .. "," .. math.floor(e.position.y) .. " " .. (e.type == "assembling-machine" and e.get_recipe() and e.get_recipe().name or "") .. " " .. (names[e.status] or "?") .. ": " .. table.concat(t, " | ")) end end
