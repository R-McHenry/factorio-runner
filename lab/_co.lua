local s=game.surfaces[1] local g={}
for _,p in pairs(s.find_entities_filtered{type="resource",name={"coal","uranium-ore","crude-oil"}}) do local k=p.name.." "..math.floor(p.position.x/50)*50 ..","..math.floor(p.position.y/50)*50 g[k]=(g[k] or 0)+p.amount end
for k,v in pairs(g) do rcon.print(k.." "..v) end
local st=s.find_entities_filtered{type="electric-pole",force="player",position={-40.5,83.5},radius=60}[1].electric_network_statistics
local L={} for q in pairs(st.input_counts) do L[#L+1]={q,st.get_flow_count{name=q,category="input",precision_index=defines.flow_precision_index.one_hour}*60/60/1e6} end table.sort(L,function(a,b) return a[2]>b[2] end) for i=1,14 do if L[i] then rcon.print(L[i][1].." "..string.format("%.2f",L[i][2]).." MW") end end
for q in pairs(st.output_counts) do rcon.print("OUT "..q.." "..string.format("%.2f",st.get_flow_count{name=q,category="output",precision_index=defines.flow_precision_index.one_hour}/1e6)) end
