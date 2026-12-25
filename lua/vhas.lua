-- yes when the thing holds n of an item: ARGS item= n= at=spider or X,Y (surface vulcanus)
local k=ARGS.kv local s=game.surfaces.vulcanus local c=0 if k.at=='spider' then for _,e in pairs(s.find_entities_filtered{name='spidertron'}) do c=c+e.get_inventory(defines.inventory.spider_trunk).get_item_count(k.item) end
else local x,y=k.at:match('^(-?[%d.]+),(-?[%d.]+)$') for _,e in pairs(s.find_entities_filtered{area={{x+.2,y+.2},{x+.8,y+.8}},force='player'}) do if e.get_max_inventory_index()>0 then c=c+e.get_item_count(k.item) end end end rcon.print(c>=tonumber(k.n) and 'yes' or 'no '..c)
