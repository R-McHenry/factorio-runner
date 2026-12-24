-- the hub's own list, as its request screen sets it: ARGS name=PLATFORM ITEM=N ...; without items the list is emptied. All from Nauvis.
local p for _,q in pairs(game.forces.player.platforms) do if q.name==ARGS.kv.name then p=q end end if not p or not p.hub then rcon.print('no hub') return end
local lp=p.hub.get_logistic_sections() local sec for _,s in pairs(lp.sections) do if s.is_manual and s.group=='run09' then sec=s end end
if not sec then sec=lp.add_section('run09') end for i=sec.filters_count,1,-1 do sec.clear_slot(i) end
local i,o=0,{} for k,v in pairs(ARGS.kv) do if prototypes.item[k] then i=i+1 sec.set_slot(i,{value={type='item',name=k,quality='normal'},min=tonumber(v),import_from='nauvis',minimum_delivery_count=1}) o[#o+1]=k..'='..v end end
rcon.print(p.name..' asks '..table.concat(o,' '))
