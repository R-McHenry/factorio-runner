-- a platform's wish with a payload of its own, smaller than a rocketful (the player's "custom minimum payload"). ARGS name=P from=PLANET ITEM:COUNT:MIN
for _,p in pairs(game.forces.player.platforms) do if p.name==ARGS.kv.name then local s for _,q in pairs(p.hub.get_logistic_sections().sections) do if q.group=="" and q.is_manual then s=q end end
 for _,w in ipairs(ARGS.words) do local k,c,m=w:match("^(%S+):(%d+):(%d+)$") if k then local at=s.filters_count+1 for i=1,s.filters_count do local f=s.get_slot(i) if f and f.value and f.value.name==k then at=i end end
  s.set_slot(at,{value={type="item",name=k,quality="normal",comparator="="},min=tonumber(c),import_from=ARGS.kv.from or "nauvis",minimum_delivery_count=tonumber(m)}) rcon.print(serpent.line(s.get_slot(at))) end end end end
