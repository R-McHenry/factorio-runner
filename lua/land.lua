-- TEST BENCH ONLY: what a landing leaves on Fulgora, put down free: the pad with cargo, two ports with robots. ARGS x ITEM:N ...
local s, f = game.surfaces.fulgora, game.forces.player
local pad = s.find_entities_filtered{name = "cargo-landing-pad"}[1]
for _, w in ipairs(ARGS.words) do local n, c = w:match("^(%S+):(%d+)$") if n then local k = pad.insert{name = n, count = tonumber(c)} if k < tonumber(c) then rcon.print("no room " .. n) end end end
for _, r in pairs(s.find_entities_filtered{name = "roboport"}) do r.insert{name = "construction-robot", count = 20} r.insert{name = "logistic-robot", count = 15} end
