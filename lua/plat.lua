-- reading only: the platforms, their holds, what still waits as a ghost; the silo's state
for _, p in pairs(game.forces.player.platforms) do local h = p.hub local t = {}
  if h and h.valid then for _, i in pairs(h.get_inventory(defines.inventory.hub_main).get_contents()) do t[#t+1] = i.name .. ' ' .. i.count end end
  local g = {} if p.surface then for _, e in pairs(p.surface.find_entities_filtered{type = {'entity-ghost', 'tile-ghost'}}) do g[e.ghost_name] = (g[e.ghost_name] or 0) + 1 end end
  local gs = {} for k, v in pairs(g) do gs[#gs+1] = k .. ' ' .. v end
  rcon.print(p.name .. ' hub ' .. tostring(h and h.valid) .. ' holds: ' .. table.concat(t, ', ') .. ' | ghosts: ' .. table.concat(gs, ', ')) end
for _, s in pairs(game.surfaces.vulcanus.find_entities_filtered{name = 'rocket-silo'}) do rcon.print('silo status ' .. s.rocket_silo_status .. ' parts ' .. s.rocket_parts .. ' launched ' .. s.force.rockets_launched) end
