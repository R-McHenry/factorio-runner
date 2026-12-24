-- every platform: where, floor, what its hub holds, what is still missing, machines by state; and the silos
local names = {} for k, v in pairs(defines.entity_status) do names[v] = k end
for _, p in pairs(game.forces.player.platforms) do local s = p.surface if s then
  local g, m, h = {}, {}, {}
  for _, e in pairs(s.find_entities_filtered{type = {"entity-ghost", "tile-ghost"}}) do g[e.ghost_name] = (g[e.ghost_name] or 0) + 1 end
  for _, e in pairs(s.find_entities_filtered{force = "player"}) do if e.type ~= "entity-ghost" and e.type ~= "tile-ghost" and e.type ~= "transport-belt" and e.type ~= "electric-pole" and e.type ~= "inserter" then
    local r = e.type == "assembling-machine" and e.get_recipe() and e.get_recipe().name or e.name local st = names[e.status] or "-" m[r] = m[r] or {} m[r][st] = (m[r][st] or 0) + 1 end end
  if p.hub and p.hub.valid then for _, c in pairs(p.hub.get_inventory(defines.inventory.hub_main).get_contents()) do h[#h + 1] = c.name .. " " .. c.count end end
  rcon.print(p.name .. " (" .. s.name .. ") at " .. tostring(p.space_location and p.space_location.name) .. " floor " .. s.count_tiles_filtered{name = "space-platform-foundation"} .. "\n hub: " .. table.concat(h, ", ") .. "\n ghosts: " .. serpent.line(g) .. "\n machines: " .. serpent.line(m))
  for _, b in pairs(s.find_entities_filtered{type = "transport-belt", limit = 1}) do local e, t, seen, n = b, {}, {}, 0
    while e and not seen[e.unit_number] do seen[e.unit_number] = true for i = 1, 2 do for _, q in pairs(e.get_transport_line(i).get_contents()) do t[q.name] = (t[q.name] or 0) + q.count n = n + q.count end end e = e.belt_neighbours.outputs[1] end rcon.print(" ring " .. n .. ": " .. serpent.line(t)) end
else rcon.print(p.name .. ": waits for its pack") end end
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{name = "rocket-silo"}) do for k, v in pairs(defines.rocket_silo_status) do if v == e.rocket_silo_status then rcon.print("silo " .. k .. " parts " .. e.rocket_parts) end end end
rcon.print("launched " .. game.forces.player.rockets_launched)
for _, pd in pairs(game.surfaces) do local st = game.forces.player.get_item_production_statistics(pd) local n = st.get_input_count("space-science-pack") if n > 0 then rcon.print(pd.name .. " made space-science-pack " .. n) end end
