"""Wells, north roboport, refinery parts, refineries; blue science parts."""
from hall import *; from g import *; from oil import *
g = main()
L=Layout(); L.at('roboport',4,-34,4,4); lay(g,L); run(g,1); print(bridge(g))
lay(g, wells()); run(g,1); print(bridge(g))
run(g,1); print('oil', known(g,'oil-processing'), queue(g))
print(recipe(g,-9,50,'oil-refinery',2)); ask(g,-12,50,steel_plate=30,copper_plate=10,iron_plate=20,iron_gear_wheel=20,electronic_circuit=20,pipe=20,iron_stick=20,stone_brick=20,copper_cable=10)
until(g, lambda: have(g,'oil-refinery')[0]>=2, 8)
print(recipe(g,-9,50,'chemical-plant',4)); until(g, lambda: have(g,'chemical-plant')[0]>=2, 8)
lay(g, works()); run(g,2); print(bridge(g),light(g),queue(g)); run(g,3); print(stock(g))
