local f=game.forces.player; local s=game.surfaces[1]
local o={tick=game.tick,cur=f.current_research and f.current_research.name,queue=#f.research_queue}
local st=f.get_item_production_statistics(s)
o.made={}
for _,n in pairs{"automation-science-pack","logistic-science-pack","chemical-science-pack","iron-plate","copper-plate","steel-plate","electronic-circuit","advanced-circuit","plastic-bar","sulfur","engine-unit","stone-brick","processing-unit","low-density-structure","flying-robot-frame","battery","productivity-module","electric-furnace","rail","production-science-pack","utility-science-pack","rocket-fuel","electric-engine-unit"} do
 o.made[n]={st.get_input_count(n),math.floor(st.get_flow_count{name=n,category="input",precision_index=defines.flow_precision_index.ten_minutes})} end
o.enemy=#s.find_entities_filtered{force="enemy",type="unit",position={0,0},radius=300}
rcon.print(helpers.table_to_json(o))
