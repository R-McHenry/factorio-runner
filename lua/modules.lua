-- Modules asked for in standing machines, as a player's blueprint asks: robots bring them (and take out what stood in the slot).
-- ARGS on=SURFACE in=ENTITY[,ENTITY] item=MODULE[@QUALITY] n=SLOTS [recipe=NAME] [box=x,y,x2,y2] [max=MACHINES]
local k=ARGS.kv local s=game.surfaces[k.on or "nauvis"] local F=game.forces.player local names={} for n in k["in"]:gmatch("[^,]+") do names[#names+1]=n end
local it,q=k.item:match("([^@]+)@?(.*)") if q=="" then q="normal" end local f={name=names,force=F} if k.box then local b={} for v in k.box:gmatch("[^,]+") do b[#b+1]=tonumber(v) end f.area={{b[1],b[2]},{b[3],b[4]}} end
local done,full=0,0
for _,e in pairs(s.find_entities_filtered(f)) do local r=(e.type=="assembling-machine") and e.get_recipe() if (not k.recipe or (r and r.name==k.recipe)) and done<tonumber(k.max or 999) then
 local inv=e.get_module_inventory() local id=({["mining-drill"]=defines.inventory.mining_drill_modules,furnace=defines.inventory.crafter_modules,["assembling-machine"]=defines.inventory.crafter_modules,lab=defines.inventory.lab_modules,beacon=defines.inventory.beacon_modules,["rocket-silo"]=defines.inventory.crafter_modules})[e.type]
 if inv and not e.item_request_proxy then local ins,rem={},{} for i=1,math.min(tonumber(k.n or 9),#inv) do local st=inv[i] if not (st.valid_for_read and st.name==it and st.quality.name==q) then ins[#ins+1]={inventory=id,stack=i-1} if st.valid_for_read then rem[#rem+1]={id={name=st.name,quality=st.quality.name},items={in_inventory={{inventory=id,stack=i-1}}}} end end end
  if #ins>0 then s.create_entity{name="item-request-proxy",position=e.position,force=F,target=e,modules={{id={name=it,quality=q},items={in_inventory=ins}}},removal_plan=rem} done=done+1 else full=full+1 end end end end
rcon.print(done.." machines asked for "..k.item..", "..full.." have it")
