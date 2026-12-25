-- red and green packs: made, a minute, benches and labs by status
local s=game.surfaces.nauvis local f=game.forces.player local st=f.get_item_production_statistics(s) local inv={} for k,v in pairs(defines.entity_status) do inv[v]=k end
local o={string.format("%.1fm %s %d%%",game.tick/3600,f.current_research and f.current_research.name or "-",f.research_progress*100)}
for _,n in pairs{"automation-science-pack","logistic-science-pack","iron-plate","copper-plate","steel-plate","inserter","transport-belt"} do o[#o+1]=n.."="..st.get_input_count(n).."("..math.floor(st.get_flow_count{name=n,category="input",precision_index=defines.flow_precision_index.one_minute,count=false}).."/m)" end
local a={} for _,m in pairs(s.find_entities_filtered{type={"assembling-machine","lab"}}) do local r=m.type=="lab" and "lab" or (m.get_recipe() and m.get_recipe().name) if r=="lab" or (r and r:find("science")) or r=="iron-gear-wheel" then local k=r.." "..(inv[m.status] or "?") a[k]=(a[k] or 0)+1 end end
for k,v in pairs(a) do o[#o+1]=k.."="..v end rcon.print(table.concat(o," "))
