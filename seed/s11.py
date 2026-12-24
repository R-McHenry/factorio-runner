from hall import *; from g import *
g = main()
L = Layout()
cluster(L, -2, 50, ['inserter', 'iron-gear-wheel', 'stone-furnace', 'electronic-circuit'], {'iron-plate': 30, 'iron-gear-wheel': 15, 'electronic-circuit': 10, 'copper-cable': 12, 'stone': 10}, [60, 80, 20, 60], hand='fast-inserter')
lay(g, L)
L = Layout(); drills(L, -2, -42, -48); L.at('electric-mining-drill', -41, -1, 3, 3, N); lay(g, L)
L = Layout(); L.at('electric-mining-drill', 32, 54, 3, 3, S); lay(g, L)
ask(g, -12, 28, iron_plate=30, copper_plate=10, iron_gear_wheel=20, electronic_circuit=10)
print(bridge(g)); run(g, 5); print(stock(g))
