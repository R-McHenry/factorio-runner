local w=ARGS.kv local x1,y1,x2,y2=tonumber(w.x1),tonumber(w.y1),tonumber(w.x2),tonumber(w.y2)
for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{x1,y1},{x2,y2}}}) do
 if e.type~="pipe" and e.type~="electric-pole" then
  local t={}
  for i=1,6 do local inv=e.get_inventory(i)
   if inv then for _,c in pairs(inv.get_contents()) do t[#t+1]=c.name.."="..c.count end end
  end
  local st=""
  for k,v in pairs(defines.entity_status) do if v==e.status then st=k end end
  local h=""
  if e.type=="inserter" then
    if e.held_stack.valid_for_read then h="held "..e.held_stack.name end
    h=h.." "..e.pickup_position.x..","..e.pickup_position.y..">"..e.drop_position.x..","..e.drop_position.y
  end
  rcon.print(e.name.." @"..e.position.x..","..e.position.y.." d"..e.direction.." "..st.." "..h.." "..table.concat(t," "))
 end
end
