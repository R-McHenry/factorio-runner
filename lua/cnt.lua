-- how many of each named entity stand, and how many are marked for upgrade
for _, n in ipairs(ARGS.words) do if prototypes.entity[n] then local s = game.surfaces.nauvis local u = 0 for _, e in pairs(s.find_entities_filtered{name = n, to_be_upgraded = true}) do u = u + 1 end rcon.print(n .. " " .. s.count_entities_filtered{name = n} .. " to upgrade " .. u) end end
