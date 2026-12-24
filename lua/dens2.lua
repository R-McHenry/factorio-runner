local s = game.surfaces.nauvis local x, y = ARGS.words[#ARGS.words]:match("(-?%d+),(-?%d+)")
local e = s.find_entities_filtered{area = {{tonumber(x), tonumber(y)}, {tonumber(x) + 1, tonumber(y) + 1}}, type = "transport-belt"}[1]
local b, t = e, {} for i = 1, 60 do local l = b.get_transport_line(2) local d = l.get_detailed_contents() local q = {} for _, v in pairs(d) do q[#q + 1] = string.format("%.2f", v.position) end t[#t + 1] = math.floor(b.position.x) .. "," .. math.floor(b.position.y) .. " " .. b.name:sub(1, 5) .. " " .. table.concat(q, " ") b = b.belt_neighbours.outputs[1] end
rcon.print(game.tick .. "\n" .. table.concat(t, "\n"))
