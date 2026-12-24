-- Rounds asked for in every gun turret that has few, as a player's request on the turret: robots bring them. ARGS [item=firearm-magazine] [n=10] [low=5] [on=nauvis]
local k=ARGS.kv local s=game.surfaces[k.on or "nauvis"] local it,n,low=k.item or "firearm-magazine",tonumber(k.n or 10),tonumber(k.low or 5) local a,b=0,0
for _,e in pairs(s.find_entities_filtered{name="gun-turret",force="player"}) do local i=e.get_inventory(defines.inventory.turret_ammo) local c=i.get_item_count() if c<low then a=a+1 if not e.item_request_proxy then s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={{id={name=it},items={in_inventory={{inventory=defines.inventory.turret_ammo,stack=0,count=n-c}}}}}} b=b+1 end end end
rcon.print(a.." turrets low, "..b.." asked for")
