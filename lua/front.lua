-- front.lua NAME: put a tech at the front of the queue, the rest behind it.
local f=game.forces.player local want=ARGS[1] or ARGS.kv.tech local old={} for _,t in pairs(f.research_queue) do if t.name~=want then old[#old+1]=t.name end end
f.research_queue={} f.add_research(want) for _,n in pairs(old) do f.add_research(n) end
local q="" for _,t in pairs(f.research_queue) do q=q.." "..t.name end rcon.print("queue"..q)
