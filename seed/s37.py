"""Stone for the city: 28 drills on the field west of the seed, a belt to the first street, 24 furnaces for brick,
and a loading station on the street's west side: front wagon stone, rear wagon brick ('L stone+stone-brick')."""
from cluster import *; from g import *; from blocks import *; from rails import *; import json, sys
from busblock import *
g=main(); T='transport-belt'
def taken(box): return {tuple(c) for c in json.loads(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{%d,%d},{%d,%d}},force={'player'}}) do if e.type~='construction-robot' and e.type~='logistic-robot' then local b=e.bounding_box for x=math.floor(b.left_top.x+.05),math.ceil(b.right_bottom.x-.05)-1 do for y=math.floor(b.left_top.y+.05),math.ceil(b.right_bottom.y-.05)-1 do o[#o+1]={x,y} end end end end for _,t in pairs(game.surfaces.nauvis.find_tiles_filtered{area={{%d,%d},{%d,%d}},collision_mask='water_tile'}) do o[#o+1]={t.position.x,t.position.y} end rcon.print(helpers.table_to_json(o))"%(box*2)))}
def row(L,y,x0,x1,C):
    """a belt east along y, under what stands (four cells at most)"""
    x=x0; start=x0; out=[]
    while x<=x1:
        if (x+1,y) in C and x<x1:
            e=x+1
            while (e,y) in C: e+=1
            if e-x-1>4: raise ValueError((y,x,e))
            out.append((start,x-1)); out.append(('ug',x,e)); x=e+1; start=x
        else: x+=1
    out.append((start,x1))
    for o in out:
        if o[0]=='ug': L.at('underground-belt',o[1],y,d=E,type='input'); L.at('underground-belt',o[2],y,d=E,type='output')
        elif o[1]>=o[0]: L.path([(o[0],y),(o[1],y)],T,E)
print(decon(g,-84,4,-54,30,['gun-turret'])); run(g,1,stop=False)
C=taken((-90,0,136,100)); L=Layout()
f={tuple(p) for p in json.loads(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='stone',area={{-100,-10},{-40,40}}}) do o[#o+1]={math.floor(e.position.x),math.floor(e.position.y)} end rcon.print(helpers.table_to_json(o))"))}
xs=[x for x,_ in f]; print('stone',len(f),min(xs),max(xs)); n=0; c1,c2=-75,-68; bot=30
for c in (-82,c1,c2):
    for y in range(5,27,3):
        for x,d in ((c-3,E),(c+1,W)):
            if sum((x+i,y+j) in f for i in range(3) for j in range(3))<4 or any((x+i,y+j) in C for i in range(3) for j in range(3)): continue
            L.at('electric-mining-drill',x,y,3,3,d); n+=1
# the way east: the row with the fewest things in it
best=None
for R in range(73,82):
    try: M=Layout(); row(M,R,-55,89,C); k=len([e for e in M.ents if 'under' in e['name']]); best=min(best or (99,0),(k,R))
    except ValueError: pass
k,R=best; print('row',R,'hops',k//2,'drills',n)
L.path([(-82,5),(-82,bot),(c2-1,bot)],T,E); L.path([(c1,5),(c1,bot-1)],T,S); L.path([(c2,5),(c2,R),(-56,R)],T,E); row(L,R,-55,89,C)
L.at('splitter',90,R-1,1,2,E)
L.path([(91,R-1),(91,48),(128,48),(128,57)],T); L.path([(91,R),(94,R),(94,61)],T,N)
# coal
c=47; m=0
k_={tuple(p) for p in json.loads(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='coal',area={{10,50},{70,90}}}) do o[#o+1]={math.floor(e.position.x),math.floor(e.position.y)} end rcon.print(helpers.table_to_json(o))"))}
def fit(c): return [(x,y,d) for y in range(59,72,3) for x,d in ((c-3,E),(c+1,W)) if sum((x+i,y+j) in k_ for i in range(3) for j in range(3))>=4 and not any((x+i,y+j) in C|set(L.occ) for i in range(3) for j in range(3))]
c=max((c for c in range(28,56) if not any((c,y) in C|set(L.occ) for y in range(57,72))),key=lambda c:len(fit(c)))
for x,y,d in fit(c)[:8]: L.at('electric-mining-drill',x,y,3,3,d); m=max(m,y+2)
print('coal column',c,len(fit(c)))
L.path([(c,m),(c,57)],T,N) if False else None
L.path([(c,m),(c,58),(c+1,58)],T,E); C2=C|set(L.occ); row(L,58,c+2,93,C2-{(94,58)}); L.path([(94,58),(94,59)],T,S)
# brick
L.path([(94,60),(119,60)],T,E)
for i in range(12):
    x=95+2*i
    L.at('inserter',x,59,d=S); L.at('stone-furnace',x,57,2,2); L.at('inserter',x,56,d=S)
    L.at('inserter',x,61,d=N); L.at('stone-furnace',x,62,2,2); L.at('inserter',x,64,d=N)
L.path([(95,55),(125,55),(125,67),(128,67),(128,59)],T); L.path([(95,65),(124,65)],T,E)
b=Block(-1,1); w,inn=b.cells('E'); dx,dy=VEC[inn]
for cs in w:
    for x,y in cs: x,y=b.c(x,y); L.at('fast-inserter',x,y,d=inn); L.at('iron-chest',x+dx,y+dy); L.at('fast-inserter',x+2*dx,y+2*dy,d=inn)
L.at('roboport',74,70 if R<68 else 62,4,4)
print('clash',L.clash[:9],'on',[q for q in L.occ if q in C][:9],L.bill())
if 'go' in sys.argv:
    lay(g,L); Y=Yard(); Y.station(*block(-1,1)['E'],'L stone+stone-brick'); O=Y.out(); print('siding',O.clash,O.bill()); print(O.paste(g))
    # brick and stone for the robots
    L=Layout(); L.at('fast-inserter',126,58,d=W); L.at('passive-provider-chest',127,58); L.at('fast-inserter',127,50,d=E); L.at('passive-provider-chest',126,50); lay(g,L)
