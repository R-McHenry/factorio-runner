-- Robots bring a machine a good heap of one thing from stock.   stack.lua at=X,Y item=NAME n=100
local kv,s=ARGS.kv,game.surfaces.nauvis local X,Y=kv.at:match("(-?%d+),(-?%d+)") X,Y=tonumber(X),tonumber(Y) local n=tonumber(kv.n or 100)
local e=s.find_entities_filtered{area={{X-.9,Y-.9},{X+.9,Y+.9}},type="assembling-machine",force="player"}[1] if not e or not e.get_recipe() then rcon.print("no machine at "..kv.at) return end if e.item_request_proxy then rcon.print("T asked") return end
local h=e.get_inventory(defines.inventory.assembling_machine_input or 2).get_item_count(kv.item) if h>n/3 then rcon.print("T has "..h) return end
for i,g in ipairs(e.get_recipe().ingredients) do if g.name==kv.item then s.create_entity{name="item-request-proxy",position=e.position,force="player",target=e,modules={{id={name=g.name},items={in_inventory={{inventory=2,stack=i-1,count=n-h}}}}}} rcon.print("T asked "..(n-h).." had "..h) end end
