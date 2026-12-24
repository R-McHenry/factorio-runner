-- the research queue set anew, a player's click. ARGS x tech tech ...
local f = game.forces.player local q = {}
for i = 2, #ARGS.words do local t = f.technologies[ARGS.words[i]] if t and not t.researched then q[#q + 1] = t.name end end
f.research_queue = q local o = {} for _, t in pairs(f.research_queue) do o[#o + 1] = t.name end
rcon.print("queue " .. table.concat(o, " ") .. " progress " .. math.floor(100 * f.research_progress))
