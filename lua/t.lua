local s = game.surfaces.nauvis local x, y = -57, 95
local e = s.find_entities_filtered{area = {{-57, 21}, {-56, 22}}, type = "transport-belt"}[1] local b, seen = e, {} local r = {}
while b and not seen[b.unit_number] do seen[b.unit_number] = true for _, q in pairs(b.get_transport_line(2).get_contents()) do if q.name == "iron-plate" then r[#r + 1] = math.floor(b.position.x) .. "," .. math.floor(b.position.y) .. "x" .. q.count end end b = b.belt_neighbours.outputs[1] end
rcon.print(game.tick .. " " .. table.concat(r, " "))
