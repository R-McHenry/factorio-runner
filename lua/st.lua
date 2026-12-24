-- state of the base: stock, ghosts by kind, machines by recipe and state. words: x0,y0,x1,y1 for detail
local s, f = game.surfaces.nauvis, game.forces.player
local out = {}
local nets = f.logistic_networks['nauvis'] or {}
for i, n in pairs(nets) do
  local t = {} for _, it in pairs(n.get_contents()) do t[#t+1] = {it.name, it.count} end
  table.sort(t, function(a, b) return a[2] > b[2] end)
  local l = {} for _, x in ipairs(t) do l[#l+1] = x[1] .. ' ' .. x[2] end
  out[#out+1] = 'NET ' .. i .. ' ports ' .. #n.cells .. ' cons ' .. n.available_construction_robots .. '/' .. n.all_construction_robots .. ' log ' .. n.available_logistic_robots .. '/' .. n.all_logistic_robots .. ' : ' .. table.concat(l, ', ')
end
local g = {} for _, e in pairs(s.find_entities_filtered{type = 'entity-ghost'}) do g[e.ghost_name] = (g[e.ghost_name] or 0) + 1 end
out[#out+1] = 'GHOSTS ' .. serpent.line(g, {comment = false})
local st = {} for k, v in pairs(defines.entity_status) do st[v] = k end
local m = {}
for _, e in pairs(s.find_entities_filtered{force = f, type = {'assembling-machine', 'furnace', 'mining-drill', 'lab', 'rocket-silo', 'roboport'}}) do
  local r = '' if e.type == 'assembling-machine' or e.type == 'rocket-silo' then local rr = e.get_recipe() r = rr and rr.name or '-' elseif e.type == 'furnace' then local rr = e.get_recipe() or e.previous_recipe r = rr and (rr.name.name or rr.name) or '-' if type(r) ~= 'string' then r = '?' end elseif e.type == 'mining-drill' then r = e.mining_target and e.mining_target.name or 'EMPTY' end
  local k = e.name .. ' [' .. r .. '] ' m[k] = m[k] or {} local z = st[e.status] or '?' m[k][z] = (m[k][z] or 0) + 1
end
for k, v in pairs(m) do local l = {} for a, b in pairs(v) do l[#l+1] = a .. ' ' .. b end out[#out+1] = k .. table.concat(l, ', ') end
local ts = 0 for _, p in pairs(s.find_entities_filtered{type = 'electric-pole', limit = 1}) do local x = p.electric_network_statistics local i, o = 0, 0 for n in pairs(x.output_counts) do o = o + x.get_flow_count{name = n, category = 'output', precision_index = defines.flow_precision_index.one_minute} end for n in pairs(x.input_counts) do i = i + x.get_flow_count{name = n, category = 'input', precision_index = defines.flow_precision_index.one_minute} end out[#out+1] = string.format('POWER made %.2f MW used %.2f MW', o * 60 / 1e6, i * 60 / 1e6) end
local rs = s.find_entities_filtered{name = 'nuclear-reactor'}[1] if rs then out[#out+1] = 'REACTOR ' .. math.floor(rs.temperature) .. ' fuel ' .. rs.get_inventory(defines.inventory.fuel).get_item_count() end
local q = {} for _, t in pairs(f.research_queue) do q[#q+1] = t.name end
out[#out+1] = 'RESEARCH ' .. (f.current_research and f.current_research.name .. string.format(' %.0f%%', f.research_progress * 100) or 'none') .. ' queue ' .. table.concat(q, ',')
local ps = f.get_item_production_statistics(s) local pr = {}
for n, c in pairs(ps.input_counts) do local r = ps.get_flow_count{name = n, category = 'input', precision_index = defines.flow_precision_index.ten_minutes} if r > 0.05 then pr[#pr+1] = {n, r} end end
table.sort(pr, function(a, b) return a[2] > b[2] end) local l = {} for i = 1, math.min(40, #pr) do l[#l+1] = pr[i][1] .. string.format(' %.1f', pr[i][2]) end
out[#out+1] = 'MADE/min (10m) ' .. table.concat(l, ', ')
rcon.print(string.format('t %.2fh\n', game.tick / 216000) .. table.concat(out, '\n'))
local w = ARGS and ARGS.words and ARGS.words[1]
if w then local a, b, c, d = w:match('(-?%d+),(-?%d+),(-?%d+),(-?%d+)')
  for _, e in pairs(s.find_entities_filtered{area = {{tonumber(a), tonumber(b)}, {tonumber(c) + 1, tonumber(d) + 1}}, force = f}) do
    local x = {} for i = 1, e.get_max_inventory_index() do local v = e.get_inventory(i) if v then for _, it in pairs(v.get_contents()) do x[#x+1] = i .. ':' .. it.name .. '=' .. it.count end end end
    if e.type == 'inserter' and e.held_stack.valid_for_read then x[#x+1] = 'holds ' .. e.held_stack.name end
    if e.type ~= 'electric-pole' then rcon.print(e.name .. ' ' .. math.floor(e.position.x) .. ',' .. math.floor(e.position.y) .. ' ' .. (st[e.status] or '') .. ' ' .. table.concat(x, ' ')) end end end
