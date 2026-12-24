-- upstream walk: from x,y against the flow; every step-th belt's content
local s=game.surfaces.nauvis local x,y=tonumber(ARGS.kv.x),tonumber(ARGS.kv.y)
local b=s.find_entities_filtered{type={"transport-belt","splitter","underground-belt"},area={{x+0.1,y+0.1},{x+0.9,y+0.9}}}[1]
local n,seen=0,{} local k=tonumber(ARGS.kv.step or 15)
local V={[0]={0,1},[4]={-1,0},[8]={0,-1},[12]={1,0}}
while b and n<700 and not seen[b.unit_number] do seen[b.unit_number]=true
 if n%k==0 or b.type=="splitter" then local a={} for l=1,2 do local t={} for _,i in pairs(b.get_transport_line(l).get_contents()) do t[#t+1]=i.name..i.count end a[l]=table.concat(t,"+") end rcon.print(n.." "..b.name.." "..b.position.x..","..b.position.y.." "..a[1].." / "..a[2]) end
 n=n+1 local o
 if b.type=="underground-belt" and b.belt_to_ground_type=="output" then local v=V[b.direction] for i=1,8 do local q=s.find_entities_filtered{type="underground-belt",name=b.name,position={b.position.x+v[1]*i,b.position.y+v[2]*i}}[1] if q and q.direction==b.direction and q.belt_to_ground_type=="input" then o=q break end end
 else o=b.belt_neighbours.inputs[1] end b=o end rcon.print("end "..n)
