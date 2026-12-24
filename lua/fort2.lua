-- Rounds asked for in every iron chest of a fort (its four hands feed four turrets), as a player's request on the chest: construction robots bring them.
-- and in every gun turret that has fewer than six. ARGS [on=nauvis] [item=firearm-magazine] [n=40] [low=20]
local k=ARGS.kv local s=game.surfaces[k.on or "nauvis"] local it,n,low=k.item or "firearm-magazine",tonumber(k.n or 40),tonumber(k.low or 20) local a,b,sum=0,0,0
for _,e in pairs(s.find_entities_filtered{name="iron-chest",force="player"}) do local c=e.get_item_count(it) sum=sum+c if c<low and not e.item_request_proxy then b=b+1
 s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={{id={name=it},items={in_inventory={{inventory=defines.inventory.chest,stack=0,count=n-c}}}}}} end a=a+1 end
-- ten magazines are eight seconds of fire: with rounds in store every turret is filled to 30, else to 12
local t=0 local H={} for _,e in pairs(s.find_entities_filtered{name="gun-turret",force="player"}) do local N=s.find_logistic_networks_by_construction_area(e.position,"player")[1]
 local id=N and N.network_id or 0 if not H[id] then H[id]=N and N.get_item_count(it) or 0 end local lo,to=7,12 if H[id]>400 then lo,to=22,30 end
 local c=e.get_inventory(defines.inventory.turret_ammo).get_item_count() if N and c<lo and not e.item_request_proxy and not e.to_be_deconstructed() then t=t+1 H[id]=H[id]-(to-c)
 s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={{id={name=it},items={in_inventory={{inventory=defines.inventory.turret_ammo,stack=0,count=to-c}}}}}} end end
rcon.print(t.." turrets asked; "..a.." chests hold "..sum..", "..b.." asked for")
