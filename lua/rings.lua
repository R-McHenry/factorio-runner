-- what each ring's counting tile reads, and what every kind of machine is doing. ARGS x,y=name ...
local s = game.surfaces.nauvis
for _, w in ipairs(ARGS.words) do
  local x, y, n = w:match("(-?%d+),(-?%d+),(%S+)")
  local e = s.find_entities_filtered{area = {{tonumber(x), tonumber(y)}, {tonumber(x) + 1, tonumber(y) + 1}}, type = "transport-belt"}[1]
  if e then
    -- follow the belt round, both lanes
    local t, sum, c, b, seen = {}, 0, {}, e, {}
    while b and not seen[b.unit_number] do seen[b.unit_number] = true
      for i = 1, 2 do for _, q in pairs(b.get_transport_line(i).get_contents()) do c[q.name] = (c[q.name] or 0) + q.count end end
      b = b.belt_neighbours.outputs[1] end
    for k, v in pairs(c) do t[#t + 1] = k .. " " .. v sum = sum + v end
    table.sort(t) rcon.print(n .. " [" .. sum .. "]: " .. table.concat(t, ", "))
  else rcon.print(n .. ": no belt there") end
end
local names = {} for k, v in pairs(defines.entity_status) do names[v] = k end
local by = {}
for _, e in pairs(s.find_entities_filtered{force = "player", type = {"assembling-machine", "furnace", "lab", "mining-drill"}}) do
  local r = e.type == "assembling-machine" and e.get_recipe() and e.get_recipe().name or e.type == "furnace" and (e.get_recipe() and e.get_recipe().name or e.previous_recipe and e.previous_recipe.name.name or "furnace?") or e.type == "mining-drill" and e.mining_target and e.mining_target.name or e.name
  local side = e.position.x < -45 and "blue" or e.position.x < -8 and (e.position.y > 81 and "blue" or "core") or "east"
  local k = side .. " " .. r by[k] = by[k] or {} local st = names[e.status] or "?" by[k][st] = (by[k][st] or 0) + 1
end
local out = {} for k, v in pairs(by) do local t = {} for a, b in pairs(v) do t[#t + 1] = a .. " " .. b end table.sort(t) out[#out + 1] = k .. ": " .. table.concat(t, ", ") end
table.sort(out) rcon.print(table.concat(out, "\n"))
