local s=game.surfaces.nauvis local o={}
local c=s.find_entities_filtered{position={-15.5,-13.5},name='requester-chest'}[1]
o[1]=serpent.line(c.get_inventory(1).get_contents())
local p=c.get_requester_point() o[2]=serpent.line(p.filters)..' trash? '..serpent.line(p.targeted_items_deliver)
for k,v in pairs(defines.entity_status) do if v==61 or v==59 or v==2 then o[#o+1]=k..'='..v end end
local i=s.find_entities_filtered{position={-14.5,-13.5},type='inserter'}[1]
o[#o+1]='cb '..serpent.line(i.get_control_behavior() and {c=i.get_control_behavior().circuit_enable_disable,l=i.get_control_behavior().connect_to_logistic_network,cond=i.get_control_behavior().circuit_condition,lc=i.get_control_behavior().logistic_condition,dis=i.get_control_behavior().disabled})..' pow '..i.energy
for _,b in pairs(s.find_entities_filtered{type={'container','logistic-container'}}) do local n=b.get_inventory(1).get_item_count('uranium-fuel-cell') if n>0 then o[#o+1]=b.name..' '..b.position.x..','..b.position.y..' '..n..' net '..tostring(s.find_logistic_network_by_position(b.position,'player') and s.find_logistic_network_by_position(b.position,'player').network_id) end end
rcon.print(table.concat(o,'\n'))
