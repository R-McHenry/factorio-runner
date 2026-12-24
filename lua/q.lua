local s, f = game.surfaces.fulgora, game.forces.player
rcon.print('recycling ' .. tostring(f.technologies.recycling.researched))
local n = {} for _, e in pairs(s.find_entities_filtered{type={'simple-entity','lightning-attractor'}, to_be_deconstructed=true}) do n[e.name] = (n[e.name] or 0) + 1 end rcon.print(serpent.line(n))
local p = s.find_entity('roboport', {-44,-87}) rcon.print('port energy ' .. p.energy/1e6 .. ' charging ' .. p.logistic_cell.charging_robot_count .. ' wait ' .. p.logistic_cell.to_charge_robot_count)
for _, g in pairs(s.find_entities_filtered{name='entity-ghost'}) do rcon.print(g.ghost_name .. ' ' .. g.position.x .. ',' .. g.position.y) end
local r = {} for _, e in pairs(s.find_entities_filtered{type={'construction-robot','logistic-robot'}}) do r[#r+1] = string.format('%s %d,%d %.2f', e.name:sub(1,1), e.position.x, e.position.y, e.energy/1e6) if #r > 12 then break end end rcon.print(table.concat(r, ' | '))
