-- what is researched, one line
local r="" for n,t in pairs(game.forces.player.technologies) do if t.researched then r=r.." "..n end end rcon.print(r)
