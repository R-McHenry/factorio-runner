-- the research queue set anew: ARGS.words are the technologies in order
local q={} for _,w in ipairs(ARGS.words) do q[#q+1]=(w:gsub('"',"")) end game.forces.player.research_queue=q
local o={} for _,t in pairs(game.forces.player.research_queue) do o[#o+1]=t.name end rcon.print(table.concat(o," "))
