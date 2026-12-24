-- the research queue set anew, in this order, leaving out what is known (as a player drags it)
local f, q = game.forces.player, {}
for _, n in ipairs(ARGS.words) do if not f.technologies[n].researched then q[#q + 1] = n end end
f.research_queue = q rcon.print(#f.research_queue .. " queued: " .. table.concat(q, " "))
