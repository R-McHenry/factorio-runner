"""The nearest pair of poles between the main net and a dark one near X,Y is bridged with medium poles.  join.py X,Y ..."""
from cluster import *; from g import *; import sys, math, json
g=main(); P,C=stands(g); L=Layout()
Q=json.loads(g.lua("local s=game.surfaces.nauvis local o={} for _,p in pairs(s.find_entities_filtered{type='electric-pole',force='player'}) do o[#o+1]={p.position.x,p.position.y,p.name,p.electric_network_id} end rcon.print(helpers.table_to_json(o))"))
cnt={}
for q in Q: cnt[q[3]]=cnt.get(q[3],0)+1
M=max(cnt,key=cnt.get)
for a in sys.argv[1:]:
    X,Y=map(float,a.split(',')); near=min((q for q in Q if q[3]!=M),key=lambda q:math.dist(q[:2],(X,Y))); D=[q for q in Q if q[3]==near[3]]; A=[q for q in Q if q[3]==M and math.dist(q[:2],near[:2])<120]
    p,q=min(((p,q) for p in D for q in A),key=lambda z:math.dist(z[0][:2],z[1][:2])); d=math.dist(p[:2],q[:2]); print('from',q,'to',p,round(d,1))
    k=int(d//7.5)
    for i in range(1,k+1):
        x=q[0]+(p[0]-q[0])*i/(k+1); y=q[1]+(p[1]-q[1])*i/(k+1)
        c=min(((int(x)+a_,int(y)+b_) for a_ in range(-3,4) for b_ in range(-3,4) if (int(x)+a_,int(y)+b_) not in C),key=lambda c:math.dist(c,(x-.5,y-.5))); L.at('medium-electric-pole',*c)
    if k==0: print(g.lua("local s=game.surfaces.nauvis local a=s.find_entities_filtered{type='electric-pole',position={%f,%f}}[1] local b=s.find_entities_filtered{type='electric-pole',position={%f,%f}}[1] local w=defines.wire_connector_id.pole_copper rcon.print('wire '..tostring(a.get_wire_connector(w,true).connect_to(b.get_wire_connector(w,true))))"%(p[0],p[1],q[0],q[1])))
print(L.paste(g) if L.ents else '')
