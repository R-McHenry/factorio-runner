-- modbox.lua MODULE X0,Y0,X1,Y1 NAME: as modules.lua, for the machines of a name in a box
local s=game.surfaces.nauvis local f=game.forces.player local w=ARGS.words local item=w[1] local stock=0
for _,l in pairs(f.logistic_networks) do for _,n in pairs(l) do stock=stock+n.get_item_count(item) end end
local asked={} for _,p in pairs(s.find_entities_filtered{type="item-request-proxy",force=f}) do if p.proxy_target then asked[p.proxy_target.unit_number]=true end end
for _,p in pairs(s.find_entities_filtered{type="item-request-proxy",force=f}) do for _,r in pairs(p.item_requests) do if r.name==item then stock=stock-r.count end end end
local n=0
local B={} for n in w[2]:gmatch("-?%d+") do B[#B+1]=tonumber(n) end for i=3,3 do local rn,side=w[3],""
 for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","rocket-silo","lab","mining-drill"},force=f,area={{B[1],B[2]},{B[3],B[4]}}}) do local r=(e.type=="assembling-machine" or e.type=="rocket-silo") and e.get_recipe() local nm=r and r.name or e.name
  if nm==rn and not asked[e.unit_number] and (side=="" or (side=="E")==(e.position.x>165)) then local v=e.get_module_inventory() local free={} if v then for k=1,#v do if not v[k].valid_for_read then free[#free+1]={inventory=v.index,stack=k-1,count=1} end end end
   if #free>0 and stock>=#free then s.create_entity{name="item-request-proxy",position=e.position,force=f,target=e,modules={{id={name=item,quality="normal"},items={in_inventory=free}}}} stock=stock-#free n=n+#free asked[e.unit_number]=true end end end end
rcon.print(item.." asked "..n.." left "..stock)
