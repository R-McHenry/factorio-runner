"""First workshop and two robot-fed smelters for the kit's ore."""
from cluster import *; from g import *
g = main()
L = Layout()
cluster(L, -2, 28, ['iron-gear-wheel', 'stone-furnace', 'electronic-circuit', None], {'iron-plate': 20, 'copper-cable': 12, 'stone': 20}, [60, 9, 40, 0])
print(g.lua("rcon.print(game.forces.player.recipes['electronic-circuit'].enabled, game.forces.player.recipes['stone-furnace'].enabled)"))
lay(g, L)
S = Layout(); smelter(S, 8, 28, 'iron-ore'); smelter(S, 18, 28, 'copper-ore', 15); lay(g, S)
run(g, 1.5); print(autowire(g)); print(stock(g))
