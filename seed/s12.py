from hall import *; from g import *
g = main()
L = Layout()
for y in (12, 16): L.at('electric-mining-drill', -67, y, 3, 3, E); L.at('storage-chest', -64, y+1)
lay(g, L); run(g, .5)
L = Layout(); drills(L, -2, -48, -60, sides=(-1,)); drills(L,-2,-42,-48,sides=(1,)); 
for x in (29, 38): L.at('electric-mining-drill', x, 54, 3, 3, S)
L.belt(38,57,W,2)
lay(g, L)
lay(g, line(0, n=12)); 
print(recipe(g, 5-7, 47, 'iron-gear-wheel', 80))
for i in range(4): run(g, 3); print(stock(g))
print(bridge(g))
