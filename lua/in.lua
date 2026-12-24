-- what every machine of a recipe holds and lacks. ARGS x recipe ...
for _, w in ipairs(ARGS.words) do for _, sf in pairs(game.surfaces) do for _, e in pairs(sf.find_entities_filtered{force = "player", type = "assembling-machine"}) do local r = e.get_recipe() if r and r.name == w then
  local t = {} for _, q in pairs(r.ingredients) do local n = q.type == "fluid" and e.get_fluid_count(q.name) or e.get_item_count(q.name) t[#t + 1] = q.name .. " " .. math.floor(n) .. "/" .. q.amount end
  rcon.print(w .. " at " .. e.position.x .. "," .. e.position.y .. ": " .. table.concat(t, ", ") .. " made " .. e.products_finished) end end end end
