-- every enemy unit in a box. ARGS x0,y0,x1,y1
local a, b, c, d = ARGS.words[1]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") for _, u in pairs(game.surfaces.nauvis.find_entities_filtered{force = "enemy", type = "unit", area = {{a, b}, {c, d}}}) do rcon.print(u.name .. " " .. math.floor(u.position.x) .. "," .. math.floor(u.position.y) .. " hp " .. math.floor(u.health)) end
