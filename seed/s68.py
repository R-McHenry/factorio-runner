"""The west stone field (4.7 million, x -84..-54, y 259..287): a chain of roboports and big poles from the city's edge, drills in pairs on provider chests; robots carry the stone. s68.py [go]"""
from cluster import *; from g import *; import sys, json
g=main(); P,C=stands(g); L=Layout()
F={tuple(q) for q in json.loads(g.lua("local o={} for _,r in pairs(game.surfaces.nauvis.find_entities_filtered{name='stone',area={{-100,240},{-30,300}}}) do o[#o+1]={math.floor(r.position.x),math.floor(r.position.y)} end rcon.print(helpers.table_to_json(o))"))}
W_={tuple(q) for q in json.loads(g.lua("local o={} for _,t in pairs(game.surfaces.nauvis.find_tiles_filtered{area={{-110,225},{160,300}},collision_mask='water_tile'}) do o[#o+1]={t.position.x,t.position.y} end rcon.print(helpers.table_to_json(o))")) or []}
free=lambda c: c not in C and c not in L.occ and c not in W_
def near(name,x,y,w):
    for r in range(0,14):
        for a in range(-r,r+1):
            for b in range(-r,r+1):
                if max(abs(a),abs(b))==r and all(free((x+a+i,y+b+j)) for i in range(w) for j in range(w)): L.at(name,x+a,y+b,w,w); return x+a,y+b
for x in (104,60,16,-28): print('port',near('roboport',x,256,4))
for x in range(140,-60,-24): near('big-electric-pole',x,252,2)
n=0
for x in range(-83,-55,7):
    for r,y in enumerate(range(259,285,3)):
        hit=False
        for dx,d in ((0,E),(4,W)):
            c=[(x+dx+i,y+j) for i in range(3) for j in range(3)]
            if sum((x+dx+i,y+j) in F for i in range(-1,4) for j in range(-1,4))<12 or not all(free(q) for q in c): continue
            L.at('electric-mining-drill',x+dx,y,3,3,d=d); n+=1; hit=True
        if hit: L.at('passive-provider-chest',x+3,y+1)
        if r%2==0 and free((x+3,y)): L.at('medium-electric-pole',x+3,y)
near('roboport',-50,274,4)
for y in (257,): 
    for x in range(-80,-50,7): 
        if free((x,y)): L.at('medium-electric-pole',x,y)
print(n,'drills',L.clash[:3],L.bill())
if 'go' in sys.argv: print(L.paste(g)); print(autowire(g))
