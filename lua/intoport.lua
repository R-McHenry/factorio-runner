-- intoport X Y [SURFACE] ITEM=N ...: an item request on the roboport there (Fulgora): the spidertron's builders carry the robots out of its trunk into the port
local w=ARGS.words local s=game.surfaces[w[3] or "fulgora"] local p=s.find_entities_filtered{type="roboport",position={tonumber(w[1]),tonumber(w[2])},radius=3}[1] local m={} local k=0
for i,n in pairs(ARGS.kv) do m[#m+1]={id={name=i},items={in_inventory={{inventory=defines.inventory.roboport_robot,stack=k,count=tonumber(n)}}}} k=k+1 end
local e=s.create_entity{name="item-request-proxy",position=p.position,force="player",target=p,modules=m} rcon.print(tostring(e).." port "..p.position.x..","..p.position.y)
