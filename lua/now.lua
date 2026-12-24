-- one look: clock, reactor, power, ore, stock that counts
local s=game.surfaces.nauvis local o={}
o[#o+1]=string.format("clock %.2f h",game.tick/216000)
for _,r in pairs(s.find_entities_filtered{name="nuclear-reactor"}) do
 local f=r.get_fuel_inventory() local b=r.get_burnt_result_inventory()
 o[#o+1]="reactor T="..math.floor(r.temperature).." fuel="..serpent.line(f.get_contents()).." spent="..serpent.line(b.get_contents()) end
for _,l in pairs(s.find_entities_filtered{name="lab"}) do o[#o+1]="lab energy "..string.format("%.2f",l.energy/(l.electric_buffer_size or 1)) break end
local ore={} for _,e in pairs(s.find_entities_filtered{type="resource"}) do ore[e.name]=(ore[e.name] or 0)+e.amount end
o[#o+1]=serpent.line(ore)
local n=s.find_logistic_network_by_position({8,8},"player") local c={}
for _,i in pairs{"iron-plate","steel-plate","copper-plate","electronic-circuit","advanced-circuit","processing-unit","electric-engine-unit","low-density-structure","rocket-fuel","roboport","nuclear-fuel","uranium-fuel-cell","solar-panel","assembling-machine-2","iron-ore","carbon","tungsten-plate","spidertron","firearm-magazine"} do c[#c+1]=i.."="..n.get_item_count(i) end
o[#o+1]=table.concat(c," ")
rcon.print(table.concat(o,"\n"))
