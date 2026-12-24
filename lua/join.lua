-- join.lua: each small power island gets a wire to the nearest pole of the big net if one is in reach; says what stays alone and how far it is
local s=game.surfaces.nauvis local c={} local P=s.find_entities_filtered{type="electric-pole",force="player"}
for _,p in pairs(P) do c[p.electric_network_id]=(c[p.electric_network_id] or 0)+1 end local main,m=nil,0 for i,n in pairs(c) do if n>m then main,m=i,n end end
local best={} for _,p in pairs(P) do local i=p.electric_network_id if i~=main then for _,q in pairs(P) do if q.electric_network_id==main then local d=((p.position.x-q.position.x)^2+(p.position.y-q.position.y)^2)^.5 if not best[i] or d<best[i][1] then best[i]={d,p,q} end end end end end
for i,b in pairs(best) do local r=math.min(b[2].prototype.get_max_wire_distance(),b[3].prototype.get_max_wire_distance()) local t=string.format("%d,%d - %d,%d %.1f",b[2].position.x,b[2].position.y,b[3].position.x,b[3].position.y,b[1])
 if b[1]<=r then t=t.." joined "..tostring(b[2].get_wire_connector(defines.wire_connector_id.pole_copper,true).connect_to(b[3].get_wire_connector(defines.wire_connector_id.pole_copper,true),false)) end rcon.print(t) end
