-- the grid: what machines ask, what the turbines give, the reactor
local s=game.surfaces.nauvis
local st=s.find_entities_filtered{type="electric-pole",position={8,11},radius=6}[1].electric_network_statistics
local i,o=0,0
for n in pairs(st.input_counts) do local f=st.get_flow_count{name=n,category="input",precision_index=defines.flow_precision_index.one_minute} i=i+f end
local T={} for n in pairs(st.output_counts) do local f=st.get_flow_count{name=n,category="output",precision_index=defines.flow_precision_index.one_minute} o=o+f T[#T+1]=n..string.format(" %.1fMW",f*60/1e6) end
local r=s.find_entities_filtered{name="nuclear-reactor"}[1]
local g=s.find_entities_filtered{type="generator"} local e=0 for _,x in pairs(g) do e=e+(x.energy_generated_last_tick or 0)*60/1e6 end
rcon.print(string.format("use %.1f MW, made %.1f MW, generators %d now %.1f; reactor %d C, cells %d spent %d; ",i*60/1e6,o*60/1e6,#g,e,r.temperature,r.get_fuel_inventory().get_item_count(),r.get_burnt_result_inventory().get_item_count())..table.concat(T," "))
