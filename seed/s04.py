from cluster import *; from g import *
g = main()
recipe(g, -2, 25, 'stone-furnace', 9); ask(g, -2, 28, stone=20, iron_plate=0, copper_plate=20, copper_cable=20)
run(g, 1.5)
print(stock(g).split('STOCK')[1][:300])
print(recipe(g, -2, 25, 'copper-cable', 80)); ask(g, -2, 28, iron_plate=30, copper_plate=20, copper_cable=20)
run(g, 1.5); print(stock(g))
