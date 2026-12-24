-- the electric networks: poles and a corner of each, and which consumers have none
local N={} for _,q in pairs(game.surfaces.gleba.find_entities_filtered{type="electric-pole"}) do local i=q.electric_network_id or 0 N[i]=N[i] or {n=0,s=""} N[i].n=N[i].n+1 if N[i].n<=5 then N[i].s=N[i].s.." "..math.floor(q.position.x)..","..math.floor(q.position.y) end end
for i,v in pairs(N) do rcon.print(i.." poles "..v.n..v.s) end
local e=game.surfaces.gleba.count_entities_filtered{type="entity-ghost"} rcon.print("ghosts "..e)
