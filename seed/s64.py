"""More coal: single drills wherever three by three cells of the field are still free, each on a provider chest. s64.py [go]"""
from cluster import *; from g import *; import sys, json
g=main(); P,C=stands(g); L=Layout()
F={tuple(q) for q in json.loads(g.lua("local o={} for _,r in pairs(game.surfaces.nauvis.find_entities_filtered{name='coal',area={{380,90},{460,176}}}) do o[#o+1]={math.floor(r.position.x),math.floor(r.position.y)} end rcon.print(helpers.table_to_json(o))"))}
R={tuple(q) for q in json.loads(g.lua("local o={} for _,r in pairs(game.surfaces.nauvis.find_entities_filtered{type={'straight-rail','curved-rail-a','curved-rail-b','half-diagonal-rail'},area={{380,90},{460,176}}}) do local b=r.bounding_box for x=math.floor(b.left_top.x)-1,math.ceil(b.right_bottom.x) do for y=math.floor(b.left_top.y)-1,math.ceil(b.right_bottom.y) do o[#o+1]={x,y} end end end rcon.print(helpers.table_to_json(o))"))}
free=lambda c: c not in C and c not in L.occ and c not in R
S=[]
for x in range(384,452):
    for y in range(95,172):
        c=[(x+i,y+j) for i in range(3) for j in range(3)]
        if all(free(q) for q in c):
            v=sum((x+i,y+j) in F for i in range(-1,4) for j in range(-1,4))
            if v>=10: S.append((-v,x,y))
n=0
for v,x,y in sorted(S):
    c=[(x+i,y+j) for i in range(3) for j in range(3)]
    if not all(free(q) for q in c): continue
    for d,cx,cy in ((E,x+3,y+1),(W,x-1,y+1),(N,x+1,y-1),(8,x+1,y+3)):
        if free((cx,cy)): break
    else: continue
    L.at('electric-mining-drill',x,y,3,3,d=d); L.at('passive-provider-chest',cx,cy,bar=9); n+=1
    for p in ((x-1,y-1),(x+3,y-1),(x-1,y+3),(x+3,y+3),(x+3,y),(x-1,y),(x+3,y+2)):
        if free(p): L.at('medium-electric-pole',*p); break
print(n,'drills',L.bill(),L.clash[:3])
if 'go' in sys.argv: print(L.paste(g)); print(autowire(g))
