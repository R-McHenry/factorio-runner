-- T [T2 ...]: these technologies first in the research queue, whatever stood there dropped
local q={} for _,w in ipairs(ARGS.words) do q[#q+1]=w end local f=game.forces.player f.research_queue=q local r="" for _,t in pairs(f.research_queue) do r=r..t.name.." " end rcon.print("queue: "..r)
