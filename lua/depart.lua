-- sends platform NAME to a planet once its hub holds what ARGS ask for and its engine stands; says what is missing otherwise
local kv=ARGS.kv for _,p in pairs(game.forces.player.platforms) do if p.name==kv.name and p.hub and not (p.schedule and p.schedule.records and #p.schedule.records>0) then local h=p.hub.get_inventory(defines.inventory.hub_main) local miss={}
 for k,v in pairs(kv) do if prototypes.item[k] and h.get_item_count(k)<tonumber(v) then miss[#miss+1]=k..' '..h.get_item_count(k) end end
 if p.surface.count_entities_filtered{name='thruster'}==0 then miss[#miss+1]='no thruster' end
 local g=p.surface.count_entities_filtered{type={'entity-ghost','tile-ghost'}} if kv.ghosts and g>tonumber(kv.ghosts) then miss[#miss+1]=g..' ghosts' end
 if #miss==0 then p.schedule={current=1,records={{station=kv.to}}} p.paused=false rcon.print('leaves') else rcon.print(table.concat(miss,', ')) end end end
