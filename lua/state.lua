-- reading: stock of the network, power, research, machines by status. No change.
local s, f = game.surfaces.fulgora, game.forces.player
local st = {} for k, v in pairs(defines.entity_status) do st[v] = k end
local z = {} for _, e in pairs(s.find_entities_filtered{force = f, type = {'assembling-machine','furnace','mining-drill','lab','generator','rocket-silo','boiler','reactor','pump','offshore-pump'}}) do
  local r = (e.type == 'assembling-machine' or e.type == 'furnace' or e.type == 'rocket-silo') and e.get_recipe() local k = e.name .. (r and '[' .. r.name .. ']' or '') .. ' ' .. (st[e.status] or '?') z[k] = (z[k] or 0) + 1 end
local o = {} for k, v in pairs(z) do o[#o+1] = v .. ' ' .. k end table.sort(o) 
rcon.print(string.format('t=%.1f min  day=%.2f', game.tick / 3600, s.daytime)) rcon.print(table.concat(o, '\n'))
local g = {} for _, e in pairs(s.find_entities_filtered{name = 'entity-ghost'}) do g[e.ghost_name] = (g[e.ghost_name] or 0) + 1 end
local n = f.find_logistic_network_by_position({-44, -87}, s)
if n then local c = {} for _, i in pairs(n.get_contents()) do c[#c+1] = i.name .. ' ' .. i.count .. ((i.quality and i.quality ~= 'normal') and i.quality or '') end table.sort(c) rcon.print('STOCK ' .. table.concat(c, ', '))
 rcon.print('robots build ' .. n.available_construction_robots .. '/' .. n.all_construction_robots .. ' carry ' .. n.available_logistic_robots .. '/' .. n.all_logistic_robots) end
rcon.print('GHOSTS ' .. serpent.line(g))
local ac, cap = 0, 0 for _, e in pairs(s.find_entities_filtered{type = 'accumulator', force = f}) do ac = ac + e.energy cap = cap + e.electric_buffer_size end
rcon.print(string.format('accumulators %.0f of %.0f MJ', ac / 1e6, cap / 1e6))
local p = s.find_entities_filtered{type = 'electric-pole', force = f, position = {-46.5, -89.5}, radius = 3}[1]
if p then local q = p.electric_network_statistics local function t(c) local r = {} for k in pairs(c == 'input' and q.input_counts or q.output_counts) do r[#r+1] = string.format('%s %.0f', k, q.get_flow_count{name = k, category = c, precision_index = defines.flow_precision_index.ten_minutes, count = false} * 60 / 1000) end return table.concat(r, ', ') end
 rcon.print('kW used: ' .. t('input')) rcon.print('kW made: ' .. t('output')) end
rcon.print('RESEARCH ' .. (f.current_research and f.current_research.name .. string.format(' %.0f%%', f.research_progress * 100) or 'none') .. ' queue ' .. #f.research_queue)
local q = f.get_item_production_statistics(s) local m = {} for _, k in pairs{'scrap','automation-science-pack','logistic-science-pack','chemical-science-pack','electromagnetic-science-pack','utility-science-pack','production-science-pack','space-science-pack','iron-plate','copper-plate','electronic-circuit','iron-gear-wheel','steel-plate','processing-unit','advanced-circuit','holmium-ore','rocket-part'} do
 local a, b = q.get_flow_count{name = k, category = 'input', precision_index = defines.flow_precision_index.ten_minutes, count = false}, q.get_flow_count{name = k, category = 'output', precision_index = defines.flow_precision_index.ten_minutes, count = false} if a + b > 0 then m[#m+1] = string.format('%s +%.1f -%.1f', k, a, b) end end rcon.print('PER MIN ' .. table.concat(m, ', '))
