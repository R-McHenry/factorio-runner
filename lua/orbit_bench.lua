-- BENCH ONLY: rocket goods for free
local s=game.surfaces.gleba for _,q in pairs{{47,79},{47,122}} do local e=s.find_entities_filtered{type="logistic-container",position={q[1]+.5,q[2]+.5},radius=.4}[1]
 e.clear_items_inside() for n,c in pairs{["processing-unit"]=300,["low-density-structure"]=300,["rocket-fuel"]=100,["space-platform-starter-pack"]=1,["space-platform-foundation"]=100,["asteroid-collector"]=1,crusher=2,["solar-panel"]=5,inserter=10,["iron-plate"]=1000,["assembling-machine-2"]=2,["medium-electric-pole"]=5} do e.insert{name=n,count=c} end end rcon.print("bench filled")
