-- density of a ring lane by lane, ten tiles a figure, from x,y on. ARGS x,y
local s = game.surfaces.nauvis local x, y = ARGS.words[#ARGS.words]:match("(-?%d+),(-?%d+)")
local e = s.find_entities_filtered{area = {{tonumber(x), tonumber(y)}, {tonumber(x) + 1, tonumber(y) + 1}}, type = "transport-belt"}[1]
for i = 1, 2 do local b, seen, n, t, at = e, {}, 0, {}, 0 while b and not seen[b.unit_number] do seen[b.unit_number] = true n = n + #b.get_transport_line(i) at = at + 1 if at % 10 == 0 then t[#t + 1] = n .. (at % 50 == 0 and "|" .. math.floor(b.position.x) .. "," .. math.floor(b.position.y) .. "|" or "") n = 0 end b = b.belt_neighbours.outputs[1] end
rcon.print("tick " .. game.tick .. " lane " .. i .. ": " .. table.concat(t, " ")) end
local a = e.get_transport_line(2).get_detailed_contents() local o = {} for _, q in pairs(a) do o[#o + 1] = q.stack.name .. string.format("@%.2f", q.position) end rcon.print(table.concat(o, " "))
