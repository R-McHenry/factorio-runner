-- where an offshore pump may stand. ARGS SURFACE x0,y0,x1,y1
local s = game.surfaces[ARGS.words[1]] local a, b, c, d = ARGS.words[2]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)")
for k, dir in pairs{N = 0, E = 4, S = 8, W = 12} do local o = {} for y = b, d do for x = a, c do if s.can_place_entity{name = "offshore-pump", position = {x + .5, y + .5}, direction = dir, force = "player", build_check_type = defines.build_check_type.manual} then o[#o + 1] = x .. "," .. y end end end rcon.print(k .. " " .. table.concat(o, " ")) end
