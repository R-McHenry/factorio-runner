-- robots asked to put items into a machine or chest beside the spider: unit= name=MACHINE item= n= (stack by stack)
for _,s in pairs(game.surfaces) do for _,e in pairs(s.find_entities_filtered{name="spidertron"}) do if e.entity_label==ARGS.kv.unit then
 for _,m in pairs(s.find_entities_filtered{name=ARGS.kv.name,position=e.position,radius=20}) do local v=m.get_inventory(tonumber(ARGS.kv.inv or 2)) 
  if #s.find_entities_filtered{type='item-request-proxy',position=m.position,radius=.6}==0 then s.create_entity{name='item-request-proxy',position=m.position,force='player',target=m,modules={{id={name=ARGS.kv.item,quality='normal'},items={in_inventory={{inventory=v.index,stack=0,count=tonumber(ARGS.kv.n)}}}}}} end
  local t='' for i=1,4 do local w=m.get_inventory(i) if w then for _,c in pairs(w.get_contents()) do t=t..i..':'..c.name..'='..c.count..' ' end end end rcon.print(m.name..' '..m.status..' '..t..' energy '..math.floor(m.energy)) end end end end
