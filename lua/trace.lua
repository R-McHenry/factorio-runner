-- follow a belt from x,y downstream; print every 12th belt's contents
local s=game.surfaces.nauvis local x,y=tonumber(ARGS.kv.x),tonumber(ARGS.kv.y)
local b=s.find_entities_filtered{type={"transport-belt","splitter","underground-belt"},area={{x+0.1,y+0.1},{x+0.9,y+0.9}}}[1]
local seen,n,k={},0,tonumber(ARGS.kv.step or 12)
while b and not seen[b.unit_number] and n<900 do seen[b.unit_number]=true
 if n%k==0 or b.type=="splitter" then local a={} for l=1,2 do local c=0 for _,i in pairs(b.get_transport_line(l).get_contents()) do c=c+i.count end a[l]=c end rcon.print(n.." "..b.name.." "..b.position.x..","..b.position.y.." "..a[1].."/"..a[2]) end
 n=n+1
 local o
 if b.type=="underground-belt" and b.belt_to_ground_type=="input" then o=b.neighbours else o=b.belt_neighbours.outputs[tonumber(ARGS.kv.side or 1)] or b.belt_neighbours.outputs[1] end
 b=o end
rcon.print("end "..n)
