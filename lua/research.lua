-- the research queue set anew, in this order; what is researched already is skipped. ARGS: tech names
local f, q = game.forces.player, {}
for _, n in ipairs(ARGS.words) do local t = f.technologies[n] if t and not t.researched then q[#q + 1] = n end if #q == 7 then break end end
f.research_queue = q rcon.print('queue ' .. #f.research_queue .. ' ' .. (f.current_research and f.current_research.name or 'none'))
