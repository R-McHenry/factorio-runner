-- each ring lane by lane. ARGS x,y=name
local s = game.surfaces.nauvis
for _, w in ipairs(ARGS.words) do local x, y, n = w:match("(-?%d+),(-?%d+),(%S+)")
  local e = s.find_entities_filtered{area = {{tonumber(x), tonumber(y)}, {tonumber(x) + 1, tonumber(y) + 1}}, type = "transport-belt"}[1]
  if e then for i = 1, 2 do local b, seen, c, sum, len = e, {}, {}, 0, 0
    while b and not seen[b.unit_number] do seen[b.unit_number] = true len = len + 1
      for _, q in pairs(b.get_transport_line(i).get_contents()) do c[q.name] = (c[q.name] or 0) + q.count sum = sum + q.count end b = b.belt_neighbours.outputs[1] end
    local t = {} for k, v in pairs(c) do t[#t + 1] = {k, v} end table.sort(t, function(a, b) return a[2] > b[2] end) for k, v in pairs(t) do t[k] = v[1] .. " " .. v[2] end
    rcon.print(string.format("%s lane %d: %d of %d: %s", n, i, sum, len * 4, table.concat(t, ", "))) end end end
