-- items made and used on the island per minute, ten minutes
local s=game.surfaces.nauvis local st=game.forces.player.get_item_production_statistics(s) local a={}
local n={} for k in pairs(st.input_counts) do n[k]=1 end for k in pairs(st.output_counts) do n[k]=1 end
for k in pairs(n) do local i=st.get_flow_count{name=k,category="input",precision_index=defines.flow_precision_index.ten_minutes} local u=st.get_flow_count{name=k,category="output",precision_index=defines.flow_precision_index.ten_minutes} if i+u>0.2 then a[#a+1]=string.format("%s +%.1f -%.1f",k,i,u) end end
table.sort(a) rcon.print(table.concat(a,"\n")) 
