-- the plant: what it gives, what it could; the reactor's heat; fuel left; and the pollution and enemies near what stands
local s, f = game.surfaces.nauvis, game.forces.player
local g, cap = 0, 0 for _, e in pairs(s.find_entities_filtered{type = 'generator', force = 'player'}) do g = g + e.energy_generated_last_tick * 60 / 1e6 cap = cap + 5.82 end
local r = s.find_entities_filtered{name = 'nuclear-reactor'}[1]
rcon.print(string.format('power %.1f of %.1f MW, reactor %.0f, evolution %.3f, pollution %.0f', g, cap, r and r.temperature or 0, game.forces.enemy.get_evolution_factor(s), s.get_total_pollution()))
local k = {} for _, e in pairs(s.find_entities_filtered{force = 'enemy', type = 'unit-spawner'}) do local p = s.get_pollution(e.position) k[#k + 1] = {math.floor(e.position.x) .. ',' .. math.floor(e.position.y), p} end
table.sort(k, function(a, b) return a[2] > b[2] end) rcon.print('spawners ' .. #k .. ' most polluted ' .. (k[1] and k[1][1] .. ' ' .. k[1][2] or '-'))
rcon.print('flow: ' .. (function() local st = s.find_entities_filtered{type = 'electric-pole', limit = 1}[1].electric_network_statistics local o = {} for n in pairs(st.input_counts) do o[#o + 1] = {n, st.get_flow_count{name = n, category = 'input', precision_index = defines.flow_precision_index.one_minute} * 60 / 1e6} end table.sort(o, function(a, b) return a[2] > b[2] end) local t = {} for i = 1, math.min(8, #o) do t[i] = o[i][1] .. ' ' .. string.format('%.2f', o[i][2]) end return table.concat(t, ', ') end)())
