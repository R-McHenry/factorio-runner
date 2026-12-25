local s=game.surfaces[1]
for _,e in pairs(s.find_entities_filtered{type="accumulator"}) do rcon.print("acc "..e.energy) break end
local n={} for _,e in pairs(s.find_entities_filtered{type="electric-pole",force="player"}) do n[e.electric_network_id]=n[e.electric_network_id] or {0,e.position.x,e.position.y,e} n[e.electric_network_id][1]=n[e.electric_network_id][1]+1 end
for k,v in pairs(n) do if v[1]>12 then local st=v[4].electric_network_statistics local a,b=0,0 for q in pairs(st.input_counts) do a=a+st.get_flow_count{name=q,category="input",precision_index=defines.flow_precision_index.five_seconds} end for q in pairs(st.output_counts) do b=b+st.get_flow_count{name=q,category="output",precision_index=defines.flow_precision_index.five_seconds} end rcon.print("net "..k.." poles "..v[1].." at "..v[2]..","..v[3].." use "..math.floor(a*60/1e6*10)/10 .." make "..math.floor(b*60/1e6*10)/10) end end
local g={} for _,e in pairs(s.find_entities_filtered{type={"boiler","generator"}}) do for k,v in pairs(defines.entity_status) do if v==e.status then g[e.name.." "..k]=(g[e.name.." "..k] or 0)+1 end end end rcon.print(serpent.line(g))
rcon.print("tick "..game.tick/216000)
