"""Passive chests, a tank and the robot works."""
from cluster import *; from g import *; import robots
g=main()
print(stock(g))
# the first workshop's west hand: chests and the tank on two machines of the fifth workshop
print(recipe(g,-12,47,'steel-chest',20)); ask(g,-12,50,steel_plate=20,copper_plate=10,iron_plate=20,iron_gear_wheel=10,electronic_circuit=20,copper_cable=10,pipe=20,sulfur=10,engine_unit=10,advanced_circuit=20,steel_chest=5)
run(g,1.5); print(recipe(g,-12,47,'passive-provider-chest',20)); print(recipe(g,-12,25,'storage-tank',2)); ask(g,-12,28,iron_plate=30,copper_plate=10,iron_gear_wheel=20,electronic_circuit=15,steel_plate=10)
run(g,1.5); print(have(g,'passive-provider-chest','storage-tank','assembling-machine-2','pipe-to-ground'))
g.lua("local s=game.surfaces.nauvis for _,e in pairs(s.find_entities_filtered{position={18.5,28.5},name='requester-chest'}) do e.order_deconstruction('player') end"); run(g,.5)
L=robots.parts()
for e in L.ents:
    if e['name']=='storage-chest': e['name']='passive-provider-chest'
lay(g,L)
print(g.lua("local s=game.surfaces.nauvis for _,e in pairs(s.find_entities_filtered{name='oil-refinery',position={16.5,-17.5}}) do e.set_recipe('advanced-oil-processing') rcon.print('advanced') end"))
run(g,3); print(bridge(g),light(g)); print(stock(g))
