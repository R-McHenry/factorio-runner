-- Orders modules into machines, as a player's module request does; the hub brings them from its hold. ARGS module=NAME surface=platform-N RECIPE:COUNT ... (labs: lab:2)
local s=game.surfaces[ARGS.kv.surface or "platform-1"] local m=ARGS.kv.module local n,o=0,{}
for _,w in ipairs(ARGS.words) do local r,c=w:match("^(.-):(%d+)$") c=tonumber(c)
 for _,e in pairs(s.find_entities_filtered{force="player",type={"assembling-machine","furnace","lab"}}) do local q=e.type=="assembling-machine" and e.get_recipe() if (q and q.name==r) or e.name==r then
  local inv=e.get_module_inventory() local id=e.type=="lab" and defines.inventory.lab_modules or e.type=="furnace" and defines.inventory.crafter_modules or defines.inventory.crafter_modules
  if inv and s.count_entities_filtered{name="item-request-proxy",area=e.selection_box}==0 then local at,out={},{} for i=1,math.min(c,#inv) do if not inv[i].valid_for_read then at[#at+1]={inventory=id,stack=i-1} elseif inv[i].name~=m then at[#at+1]={inventory=id,stack=i-1} out[#out+1]={id={name=inv[i].name},items={in_inventory={{inventory=id,stack=i-1}}}} end end
   if #at>0 then s.create_entity{name="item-request-proxy",target=e,position=e.position,force="player",modules={{id={name=m},items={in_inventory=at}}},removal_plan=#out>0 and out or nil} n=n+#at o[#o+1]=r end end end end end
rcon.print(m.." ordered "..n..": "..table.concat(o," "))
