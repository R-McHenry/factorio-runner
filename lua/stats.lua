-- what is made and used a minute over the last ten minutes, and what the net holds. ARGS: item names
local s,f=game.surfaces.nauvis,game.forces.player local st=f.get_item_production_statistics('nauvis') local P=defines.flow_precision_index.ten_minutes
local net=s.find_logistic_network_by_position({14,4},f)
local l=ARGS.words if #l==0 then l={'iron-ore','copper-ore','coal','stone','iron-plate','copper-plate','steel-plate','stone-brick','electronic-circuit','advanced-circuit','processing-unit','plastic-bar','sulfur','copper-cable','engine-unit','electric-engine-unit','low-density-structure','rocket-fuel','concrete','automation-science-pack','logistic-science-pack','chemical-science-pack'} end
for _,n in pairs(l) do rcon.print(string.format('%-24s +%.0f -%.0f  net %d  total %d',n,st.get_flow_count{name=n,category='input',precision_index=P},st.get_flow_count{name=n,category='output',precision_index=P},net.get_item_count(n),st.get_input_count(n))) end
local q={} for _,t in pairs(f.research_queue) do q[#q+1]=t.name end rcon.print('queue '..table.concat(q,' ')..' progress '..math.floor(f.research_progress*100))
