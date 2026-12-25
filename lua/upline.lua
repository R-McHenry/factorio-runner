-- upline x=X y=Y [go=1]: the line of yellow belts upstream of X,Y: counts belts, undergrounds, splitters, and with go=1 marks them for upgrade to fast (robots do it out of the store)
local s=game.surfaces.nauvis local x,y=tonumber(ARGS.kv.x),tonumber(ARGS.kv.y) local go=ARGS.kv.go=="1" local U={["transport-belt"]="fast-transport-belt",["underground-belt"]="fast-underground-belt",["splitter"]="fast-splitter"}
local b=s.find_entities_filtered{type={"transport-belt","splitter","underground-belt"},area={{x+0.1,y+0.1},{x+0.9,y+0.9}}}[1] local seen,c={},{} local V={[0]={0,1},[4]={-1,0},[8]={0,-1},[12]={1,0}} local last
while b and not seen[b.unit_number] do seen[b.unit_number]=true last=b if U[b.name] then c[b.name]=(c[b.name] or 0)+1 if go then b.order_upgrade{target=U[b.name],force="player"} end end
 local o if b.type=="underground-belt" and b.belt_to_ground_type=="output" then local v=V[b.direction] for i=1,8 do local q=s.find_entities_filtered{type="underground-belt",name=b.name,position={b.position.x+v[1]*i,b.position.y+v[2]*i}}[1] if q and q.direction==b.direction and q.belt_to_ground_type=="input" then o=q break end end
 else for _,q in pairs(b.belt_neighbours.inputs) do if not o or q.get_item_count()>o.get_item_count() then o=q end end end b=o end
local n=game.forces.player.logistic_networks.nauvis[1] local h="" for _,k in pairs(U) do local t=0 for _,w in pairs(game.forces.player.logistic_networks.nauvis) do t=t+w.get_item_count(k) end h=h.." "..k.."="..t end
rcon.print("line needs "..serpent.line(c).." ends "..last.position.x..","..last.position.y.." store"..h)
