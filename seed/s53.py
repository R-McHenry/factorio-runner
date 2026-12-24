"""The north copper field (21 million, x 446-494, y -153..-107), outside the streets: drills in pairs on a provider chest, robots carry the ore 40 tiles to the loading chests of block (3,0).
s53.py [go] [COLUMNS]"""
from cluster import *; from g import *; import sys, json
g=main(); P,C=stands(g); L=Layout()
F={tuple(q) for q in json.loads(g.lua("local o={} for _,r in pairs(game.surfaces.nauvis.find_entities_filtered{name='copper-ore',area={{440,-160},{500,-100}}}) do o[#o+1]={math.floor(r.position.x),math.floor(r.position.y)} end rcon.print(helpers.table_to_json(o))"))}
n=0
for x in range(449,490,7):
    for r,y in enumerate(range(-112,-152,-3)):
        hit=False
        for dx,d in ((0,E),(4,W)):
            c=[(x+dx+i,y+j) for i in range(3) for j in range(3)]
            if sum((x+dx+i,y+j) in F for i in range(-1,4) for j in range(-1,4))<14 or any(q in C or q in L.occ for q in c): continue
            L.at('electric-mining-drill',x+dx,y,3,3,d=d); n+=1; hit=True
        if hit and (x+3,y+1) not in C: L.at('passive-provider-chest',x+3,y+1,bar=9)
        if r%2==0 and (x+3,y) not in C and (x+3,y) not in L.occ: L.at('medium-electric-pole',x+3,y)
print(n,'drills',L.clash[:3],L.bill(),'on',[c for c in L.occ if c in C][:3])
if 'go' in sys.argv: print(L.paste(g)); print(autowire(g))
