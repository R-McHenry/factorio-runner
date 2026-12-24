-- rocks (no cliffs, no trees) within its robots' reach ordered out.  unit=NAME radius=R
for _, s in pairs(game.surfaces) do for _, e in pairs(s.find_entities_filtered{name = "spidertron"}) do if e.entity_label == ARGS.kv.unit then local n = 0
  for _, t in pairs(s.find_entities_filtered{type = "simple-entity", position = e.position, radius = tonumber(ARGS.kv.radius)}) do if t.name:find("rock") and t.order_deconstruction("player") then n = n + 1 end end rcon.print("rocks ordered " .. n) end end end
