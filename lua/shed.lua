-- fewer consumers on a small plant. ARGS: X Y R keep=N : of the electric drills within R of X,Y all but N are ordered down (robots take them, they go
-- to the store). labs=N: all but N labs are ordered down too.
local s, f = game.surfaces.nauvis, game.forces.player local w = ARGS.words local x, y, r = tonumber(w[1]), tonumber(w[2]), tonumber(w[3])
local n, keep = 0, tonumber(ARGS.kv.keep or 24)
local d = s.find_entities_filtered{name = 'electric-mining-drill', position = {x, y}, radius = r, force = f}
table.sort(d, function(a, b) return a.position.x < b.position.x end)
for i, e in pairs(d) do if i > keep then e.order_deconstruction(f) n = n + 1 end end
local l = 0 if ARGS.kv.labs then for i, e in pairs(s.find_entities_filtered{name = 'lab', force = f}) do if i > tonumber(ARGS.kv.labs) then e.order_deconstruction(f) l = l + 1 end end end
rcon.print('drills down ' .. n .. ' of ' .. #d .. ', labs ' .. l)
