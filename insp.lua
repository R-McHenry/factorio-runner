-- machines in the area with contents, and what the hands hold
local a={{18,-14},{62,14}}
local s=game.surfaces[1]
local o={}
for _,e in pairs(s.find_entities_filtered{area=a,type={"assembling-machine","container","logistic-container","lab"}}) do
 local t={}
 for i=1,e.get_max_inventory_index() do local v=e.get_inventory(i) if v then for _,c in pairs(v.get_contents()) do t[#t+1]=c.name..":"..c.count end end end
 local r=(e.type=="assembling-machine") and e.get_recipe() and e.get_recipe().name or ""
 if #t>0 or r~="" then o[#o+1]=e.name.." "..e.position.x..","..e.position.y.." "..r.." {"..table.concat(t," ").."}" end end
for _,e in pairs(s.find_entities_filtered{area=a,type="inserter"}) do if e.held_stack.valid_for_read then o[#o+1]="hand "..e.position.x..","..e.position.y.." "..e.held_stack.name end end
local b={}
for _,e in pairs(s.find_entities_filtered{area=a,type="transport-belt"}) do for l=1,2 do local tl=e.get_transport_line(l) for _,c in pairs(tl.get_contents()) do local k="y"..e.position.y.." L"..l.." "..c.name b[k]=(b[k] or 0)+c.count end end end
for k,v in pairs(b) do o[#o+1]="belt "..k.." "..v end
for _,g in pairs(s.find_entities_filtered{type="entity-ghost"}) do o[#o+1]="ghost "..g.ghost_name.." "..g.position.x..","..g.position.y if #o>140 then break end end
rcon.print(table.concat(o,"\n"))
