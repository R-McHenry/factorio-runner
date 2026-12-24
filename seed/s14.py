from hall import *; from g import *
g = main()
L = line(18, n=12, ore_from_west=False)
L.path([(-39,85),(-39,16),(-39,16)], last=E)
L.ents[-1]['direction'] = E
L.at('underground-belt', -38, 16, d=E, type='input'); L.at('underground-belt', -35, 16, d=E, type='output'); L.path([(-34,16),(-34,17)], last=S)
L.belt(-5, 85, W, 34)
drills(L, 85, -5, -35)
print(evict(g, L)); lay(g, L)
g.lua("for _,b in pairs{'inserter','stone-furnace'} do end")
for i in range(3): run(g, 3); print(bridge(g), light(g)); print(stock(g))
