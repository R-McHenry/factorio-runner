local s=game.surfaces.nauvis local c={}
for _,e in pairs(s.find_entities_filtered{force="player",type={"mining-drill","furnace","assembling-machine","lab","inserter","reactor","generator","chemical-plant","oil-refinery"}}) do local st for k,v in pairs(defines.entity_status) do if v==e.status then st=k end end
 local r=(e.type=="assembling-machine" or e.type=="furnace") and e.get_recipe() and e.get_recipe().name or "" local k=e.name.." "..r.." "..tostring(st) c[k]=(c[k] or 0)+1 end
local o={} for k,v in pairs(c) do o[#o+1]=k.." "..v end table.sort(o)
for _,n in pairs(game.forces.player.logistic_networks.nauvis or {}) do o[#o+1]="net "..#n.cells.." ports, idle con "..n.available_construction_robots.."/"..n.all_construction_robots.." log "..n.available_logistic_robots.."/"..n.all_logistic_robots end
local f=game.forces.player o[#o+1]="research "..tostring(f.current_research and f.current_research.name).." "..string.format("%.2f",f.research_progress)
local p=f.get_item_production_statistics(s) for _,i in pairs{"iron-ore","iron-plate","copper-plate","steel-plate","coal","stone","automation-science-pack","logistic-science-pack","electronic-circuit"} do o[#o+1]=i.." made "..p.get_input_count(i).." used "..p.get_output_count(i).." rate/min "..string.format("%.0f",p.get_flow_count{name=i,category="input",precision_index=defines.flow_precision_index.ten_minutes}) end
local k=f.get_kill_count_statistics(s) o[#o+1]="lost "..serpent.line(k.output_counts).." evo "..string.format("%.3f",game.forces.enemy.get_evolution_factor(s))
rcon.print(table.concat(o,"\n"))
