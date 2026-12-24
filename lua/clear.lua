-- TEST BENCH ONLY: rocks and ruins of a surface area gone. ARGS SURFACE x0,y0,x1,y1
local a, b, c, d = ARGS.words[2]:match("(-?%d+),(-?%d+),(-?%d+),(-?%d+)") local n = 0
for _, e in pairs(game.surfaces[ARGS.words[1]].find_entities_filtered{type = {"simple-entity", "tree", "cliff"}, area = {{tonumber(a), tonumber(b)}, {tonumber(c), tonumber(d)}}}) do if e.type ~= "cliff" then e.destroy() n = n + 1 end end
rcon.print("cleared " .. n)
