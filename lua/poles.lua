-- What a player's hand does when it sets a pole: every pole (or its ghost) is wired to the others in reach until all are one net. Nearest first; no wire where two are joined already.
local s,F=game.surfaces.nauvis,game.forces.player
local R={["small-electric-pole"]=7.5,["medium-electric-pole"]=9,["big-electric-pole"]=32,["substation"]=18}
local P={}
for _,e in pairs(s.find_entities_filtered{type="electric-pole",force=F}) do P[#P+1]={e,R[e.name],e.position} end
for _,e in pairs(s.find_entities_filtered{ghost_type="electric-pole",force=F}) do P[#P+1]={e,R[e.ghost_name],e.position} end
local id=defines.wire_connector_id.pole_copper
local top,ix={},{} for i,p in ipairs(P) do top[i]=i ix[p[1].unit_number or 0]=i end
local function root(i) while top[i]~=i do top[i]=top[top[i]] i=top[i] end return i end
for i,p in ipairs(P) do local c=p[1].get_wire_connector(id,true) for _,w in pairs(c.connections) do local o=w.target.owner local j=o.unit_number and ix[o.unit_number] if j then top[root(i)]=root(j) end end end
local G={} for i,p in ipairs(P) do local k=math.floor(p[3].x/32)..","..math.floor(p[3].y/32) G[k]=G[k] or {} table.insert(G[k],i) end
local E={}
for i,p in ipairs(P) do local cx,cy=math.floor(p[3].x/32),math.floor(p[3].y/32) for a=-1,1 do for b=-1,1 do for _,j in ipairs(G[(cx+a)..","..(cy+b)] or {}) do if j>i then local q=P[j] local d=((p[3].x-q[3].x)^2+(p[3].y-q[3].y)^2)^0.5 if d<=math.min(p[2],q[2]) then E[#E+1]={d,i,j} end end end end end end
table.sort(E,function(a,b) if a[1]~=b[1] then return a[1]<b[1] end if a[2]~=b[2] then return a[2]<b[2] end return a[3]<b[3] end)
local n=0
for _,e in ipairs(E) do local a,b=root(e[2]),root(e[3]) if a~=b then if P[e[2]][1].get_wire_connector(id,true).connect_to(P[e[3]][1].get_wire_connector(id,true)) then top[a]=b n=n+1 end end end
local nets={} for i in ipairs(P) do nets[root(i)]=(nets[root(i)] or 0)+1 end local k=0 local o={} for r,c in pairs(nets) do k=k+1 o[#o+1]=c.."@"..math.floor(P[r][3].x)..","..math.floor(P[r][3].y) end
rcon.print("poles "..#P.." wires added "..n.." nets "..k..(k>1 and " "..table.concat(o," ",1,math.min(8,#o)) or ""))
