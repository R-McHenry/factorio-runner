-- the words are technologies: the queue becomes them (what cannot be known yet is left out)
local f=game.forces.player local q={} for _,n in ipairs(ARGS.words) do if not f.technologies[n].researched then q[#q+1]=n end end f.research_queue=q local o={} for _,t in pairs(f.research_queue) do o[#o+1]=t.name end rcon.print("queue "..table.concat(o," "))
