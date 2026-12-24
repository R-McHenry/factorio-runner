-- Copper wire pulled by hand from the map: every pole (or ghost of one) that no wire joins to the rest is joined to its nearest neighbours in reach.
local ARGS=ARGS or {kv={},words={}} local s=game.surfaces[ARGS.kv.surface or "gleba"] local P={}
for _,e in pairs(s.find_entities_filtered{type="electric-pole",force="player"}) do P[#P+1]=e end
for _,e in pairs(s.find_entities_filtered{name="entity-ghost",ghost_type="electric-pole",force="player"}) do P[#P+1]=e end
local W=defines.wire_connector_id.pole_copper
local function reach(e) local p=e.name=="entity-ghost" and e.ghost_prototype or e.prototype return p.get_max_wire_distance("normal") end
local root={} for i=1,#P do root[i]=i end local function R(i) while root[i]~=i do root[i]=root[root[i]] i=root[i] end return i end
local idx={} for i,e in pairs(P) do idx[e.unit_number]=i end
for i,e in pairs(P) do for _,c in pairs(e.get_wire_connector(W,true).connections) do local j=c.target.owner.unit_number and idx[c.target.owner.unit_number] if j then root[R(i)]=R(j) end end end
local E={} for i=1,#P do for j=i+1,#P do local a,b=P[i].position,P[j].position local d=(a.x-b.x)^2+(a.y-b.y)^2 local m=math.min(reach(P[i]),reach(P[j])) if d<=m*m then E[#E+1]={d,i,j} end end end
table.sort(E,function(a,b) return a[1]<b[1] end) local n=0
for _,q in pairs(E) do if R(q[2])~=R(q[3]) then if P[q[2]].get_wire_connector(W,true).connect_to(P[q[3]].get_wire_connector(W,true)) then root[R(q[2])]=R(q[3]) n=n+1 end end end
local g={} for i=1,#P do g[R(i)]=(g[R(i)] or 0)+1 end local k=0 for _ in pairs(g) do k=k+1 end
rcon.print(n.." wires pulled; "..#P.." poles in "..k.." net(s)")
