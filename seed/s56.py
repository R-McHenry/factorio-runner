"""The east half of the coal field, in block (3,2): drills in pairs on a provider chest, robots carry the coal to the loading chests of block (2,2) (requests in requests.json).
s56.py [go]"""
from cluster import *; from g import *; import sys, json
g=main(); P,C=stands(g); L=Layout()
F={tuple(q) for q in json.loads(g.lua("local o={} for _,r in pairs(game.surfaces.nauvis.find_entities_filtered{name='coal',area={{428,100},{456,175}}}) do o[#o+1]={math.floor(r.position.x),math.floor(r.position.y)} end rcon.print(helpers.table_to_json(o))"))}
n=0
for x in (436,443):
    for r,y in enumerate(range(117,172,3)):
        hit=False
        for dx,d in ((0,E),(4,W)):
            c=[(x+dx+i,y+j) for i in range(3) for j in range(3)]
            if sum((x+dx+i,y+j) in F for i in range(-1,4) for j in range(-1,4))<14 or any(q in C or q in L.occ for q in c): continue
            L.at('electric-mining-drill',x+dx,y,3,3,d=d); n+=1; hit=True
        if hit and (x+3,y+1) not in C: L.at('passive-provider-chest',x+3,y+1,bar=9)
        if r%2==0 and (x+3,y) not in C and (x+3,y) not in L.occ: L.at('medium-electric-pole',x+3,y)
print(n,'drills',L.clash[:3],L.bill(),'on',[c for c in L.occ if c in C][:3])
if 'go' in sys.argv: print(L.paste(g)); print(autowire(g))
