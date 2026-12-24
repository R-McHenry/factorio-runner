local s=game.surfaces.nauvis local o={}
for i,c in pairs{{24,3},{26,8},{31,20},{24,26},{30,31}} do
 for _,a in pairs(s.find_entities_filtered{area={{c[1]-4,c[2]-4},{c[1]+5,c[2]+5}},type='assembling-machine'}) do
  local r=a.get_recipe() local inv=a.get_inventory(defines.inventory.crafter_input or 2)
  local t={} if inv then for _,x in pairs(inv.get_contents()) do t[#t+1]=x.name..'='..x.count end end
  o[#o+1]='b'..i..' '..a.position.x..','..a.position.y..' '..(r and r.name or '-')..' st '..a.status..' in '..table.concat(t,' ')
 end
 for _,a in pairs(s.find_entities_filtered{area={{c[1]-4,c[2]-4},{c[1]+5,c[2]+5}},name='requester-chest'}) do
  local t={} for _,x in pairs(a.get_requester_point().filters or {}) do t[#t+1]=x.name..':'..a.get_inventory(1).get_item_count(x.name)..'/'..x.count end
  o[#o+1]='   ask '..a.position.x..','..a.position.y..' '..table.concat(t,' ') end end
rcon.print(table.concat(o,'\n'))
