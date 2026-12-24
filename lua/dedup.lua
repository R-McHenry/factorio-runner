-- a platform's floor torn by asteroids leaves ghosts, and a paste lays its own beside them; of two alike the hub builds neither. ARGS name=PLATFORM: one ghost a cell is left
for _, p in pairs(game.forces.player.platforms) do if p.name == ARGS.kv.name then local seen, n = {}, 0
  for _, e in pairs(p.surface.find_entities_filtered{type = {'tile-ghost', 'entity-ghost'}}) do local k = e.ghost_name .. e.position.x .. ',' .. e.position.y
    if seen[k] then e.destroy() n = n + 1 else seen[k] = true end end
  rcon.print('double ghosts taken: ' .. n) end end
