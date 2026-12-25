local f=game.forces.player
local s=f.get_item_production_statistics(game.surfaces.nauvis)
local q=f.get_fluid_production_statistics(game.surfaces.nauvis)
local o={string.format("%dm",game.tick/3600)}
for _,n in pairs{"advanced-circuit","plastic-bar","sulfur","chemical-science-pack","processing-unit","electronic-circuit","iron-plate","copper-plate","steel-plate","engine-unit","speed-module","assembling-machine-2"} do
 o[#o+1]=n.."="..s.get_input_count(n).."("..math.floor(s.get_flow_count{name=n,category="input",precision_index=defines.flow_precision_index.ten_minutes,count=false}).."/m)" end
for _,n in pairs{"petroleum-gas","crude-oil"} do o[#o+1]=n.."="..math.floor(q.get_input_count(n)).."("..math.floor(q.get_flow_count{name=n,category="input",precision_index=defines.flow_precision_index.ten_minutes,count=false}).."/m)" end
rcon.print(table.concat(o," "))
