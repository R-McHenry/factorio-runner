from cluster import *; from g import *
g = main()
until(g, lambda: known(g, 'automation'), 5)
print(recipe(g, 1, 28, 'assembling-machine-1', 5))
until(g, lambda: have(g, 'assembling-machine-1')[0] >= 4, 4)
L = Layout()
cluster(L, -12, 28, ['automation-science-pack', 'assembling-machine-1', 'electric-mining-drill', 'transport-belt'],
        {'iron-plate': 30, 'copper-plate': 10, 'iron-gear-wheel': 20, 'electronic-circuit': 10}, [20, 5, 20, 200])
lay(g, L)
until(g, lambda: ghosts(g, 'assembling-machine-1') == 0, 4)
print(recipe(g, 1, 28, 'iron-gear-wheel', 60)); run(g, 3); print(autowire(g), stock(g))
