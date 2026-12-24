-- what a platform's hub asks the ground for. ARGS: hub=NAME ITEM=COUNT[:LEAST] ... (LEAST: the fewest a rocket may bring at once); the list replaces the one before
local kv, e = ARGS.kv, nil
for _, p in pairs(game.forces.player.platforms) do if p.name == kv.hub then e = p.hub end end
if not e then rcon.print('no hub of ' .. tostring(kv.hub)) return end
local pt, sec = e.get_logistic_sections(), nil
for _, s in pairs(pt.sections) do if s.is_manual and s.group == 'needs' then sec = s end end
sec = sec or pt.add_section('needs')
for i = sec.filters_count, 1, -1 do sec.clear_slot(i) end
local i = 0
for item, v in pairs(kv) do if item ~= 'hub' then
  local n, l = v:match('^(%d+):?(%d*)$') i = i + 1
  sec.set_slot(i, {value = {type = 'item', name = item, quality = 'normal', comparator = '='}, min = tonumber(n), import_from = 'vulcanus', minimum_delivery_count = tonumber(l) or tonumber(n)})
end end
rcon.print(kv.hub .. ' asks for ' .. i .. ' items')
