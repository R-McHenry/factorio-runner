"""Third smelter line, the pole and oil-parts workshop."""
from hall import *; from g import *
g = main()
lay(g, (lambda L: L)(__import__('s16_line').make()))
print(ask(g, 18, 28, stone=30, coal=5))          # bricks
L = Layout()
cluster(L, -12, 50, ['pumpjack', 'medium-electric-pole', 'iron-stick', 'pipe'],
        {'steel-plate': 30, 'copper-plate': 10, 'iron-plate': 20, 'iron-gear-wheel': 20, 'electronic-circuit': 15, 'pipe': 20, 'iron-stick': 20}, [3, 60, 100, 100], chest='storage-chest')
lay(g, L)
for i in range(4): run(g, 2); 
print(bridge(g), light(g)); print(stock(g))
