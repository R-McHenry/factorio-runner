-- the fluid segment of each entity in a box. ARGS x0,y0,x1,y1
local s = game.surfaces.nauvis local a, b, c, d = ARGS.words[1]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local g = {}
for _, e in pairs(s.find_entities_filtered{area = {{a, b}, {c, d}}, force = "player", type = {"pipe", "pipe-to-ground", "mining-drill", "assembling-machine", "pump"}}) do for i = 1, e.fluids_count do local id = tostring(e.get_fluid_segment_id(i)) g[id] = g[id] or {} table.insert(g[id], e.name:sub(1, 8) .. "@" .. math.floor(e.position.x) .. "," .. math.floor(e.position.y)) end end
for id, l in pairs(g) do rcon.print(id .. ": " .. #l .. " " .. table.concat(l, " "):sub(1, 700)) end
