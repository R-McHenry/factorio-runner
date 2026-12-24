-- boilercoal.lua N: robots bring N coal to every boiler that has none (after a blackout)
local s=game.surfaces.nauvis local f=game.forces.player local n=0
for _,b in pairs(s.find_entities_filtered{name="boiler",force=f}) do if b.get_fuel_inventory().get_item_count()<3 then s.create_entity{name="item-request-proxy",position=b.position,force=f,target=b,modules={{id={name="coal",quality="normal"},items={in_inventory={{inventory=defines.inventory.fuel,stack=0,count=tonumber(ARGS.words[1])}}}}}} n=n+1 end end rcon.print("boilers asked "..n)
