-- reads only: fluids made/used a minute, wells, refineries, chem plants, drills by status
local f=game.forces.player local s=game.surfaces.nauvis local st=f.get_fluid_production_statistics(s) local P=defines.flow_precision_index.one_hour local o={}
for n in pairs(st.input_counts) do o[#o+1]=string.format("%s %.0f/%.0f",n,st.get_flow_count{name=n,category="input",precision_index=P,count=false},st.get_flow_count{name=n,category="output",precision_index=P,count=false}) end
local N={} for k,v in pairs(defines.entity_status) do N[v]=k end
local g={} for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","mining-drill","furnace","rocket-silo"},force="player"}) do local r=e.type=="assembling-machine" and e.get_recipe() local k=e.name.." "..(r and r.name or "").." "..N[e.status] g[k]=(g[k] or 0)+1 end
for k,v in pairs(g) do o[#o+1]=v.." "..k end
for _,e in pairs(s.find_entities_filtered{name="pumpjack"}) do local r=s.find_entities_filtered{name="crude-oil",position=e.position,radius=1}[1] o[#o+1]="pumpjack "..e.position.x..","..e.position.y.." "..math.floor(r and r.amount/3000 or 0).."%" end
if ARGS.kv.wells then for _,r in pairs(s.find_entities_filtered{name="crude-oil"}) do if not s.find_entities_filtered{name="pumpjack",position=r.position,radius=1}[1] then o[#o+1]="well "..math.floor(r.position.x)..","..math.floor(r.position.y).." "..math.floor(r.amount/3000).."%" end end end
table.sort(o) rcon.print(table.concat(o,"\n"))
