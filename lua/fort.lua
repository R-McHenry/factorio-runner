-- Rounds asked for in every iron chest of a fort (its four hands feed four turrets), as a player's request on the chest: construction robots bring them.
-- ARGS [on=nauvis] [item=firearm-magazine] [n=40] [low=20]
local k=ARGS.kv local s=game.surfaces[k.on or "nauvis"] local it,n,low=k.item or "firearm-magazine",tonumber(k.n or 40),tonumber(k.low or 20) local a,b,sum=0,0,0
for _,e in pairs(s.find_entities_filtered{name="iron-chest",force="player"}) do local c=e.get_item_count(it) sum=sum+c if c<low and not e.item_request_proxy then b=b+1
 s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={{id={name=it},items={in_inventory={{inventory=defines.inventory.chest,stack=0,count=n-c}}}}}} end a=a+1 end
rcon.print(a.." chests hold "..sum..", "..b.." asked for")
