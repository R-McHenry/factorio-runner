-- sends platform NAME, standing at FROM, on to TO once its hub holds what ARGS ask for and nothing waits to be built; else says what is missing
local kv=ARGS.kv for _,p in pairs(game.forces.player.platforms) do if p.name==kv.name and p.hub then local at=p.space_location and p.space_location.name local h=p.hub.get_inventory(defines.inventory.hub_main) local miss={}
 if kv.after then for _,q in pairs(game.forces.player.platforms) do if q.name==kv.after and not (q.space_location and q.space_location.name==kv.to) then miss[#miss+1]=kv.after..' is not there yet' end end end
 if at~=kv.from then rcon.print('at '..tostring(at)) return end
 if not game.forces.player.is_space_location_unlocked(kv.to) then miss[#miss+1]=kv.to..' unknown' end
 for k,v in pairs(kv) do if prototypes.item[k] and h.get_item_count(k)<tonumber(v) then miss[#miss+1]=k..' '..h.get_item_count(k) end end
 local g=p.surface.count_entities_filtered{type={'entity-ghost','tile-ghost'}} if g>0 and not kv.open then miss[#miss+1]=g..' ghosts' end
 if #miss==0 then p.schedule={current=1,records={{station=kv.to}}} p.paused=false rcon.print('leaves for '..kv.to) else rcon.print(table.concat(miss,', ')) end end end
