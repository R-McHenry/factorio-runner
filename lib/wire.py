"""Poles from the nearest standing pole to each place given.  wire.py X,Y ..."""
from cluster import *; from g import *; import sys, math, json
g=main(); P,C=stands(g); L=Layout()
poles_=json.loads(g.lua("local o={} for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{type='electric-pole',force='player'}) do o[#o+1]={p.position.x,p.position.y,p.name} end rcon.print(helpers.table_to_json(o))"))
for a in sys.argv[1:]:
    X,Y=map(float,a.split(',')); ps=sorted(poles_,key=lambda p:math.dist(p[:2],(X,Y)))
    big=int(g.lua("local e=game.surfaces.nauvis.find_entities_filtered{type='electric-pole',position={0,0},radius=1} rcon.print(#e)")) if 0 else 0
    # the first pole stands so that it covers the place
    ok=[(x,y) for x in range(int(X)-4,int(X)+5) for y in range(int(Y)-4,int(Y)+5) if abs(x+.5-X)<=3.4 and abs(y+.5-Y)<=3.4 and (x,y) not in C and (x,y) not in L.occ]
    q=ps[0]; c=min(ok,key=lambda o:math.dist((o[0]+.5,o[1]+.5),q[:2])); L.at('medium-electric-pole',*c); n=1
    while math.dist((c[0]+.5,c[1]+.5),q[:2])>8.9 and n<40:
        near=[(c[0]+i,c[1]+j) for i in range(-9,10) for j in range(-9,10) if math.hypot(i,j)<=8.9 and (c[0]+i,c[1]+j) not in C and (c[0]+i,c[1]+j) not in L.occ]
        c=min(near,key=lambda o:math.dist((o[0]+.5,o[1]+.5),q[:2])); L.at('medium-electric-pole',*c); n+=1
    print(a,'poles',n,'from',q)
print(L.paste(g))
