-- bridge.lua: joins the pieces of a torn grid. Ghost poles go in the gaps between two networks (up to 3 poles), and standing poles in reach of each other on different networks are wired
local s=game.surfaces.nauvis local f=game.forces.player local W=defines.wire_connector_id.pole_copper
local reach={["medium-electric-pole"]=9,["small-electric-pole"]=7.5,["big-electric-pole"]=32,substation=18}
local function poles() return s.find_entities_filtered{type="electric-pole",force=f} end
local n=0 local P=poles()
local parent={} local function root(x) while parent[x] and parent[x]~=x do x=parent[x] end return x end
local size={} for _,p in pairs(P) do local k=p.electric_network_id size[k]=(size[k] or 0)+1 end
local pairs_={} local cell={} for _,p in pairs(P) do local k=math.floor(p.position.x/35)..","..math.floor(p.position.y/35) cell[k]=cell[k] or {} table.insert(cell[k],p) end
for _,p in pairs(P) do local cx,cy=math.floor(p.position.x/35),math.floor(p.position.y/35) for dx=-1,1 do for dy=-1,1 do for _,q in pairs(cell[(cx+dx)..","..(cy+dy)] or {}) do if p.electric_network_id<q.electric_network_id then local d=((p.position.x-q.position.x)^2+(p.position.y-q.position.y)^2)^.5 if d<=34 then pairs_[#pairs_+1]={d,p,q} end end end end end end
table.sort(pairs_,function(a,b) return a[1]<b[1] end)
local g=0
for _,t in pairs(pairs_) do local a,b=root(t[2].electric_network_id),root(t[3].electric_network_id) if a~=b then
 local c=t[2].get_wire_connector(W,true)
 if c.can_wire_reach(t[3]) then if c.connect_to(t[3].get_wire_connector(W,true),false) then n=n+1 parent[a]=b end
 else local k=math.ceil(t[1]/7.5)-1 if k>=1 and k<=4 then local ok,put=true,{} for i=1,k do local x=t[2].position.x+(t[3].position.x-t[2].position.x)*i/(k+1) local y=t[2].position.y+(t[3].position.y-t[2].position.y)*i/(k+1)
   local q=s.find_non_colliding_position("medium-electric-pole",{x,y},1.4,0.5,true) if not q then ok=false break end put[i]=q end
   if ok then for _,q in pairs(put) do if s.count_entities_filtered{name="entity-ghost",ghost_name="medium-electric-pole",position=q,radius=1.5}==0 then s.create_entity{name="entity-ghost",inner_name="medium-electric-pole",position=q,force=f,expires=false} g=g+1 rcon.print("pole "..q.x..","..q.y) end end parent[a]=b end end end end end
rcon.print("wires "..n.." ghost poles "..g)
