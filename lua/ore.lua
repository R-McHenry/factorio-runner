-- ore fields: kind, amount, box, drills on it. No ARGS
local s = game.surfaces.nauvis local cells = {}
for _, e in pairs(s.find_entities_filtered{type = "resource"}) do local k = e.name .. " " .. math.floor(e.position.x / 32) .. "," .. math.floor(e.position.y / 32) cells[k] = cells[k] or {e.name, math.floor(e.position.x / 32), math.floor(e.position.y / 32), 0, 0, 1e9, -1e9, 1e9, -1e9} local c = cells[k] c[4] = c[4] + e.amount c[5] = c[5] + 1 c[6] = math.min(c[6], e.position.x) c[7] = math.max(c[7], e.position.x) c[8] = math.min(c[8], e.position.y) c[9] = math.max(c[9], e.position.y) end
local done = {}
for k, c in pairs(cells) do if not done[k] then local st, t = {k}, {c[1], 0, 0, 1e9, -1e9, 1e9, -1e9} done[k] = true
  while #st > 0 do local q = cells[table.remove(st)] t[2] = t[2] + q[4] t[3] = t[3] + q[5] t[4] = math.min(t[4], q[6]) t[5] = math.max(t[5], q[7]) t[6] = math.min(t[6], q[8]) t[7] = math.max(t[7], q[9])
    for a = -1, 1 do for b = -1, 1 do local n = q[1] .. " " .. q[2] + a .. "," .. q[3] + b if cells[n] and not done[n] then done[n] = true st[#st + 1] = n end end end end
  local d = s.count_entities_filtered{type = "mining-drill", area = {{t[4], t[6]}, {t[5], t[7]}}}
  rcon.print(string.format("%s %.0fk on %d cells x %d..%d y %d..%d drills %d", t[1], t[2] / 1000, t[3], t[4], t[5], t[6], t[7], d)) end end
