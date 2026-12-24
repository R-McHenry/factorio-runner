-- TEST BENCH: one try at a pumpjack's mouth. ARGS WHAT
local s = game.surfaces.nauvis local w = ARGS.words[1] local function jack(x, y) return s.find_entities_filtered{name = "pumpjack", position = {x, y}}[1] end
if w == "rot" then local e = jack(186.5, 234.5) e.direction = 0 e.direction = 12 end
if w == "pipe" then local p = s.find_entities_filtered{name = "pipe", position = {184.5, 235.5}}[1] p.destroy() s.create_entity{name = "pipe", position = {184.5, 235.5}, force = "player"} end
if w == "new" then local e = jack(176.5, 236.5) local d = e.direction e.destroy() rcon.print(tostring(s.create_entity{name = "pumpjack", position = {176.5, 236.5}, direction = d, force = "player"})) end
if w == "far" then local p = s.find_entities_filtered{name = "pipe-to-ground", area = {{181, 200}, {182, 232}}} rcon.print(#p) for _, q in pairs(p) do rcon.print(q.position.x .. "," .. q.position.y .. " d" .. q.direction .. " " .. tostring(q.underground_belt_type)) end end
