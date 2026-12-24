-- TEST BENCH ONLY: what a landing leaves on Fulgora, put down free: the pad with cargo, two ports with robots. ARGS x ITEM:N ...
local s, f = game.surfaces.fulgora, game.forces.player
local pad = s.create_entity{name = "cargo-landing-pad", position = {28, 83}, force = f}
for _, w in ipairs(ARGS.words) do local n, c = w:match("^(%S+):(%d+)$") if n then local k = pad.insert{name = n, count = tonumber(c)} if k < tonumber(c) then rcon.print("no room " .. n) end end end
for _, p in pairs{{29, 75}, {-2, 105}} do local r = s.create_entity{name = "roboport", position = p, force = f} r.insert{name = "construction-robot", count = 20} r.insert{name = "logistic-robot", count = 15} end
