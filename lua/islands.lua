-- islands.lua: every power net that is not the main one, with the poles on it
local s=game.surfaces.nauvis local N={} local c={}
for _,p in pairs(s.find_entities_filtered{type="electric-pole",force="player"}) do local i=p.electric_network_id c[i]=(c[i] or 0)+1 N[i]=N[i] or {} if #N[i]<4 then table.insert(N[i],string.format("%d,%d",p.position.x,p.position.y)) end end
local o={} for i,n in pairs(c) do if n<200 then o[#o+1]=n.." poles: "..table.concat(N[i]," ") end end rcon.print(table.concat(o,"\n"))
