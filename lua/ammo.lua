-- asks the robots to fill turrets: ARGS lo=N hi=N (a turret under lo magazines is ordered up to hi). The game's own item request, as a player leaves it by hand; the magazines come out of the store.
local lo,hi=tonumber(ARGS.kv.lo or 6),tonumber(ARGS.kv.hi or 10) local n,dry=0,0
local net={} for _,x in pairs(game.forces.player.logistic_networks.nauvis or {}) do for _,i in pairs{"firearm-magazine","piercing-rounds-magazine"} do net[i]=math.max(net[i] or 0,x.get_item_count(i)) end end
local best=net["piercing-rounds-magazine"]>=150 and "piercing-rounds-magazine" or "firearm-magazine"
for _,s in pairs{game.surfaces.nauvis} do for _,t in pairs(s.find_entities_filtered{name="gun-turret",force="player"}) do local i=t.get_inventory(defines.inventory.turret_ammo) local c=i.get_item_count() if c==0 then dry=dry+1 end
 if c<lo and not t.item_request_proxy then local a=(i[1].valid_for_read and i[1].name) or best s.create_entity{name="item-request-proxy",position=t.position,force="player",target=t,modules={{id={name=a},items={in_inventory={{inventory=defines.inventory.turret_ammo,stack=0,count=hi-c}}}}}} n=n+1 end end end
rcon.print(n.." turrets ordered rounds, "..dry.." empty; the store holds "..net["firearm-magazine"].." and "..net["piercing-rounds-magazine"].." piercing")
