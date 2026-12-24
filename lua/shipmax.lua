-- the most the ship's hold keeps of an item; what is over goes down to the planet's pad below: ITEM=MAX ...
for _,p in pairs(game.forces.player.platforms) do if p.name=='ship' then local L=p.hub.get_logistic_sections() local sec for _,s in pairs(L.sections) do if s.group=='mags' then sec=s end end
 for k,v in pairs(ARGS.kv) do if prototypes.item[k] then local at for i=1,sec.filters_count do local f=sec.filters[i] if f and f.value and f.value.name==k then at=i end end
  sec.set_slot(at or sec.filters_count+1,{value={type='item',name=k,quality='normal',comparator='='},min=0,max=tonumber(v)}) end end rcon.print(serpent.line(sec.filters)) end end
