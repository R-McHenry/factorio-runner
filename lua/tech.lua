-- what is researched, what is queued
local F=game.forces.player local a,q={},{} for n,t in pairs(F.technologies) do if t.researched then a[#a+1]=n end end table.sort(a)
for _,t in pairs(F.research_queue) do q[#q+1]=t.name end rcon.print("done "..table.concat(a," ").."\nqueue "..table.concat(q," "))
