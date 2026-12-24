from hall import *; from g import *; from oil import *
g = main()
print(recipe(g,-12,25,'small-electric-pole',20)); ask(g,-12,28,iron_plate=30,copper_plate=10,iron_gear_wheel=20,electronic_circuit=10,wood=10,copper_cable=10)
print(decon(g,-5,-14,-3,-13)); 
L=Layout(); L.path([(-1,-12),(-1,-4),(-6,-4)],last=W); L.at('fast-inserter',-3,-3,d=N); L.at('fast-inserter',-5,-3,d=N); print(L.paste(g))
until(g, lambda: have(g,'small-electric-pole')[0]>=10, 4)
print(recipe(g,-12,25,'assembling-machine-1',6)); ask(g,-12,28,iron_plate=30,copper_plate=10,iron_gear_wheel=20,electronic_circuit=10)
P,C=stands(g); near=[p for p in P if abs(p[0]+12)<30 and abs(p[1]-50)<25]
print([p for p in near][:30])
L=Layout()
for i,(x,y) in enumerate([(-12,50),(-9,50),(-12,47),(-15,50),(-12,53)]): L.ents.append(dict(name='assembling-machine-1',position=dict(x=x+.5,y=y+.5),entity_number=i+1))
alive=set(float(x) for x in g.lua("local o={} for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{type='electric-pole'}) do o[#o+1]=p.position.x*1000+p.position.y end rcon.print(table.concat(o,' '))").split())
near=[p for p in near if p[0]*1000+p[1] in alive]
new=poles(L,'small-electric-pole',off=C|KEEP,standing=near); print(new,L.unpowered)
M=Layout(); M.ents=[e for e in L.ents if 'pole' in e['name']]; M.wires=L.wires; print(M.paste(g)); run(g,.5); print(autowire(g)); run(g,4); print(stock(g))
