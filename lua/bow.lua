-- the bow of every ship of Wren's drawing: its second collector catches carbon and ice chunks alike, and the crusher behind it is set to what the hold is short of (as at its own window; nothing is made). Run it every minute.
local O,C='oxide-asteroid-chunk','carbonic-asteroid-chunk'
for _,p in pairs(game.forces.player.platforms) do local s,hub=p.surface,p.hub if s and hub then local h=hub.get_inventory(defines.inventory.hub_main)
 if h.count_empty_stacks()<3 then for _,c in pairs{{'carbonic-asteroid-chunk',0},{'oxide-asteroid-chunk',0},{'metallic-asteroid-chunk',0},{'ice',200},{'iron-plate',300},{'iron-ore',200},{'space-science-pack',400},{'carbon',300},{'firearm-magazine',2300}} do local e=h.get_item_count(c[1])-c[2] if e>0 and h.count_empty_stacks()<4 then h.remove{name=c[1],count=e} rcon.print(p.name..' overboard '..c[1]..' '..e) end end end -- a full hold bars its own presses
 local ice,car=h.get_item_count('ice'),h.get_item_count('carbon')
 local col=s.find_entities_filtered{name='asteroid-collector',position={2,-10},radius=1.5}[1] local cr=s.find_entities_filtered{name='crusher',position={1,-6.5},radius=.6}[1]
 if col and cr then col.set_filter(1,C) col.set_filter(2,O)
  local ci=col.get_output_inventory() for _,n in pairs{C,O} do local e=ci.get_item_count(n)-18 if e>0 then ci.remove{name=n,count=e} end end -- what is over goes overboard, so that one kind never bars the other
  local want if ice<40 and car>=20 then want=O elseif car<40 then want=C elseif ice<200 then want=O elseif car<250 then want=C end
  local left if want then local r=want==O and 'oxide-asteroid-crushing' or 'carbonic-asteroid-crushing' local now=cr.get_recipe() if not now or now.name~=r then left=cr.set_recipe(r) for _,i in pairs(left or {}) do h.insert{name=i.name,count=i.count} end end end
  for _,q in pairs{{0.5,-8.5},{1.5,-4.5}} do local i=s.find_entities_filtered{type='inserter',position=q,radius=.4}[1] if i then
   if want and i.held_stack.valid_for_read and i.held_stack.name~=want and (i.held_stack.name==O or i.held_stack.name==C) then if h.insert(i.held_stack)>0 then i.held_stack.clear() end end
   i.use_filters=true i.set_filter(1,want or 'promethium-asteroid-chunk') local b=i.get_or_create_control_behavior() b.circuit_enable_disable=false end end
  rcon.print(p.name..' ice '..ice..' carbon '..car..' -> '..tostring(want)..' bow '..serpent.line(col.get_output_inventory().get_contents()):gsub('quality = "normal"','')) end end end
