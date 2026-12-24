-- drills that have nothing left to dig, and ore left as a map. ARGS x x0,y0,x1,y1
local s = game.surfaces.nauvis local a, b, c, d = ARGS.words[#ARGS.words]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") a, b, c, d = tonumber(a), tonumber(b), tonumber(c), tonumber(d)
local g = {} for y = b, d do g[y] = {} for x = a, c do g[y][x] = "." end end
for _, e in pairs(s.find_entities_filtered{type = "resource", area = {{a, b}, {c + 1, d + 1}}}) do local x, y = math.floor(e.position.x), math.floor(e.position.y) g[y][x] = e.amount > 400 and "O" or "o" end
for _, e in pairs(s.find_entities_filtered{force = "player", area = {{a, b}, {c + 1, d + 1}}}) do local bb = e.bounding_box local ch = e.type == "mining-drill" and (e.status == defines.entity_status.no_minable_resources and "x" or "D") or e.type == "transport-belt" and "=" or e.type == "electric-pole" and "+" or "#"
  if e.type ~= "construction-robot" and e.type ~= "logistic-robot" then for x = math.floor(bb.left_top.x + .1), math.floor(bb.right_bottom.x - .1) do for y = math.floor(bb.left_top.y + .1), math.floor(bb.right_bottom.y - .1) do if g[y] and g[y][x] then g[y][x] = (ch == "#" and (g[y][x] == "o" or g[y][x] == "O")) and "u" or ch end end end end end
for y = b, d do rcon.print(string.format("%4d ", y) .. table.concat(g[y], "", a, c)) end
