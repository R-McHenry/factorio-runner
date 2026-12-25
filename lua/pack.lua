-- A player's order to the robots: one starter pack (or any goods) into the waiting rocket.   pack.lua [item=space-platform-starter-pack] [n=1]
local s,F=game.surfaces.nauvis,game.forces.player local item,n=ARGS.kv.item or "space-platform-starter-pack",tonumber(ARGS.kv.n or 1)
for _,p in pairs(F.platforms) do if p.hub and item=="space-platform-starter-pack" then rcon.print("P up") return end end
local e=s.find_entities_filtered{name="rocket-silo",force=F}[1] if not e then rcon.print("P no silo") return end
if e.rocket_silo_status~=defines.rocket_silo_status.rocket_ready then rcon.print("P not ready, parts "..e.rocket_parts) return end
local c=e.get_inventory(defines.inventory.rocket_silo_attached_cargo_unit) if c and c.get_item_count(item)>=n then rcon.print("P loaded") return end if e.item_request_proxy then rcon.print("P asked") return end
s.create_entity{name="item-request-proxy",position=e.position,force=F,target=e,modules={{id={name=item},items={in_inventory={{inventory=defines.inventory.rocket_silo_attached_cargo_unit,stack=0,count=n}}}}}} rcon.print("P asks "..n.." "..item)
