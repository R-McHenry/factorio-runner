-- A player's order to the robots: N of an item into a machine's input.   load.lua at=X,Y item=coal n=50 [inv=2]
local kv=ARGS.kv local X,Y=kv.at:match("(-?%d+),(-?%d+)") local s=game.surfaces.nauvis local e=s.find_entities_filtered{area={{X-.9,Y-.9},{X+.9,Y+.9}},type={"assembling-machine","furnace"},force="player"}[1]
if not e then rcon.print("nothing at "..kv.at) return end if e.item_request_proxy then rcon.print("already asked") return end local inv=tonumber(kv.inv or 2)
local have=e.get_inventory(inv).get_item_count(kv.item) if have>=tonumber(kv.n)/2 then rcon.print("holds "..have) return end
s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={{id={name=kv.item},items={in_inventory={{inventory=inv,stack=tonumber(kv.stack or 0),count=tonumber(kv.n)-have}}}}}} rcon.print("asked "..(tonumber(kv.n)-have))
