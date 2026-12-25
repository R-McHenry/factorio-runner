-- a black start: robots asked to carry fuel straight into boilers, as a blueprint with fuel in it asks: item=rocket-fuel n=5 [x0= x1=] each boiler that is empty
local s=game.surfaces.nauvis local it=ARGS.kv.item or 'rocket-fuel' local k=0
for _,b in pairs(s.find_entities_filtered{name='boiler',force='player'}) do local v=b.get_fuel_inventory() if v.is_empty() and b.position.x>(tonumber(ARGS.kv.x0) or -1e9) and b.position.x<(tonumber(ARGS.kv.x1) or 1e9) and #s.find_entities_filtered{type='item-request-proxy',position=b.position,radius=.6}==0 then
 s.create_entity{name='item-request-proxy',position=b.position,force='player',target=b,modules={{id={name=it,quality='normal'},items={in_inventory={{inventory=v.index,stack=0,count=tonumber(ARGS.kv.n) or 5}}}}}} k=k+1 end end
local n=s.find_logistic_network_by_position({30,-3},'player') rcon.print('asked for '..k..' boilers; '..it..' '..n.get_item_count(it)..' con robots '..n.available_construction_robots..'/'..n.all_construction_robots)
