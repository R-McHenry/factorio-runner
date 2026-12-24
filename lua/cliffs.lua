-- cells under cliffs, exact: every cell where an assembler-sized check of one tile fails because of a cliff. ARGS SURFACE x0,y0,x1,y1
local s = game.surfaces[ARGS.words[1]] local a, b, c, d = ARGS.words[2]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local o = {}
for y = b, d do for x = a, c do if s.count_entities_filtered{type = "cliff", area = {{x + .05, y + .05}, {x + .95, y + .95}}} > 0 and not s.can_place_entity{name = "stone-wall", position = {x + .5, y + .5}, force = "neutral"} then o[#o + 1] = x .. "," .. y end end end
rcon.print(table.concat(o, " "))
