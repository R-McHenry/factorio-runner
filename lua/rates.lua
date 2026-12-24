-- reads only: made/used a minute over ten minutes, research, robots, power, evolution, attackers
local f=game.forces.player local o={} local P=defines.flow_precision_index.ten_minutes
for _,s in pairs(game.surfaces) do local st=f.get_item_production_statistics(s) local t={}
 for n in pairs(st.input_counts) do local a=st.get_flow_count{name=n,category="input",precision_index=P,count=false} local b=st.get_flow_count{name=n,category="output",precision_index=P,count=false}
  if a>0.05 or b>0.05 then t[#t+1]=string.format("%s %.1f/%.1f",n,a,b) end end
 table.sort(t) if #t>0 then o[#o+1]=s.name..": "..table.concat(t,"  ") end end
local r=f.current_research
o[#o+1]=string.format("%.2fh research %s %.0f%%  evo %.3f pollution %.0f",game.tick/216000,r and r.name or "-",100*f.research_progress,game.forces.enemy.get_evolution_factor("nauvis"),game.surfaces.nauvis.get_total_pollution())
local seen={} for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{name="roboport",force="player"}) do local n=p.logistic_network if n and not seen[n.network_id] then seen[n.network_id]=1 o[#o+1]="net "..n.network_id.." logistic idle "..n.available_logistic_robots.."/"..n.all_logistic_robots.." construction "..n.available_construction_robots.."/"..n.all_construction_robots end end
local ps=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name="medium-electric-pole",limit=1}) do local es=e.electric_network_statistics local u,m=0,0 for n in pairs(es.input_counts) do u=u+es.get_flow_count{name=n,category="input",precision_index=P,count=false} end for n in pairs(es.output_counts) do m=m+es.get_flow_count{name=n,category="output",precision_index=P,count=false} end o[#o+1]=string.format("power used %.2f MW made %.2f MW",u*60/1e6,m*60/1e6) end
rcon.print(table.concat(o,"\n"))
