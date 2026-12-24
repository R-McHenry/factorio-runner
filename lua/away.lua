-- platform NAME leaves FROM for TO when its rounds are below LOW or its hold has nothing left that the ground asked for, if its tanks allow
local kv=ARGS.kv for _,p in pairs(game.forces.player.platforms) do if p.name==kv.name and p.hub then local at=p.space_location and p.space_location.name if at~=kv.from then rcon.print('at '..tostring(at)) return end
 local h=p.hub.get_inventory(defines.inventory.hub_main) local m=h.get_item_count('firearm-magazine') local f=0 for _,t in pairs(p.surface.find_entities_filtered{type='thruster'}) do local q=t.get_fluid(1) f=q and q.amount or 0 end
 local left=h.get_item_count('roboport')+h.get_item_count('requester-chest')+h.get_item_count('spidertron')
 if (m<tonumber(kv.low) or left==0) and f>=700 then p.schedule={current=1,records={{station=kv.to}}} p.paused=false rcon.print('leaves for '..kv.to) end rcon.print('rounds '..m..' fuel '..math.floor(f)..' ice '..h.get_item_count('ice')..' to unload '..left) end end
