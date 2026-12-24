-- puts the studies named at the head of the queue, what was queued after them.
local f=game.forces.player local old={} for _,t in pairs(f.research_queue) do old[#old+1]=t.name end
local q,seen={}, {} for _,l in ipairs{ARGS.words or {},old} do for _,n in ipairs(l) do if f.technologies[n] and not seen[n] and not f.technologies[n].researched then seen[n]=true q[#q+1]=n end end end
f.research_queue=nil for _,n in ipairs(q) do if #f.research_queue<7 then f.add_research(n) end end
local r={} for _,t in pairs(f.research_queue) do r[#r+1]=t.name end rcon.print(table.concat(r," "))
