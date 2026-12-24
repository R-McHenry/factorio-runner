from cluster import *; from g import *
g = main()
print(recipe(g, 1, 28, 'lab', 1)); ask(g, -2, 28, iron_plate=30, copper_plate=20, copper_cable=20, iron_gear_wheel=10, electronic_circuit=10, transport_belt=4)
L = Layout(); cx, cy = 8, 50                                    # four labs round a requester
L.at('requester-chest', cx, cy, request_filters=reqs({'automation-science-pack': 8}))
for ix, iy, d, ax, ay in [(1,0,W,2,-1), (0,-1,S,-1,-4), (-1,0,E,-4,-1), (0,1,N,-1,2)]:
    L.at('inserter', cx+ix, cy+iy, d=d); L.at('lab', cx+ax, cy+ay, 3, 3)
lay(g, L)
for i in range(6):
    run(g, .5)
    if g.lua("rcon.print(#game.surfaces.nauvis.find_entities_filtered{name='lab'})").strip() != '0': break
print(i, recipe(g, 1, 28, 'automation-science-pack', 10)); print(research(g, 'automation', 'electric-mining-drill', 'steel-processing', 'logistic-science-pack', 'logistics'))
run(g, 2); print(stock(g))
