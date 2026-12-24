-- power: what makes it, what uses it, fuel left
local s=game.surfaces.nauvis local o={}
local p=s.find_entities_filtered{type="electric-pole"}
local seen={}
for _,q in pairs(p) do local id=q.electric_network_id if id and not seen[id] then seen[id]=1
 local st=q.electric_network_statistics local a,b={}, {}
 for n in pairs(st.output_counts) do a[#a+1]=n.."="..string.format("%.2fMW",st.get_flow_count{name=n,category="output",precision_index=defines.flow_precision_index.ten_minutes}*60/1e6) end
 for n in pairs(st.input_counts) do local v=st.get_flow_count{name=n,category="input",precision_index=defines.flow_precision_index.ten_minutes}*60/1e6 if v>0.3 then b[#b+1]=n.."="..string.format("%.2f",v) end end
 o[#o+1]="net "..id.." makes "..table.concat(a," ").."\n uses "..table.concat(b," ") end end
for _,r in pairs(s.find_entities_filtered{name="nuclear-reactor"}) do o[#o+1]="reactor status "..r.status.." burning "..tostring(r.burner.currently_burning and r.burner.currently_burning.name.name).." left "..math.floor(r.burner.remaining_burning_fuel/1e6).."MJ"
 for _,i in pairs(s.find_entities_filtered{position=r.position,radius=7,type={"inserter","container","logistic-container"}}) do o[#o+1]=i.name.." "..i.position.x..","..i.position.y.." "..(i.type=="inserter" and i.status or serpent.line(i.get_inventory(1).get_contents())) end end
local st=game.forces.player.get_item_production_statistics(s)
for _,n in pairs{"steel-plate","iron-plate","uranium-fuel-cell"} do o[#o+1]=n.." made/min "..string.format("%.1f",st.get_flow_count{name=n,category="input",precision_index=defines.flow_precision_index.ten_minutes}).." used/min "..string.format("%.1f",st.get_flow_count{name=n,category="output",precision_index=defines.flow_precision_index.ten_minutes}) end
rcon.print(table.concat(o,"\n"))
