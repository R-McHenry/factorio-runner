from cluster import *; from g import *
g = main()
run(g, 1); print(stock(g))
print(recipe(g, -2, 25, 'copper-cable', 80), ask(g, -2, 28, iron_plate=30, copper_plate=20, copper_cable=20, stone=0) )
run(g, 2); print(stock(g))
