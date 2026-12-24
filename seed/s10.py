"""First ore on a belt: the west roboport, ten burner drills with coal in them and one electric drill on iron, one on coal."""
from hall import *; from g import *
g = main()
L = Layout(); L.at('roboport', -44, 20, 4, 4); lay(g, L); run(g, 1); print(autowire(g))
L = Layout(); L.belt(36, 57, W, 36+36+1); L.belt(-37, 57, N, 57-16); L.belt(-37, 14, N, 11); L.belt(-37,2,N,10); L.at('transport-belt',-37,15,d=N); L.at('electric-mining-drill', 35, 54, 3, 3, S)
print(L.bill()); lay(g, L)
L = line(0, n=3); L.belt(-60, -2, E, 22); L.at('electric-mining-drill', -41, -5, 3, 3, S)
fuel = [dict(id=dict(name='coal', quality='normal'), items=dict(in_inventory=[dict(inventory=1, stack=0, count=8)]))]
for i in range(5):
    L.at('burner-mining-drill', -50-2*i, -4, 2, 2, S, items=fuel); L.at('burner-mining-drill', -50-2*i, -1, 2, 2, N, items=fuel)
lay(g, L)
run(g, 3); print(autowire(g)); print(stock(g)); print(show(g, -62,-10,0,30))
