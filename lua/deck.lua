-- the ship's front: # floor, + floor ghost, . space, letter = entity's first. ARGS SURFACE x0,y0,x1,y1
local s = game.surfaces[ARGS.words[1]] local a, b, c, d = ARGS.words[2]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)")
for y = b, d do local r = "" for x = a, c do local t = s.get_tile(tonumber(x), y) local ch = t.name == "empty-space" and "." or "#" if #s.find_entities_filtered{type = "tile-ghost", position = {x + .5, y + .5}} > 0 then ch = "+" end
 local e = s.find_entities_filtered{position = {x + .5, y + .5}, force = "player"}[1] if e and e.type ~= "tile-ghost" and e.type ~= "asteroid" then ch = e.type == "entity-ghost" and "?" or e.name:sub(1, 1) end r = r .. ch end rcon.print(string.format("%4d ", y) .. r) end
for _, e in pairs(s.find_entities_filtered{type = "asteroid-collector"}) do rcon.print(e.position.x .. "," .. e.position.y .. " d" .. e.direction .. " status " .. e.status) end
