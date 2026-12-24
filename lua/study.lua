-- these studies come first in the queue: ARGS words
local f=game.forces.player f.research_queue={} for _,n in ipairs(ARGS.words) do rcon.print(n..' '..tostring(f.add_research(n))) end
