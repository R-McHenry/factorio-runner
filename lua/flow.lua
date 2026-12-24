-- Reading only: made and used a minute over the last ten minutes, and what the collectors hold. ARGS [all]
local F=game.forces.player for _,p in pairs(F.platforms) do local s=p.surface local st=F.get_item_production_statistics(s) local fl=F.get_fluid_production_statistics(s) local o={}
local P=defines.flow_precision_index.ten_minutes
for _,q in pairs{st,fl} do local seen={} for n in pairs(q.input_counts) do seen[n]=1 end for n in pairs(q.output_counts) do seen[n]=1 end
for n in pairs(seen) do local a,b=q.get_flow_count{name=n,category="input",precision_index=P},q.get_flow_count{name=n,category="output",precision_index=P} if a+b>0 then o[#o+1]=string.format("%s +%.1f -%.1f",n,a,b) end end end table.sort(o) rcon.print(table.concat(o," | "))
local t={} for _,e in pairs(s.find_entities_filtered{name="asteroid-collector"}) do for _,c in pairs(e.get_output_inventory().get_contents()) do t[c.name:sub(1,4)]=(t[c.name:sub(1,4)] or 0)+c.count end end rcon.print("collectors hold "..serpent.line(t)) end
