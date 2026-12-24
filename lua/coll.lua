-- collectors: status by name, floor under and before each, what they hold. ARGS x
local n = {} for k, v in pairs(defines.entity_status) do n[v] = k end
for _, p in pairs(game.forces.player.platforms) do local s = p.surface for _, e in pairs(s.find_entities_filtered{type = "asteroid-collector"}) do local r = {} local P = e.position
 for y = -4, 2 do local l = "" for x = -2, 2 do local t = s.get_tile(math.floor(P.x + x), math.floor(P.y + y)) l = l .. (t.name == "empty-space" and "." or "#") end r[#r + 1] = l end
 local g = {} for _, t in pairs(s.find_entities_filtered{type = "tile-ghost", area = {{P.x - 3, P.y - 5}, {P.x + 3, P.y + 3}}}) do g[#g + 1] = math.floor(t.position.x) .. "," .. math.floor(t.position.y) end
 rcon.print(p.name .. " " .. P.x .. "," .. P.y .. " d" .. e.direction .. " " .. n[e.status] .. " " .. table.concat(r, " ") .. " ghosts " .. table.concat(g, " ")) end end
