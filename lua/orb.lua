-- a platform's collectors and white-pack side. ARGS name=PLATFORM
local names = {} for k, v in pairs(defines.entity_status) do names[v] = k end
for _, p in pairs(game.forces.player.platforms) do if p.name == ARGS.kv.name then local s = p.surface
  for _, e in pairs(s.find_entities_filtered{name = "asteroid-collector"}) do local t = {} for i = 1, e.get_max_inventory_index() do local v = e.get_inventory(i) if v then for _, c in pairs(v.get_contents()) do t[#t + 1] = c.name .. " " .. c.count end end end rcon.print("collector " .. e.position.x .. "," .. e.position.y .. " " .. names[e.status] .. ": " .. table.concat(t, ", ")) end
  for _, e in pairs(s.find_entities_filtered{type = "assembling-machine"}) do local r = e.get_recipe() local t = {} for _, q in pairs(r and r.ingredients or {}) do t[#t + 1] = q.name .. " " .. e.get_item_count(q.name) end rcon.print(e.name .. " " .. tostring(r and r.name) .. " " .. names[e.status] .. ": " .. table.concat(t, ", ")) end

  local w = {} for _, e in pairs(s.find_entities_filtered{type = {"item-entity"}}) do w[#w + 1] = e.stack.name end rcon.print("on the floor " .. #w)
  for _, g in pairs(s.find_entities_filtered{type = "tile-ghost"}) do rcon.print("floor missing at " .. g.position.x .. "," .. g.position.y) end end end
local n = 0 for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{type = "cargo-landing-pad"}) do rcon.print("pad: " .. serpent.line(e.get_inventory(defines.inventory.cargo_landing_pad_main).get_contents())) end
