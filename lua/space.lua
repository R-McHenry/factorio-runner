-- what every platform has, asks for and lacks; and what the silos do
local f = game.forces.player
for _, p in pairs(f.platforms) do
  local s = p.surface local o = {p.name .. ' ' .. (s and s.name or 'no surface') .. ' at ' .. (p.space_location and p.space_location.name or '-')}
  if p.hub and p.hub.valid then local c = {} for _, i in pairs(p.hub.get_inventory(defines.inventory.hub_main).get_contents()) do c[#c + 1] = i.name .. ' ' .. i.count end o[#o + 1] = 'hold ' .. table.concat(c, ', ')
    local g = {} for _, e in pairs(s.find_entities_filtered{type = {'entity-ghost', 'tile-ghost'}}) do g[e.ghost_name] = (g[e.ghost_name] or 0) + 1 end o[#o + 1] = 'ghosts ' .. serpent.line(g)
    local names = {} for k, v in pairs(defines.entity_status) do names[v] = k end
    local st = {} for _, e in pairs(s.find_entities_filtered{type = {'assembling-machine', 'furnace', 'asteroid-collector'}}) do local k = e.name .. ':' .. (names[e.status] or '?') st[k] = (st[k] or 0) + 1 end o[#o + 1] = serpent.line(st)
  end
  rcon.print(table.concat(o, '\n'))
end
local names = {} for k, v in pairs(defines.entity_status) do names[v] = k end
local rs = {} for k, v in pairs(defines.rocket_silo_status) do rs[v] = k end
for _, e in pairs(game.surfaces.nauvis.find_entities_filtered{type = 'rocket-silo', force = f}) do rcon.print('silo ' .. (names[e.status] or '?') .. ' ' .. (rs[e.rocket_silo_status] or '?') .. ' parts ' .. e.rocket_parts) end
