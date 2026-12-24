"""Blue science by robots: engines, red circuits, packs."""
from hall import *; from g import *
g = main()
NM=['requester-chest','inserter','stone-furnace','storage-chest']
print(decon(g,5,25,11,31,NM)); run(g,1); 
L=Layout()
cluster(L, 8, 28, ['engine-unit']*4, {'steel-plate':10,'iron-gear-wheel':15,'pipe':20}, [60]*4, chest='storage-chest')
print('evicted',evict(g,L)); lay(g,L); print(bridge(g),light(g)); run(g,1)
print(recipe(g,-5,50,'advanced-circuit',400)); ask(g,-2,50,iron_plate=20,iron_gear_wheel=10,electronic_circuit=20,copper_cable=40,plastic_bar=20)
print(recipe(g,-12,47,'advanced-circuit',400)); print(recipe(g,-9,50,'chemical-science-pack',100)); print(recipe(g,-15,50,'chemical-science-pack',100))
ask(g,-12,50,steel_plate=10,copper_plate=10,iron_plate=20,iron_gear_wheel=10,electronic_circuit=20,copper_cable=30,pipe=5,sulfur=10,engine_unit=10,advanced_circuit=20,plastic_bar=20)
L=Layout()   # the fourth machine of the first workshop
L.at('inserter',-2,29,d=N); L.at('assembling-machine-1',-3,30,3,3,recipe='advanced-circuit'); L.at('inserter',-4,31,d=E,control_behavior=limit('advanced-circuit',400))
lay(g,L); ask(g,-2,28,iron_plate=40,copper_plate=30,copper_cable=40,plastic_bar=20,electronic_circuit=10)
ask(g,8,50,automation_science_pack=20,logistic_science_pack=20,chemical_science_pack=20)
run(g,4); print(bridge(g),light(g)); print(stock(g))
