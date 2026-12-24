from hall import *; from g import *
g = main()
print(ask(g, 8, 28, iron_plate=30, coal=5), ask(g, 18, 28, iron_plate=30, coal=5))     # the two robot-fed smelters make steel from now on
print(recipe(g, 1, 28, 'lab', 4)); ask(g, -2, 28, iron_plate=30, copper_plate=30, copper_cable=20, iron_gear_wheel=20, electronic_circuit=20, transport_belt=8)
print(recipe(g, -12, 25, 'automation-science-pack', 40))
L = Layout()
cluster(L, 18, 50, ['logistic-science-pack', 'logistic-science-pack', 'automation-science-pack', 'automation-science-pack'],
        {'iron-plate': 5, 'copper-plate': 10, 'iron-gear-wheel': 20, 'inserter': 10, 'transport-belt': 10}, [60]*4)
lay(g, L)
until(g, lambda: ghosts(g, 'lab') == 0, 10)
print(recipe(g, 1, 28, 'iron-gear-wheel', 200)); ask(g, -2, 28, iron_plate=40, copper_plate=30, copper_cable=20)
print(recipe(g, -12, 25, 'assembling-machine-1', 6))
print(research(g, 'fast-inserter'))
ask(g, 8, 50, automation_science_pack=20, logistic_science_pack=20)
run(g, 5); print(bridge(g), light(g)); print(stock(g))
