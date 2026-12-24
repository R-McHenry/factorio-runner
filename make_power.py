"""The kit's reactor plant, as fk help start describes it. Needs a reading of the kit's game (stands.json) and the ground."""
import os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(H))
from fk.api import *
force(research="none")
cat=Catalog.load()
g=read_terrain(H+"/ground.txt"); st=read_reading(H+"/stands.json")
off=set(g.blocking())|g.cliffs|g.trees|{c for v in g.rocks.values() for c in v}
for e in st.layout.entities.values(): off|=set(st.layout.cells(cat,e))
d=elaborate(H+"/plant.fk"); t=asks(d)
r=route(d,standing_layout(d),t,options=Options(keep_off=off))
j=judge(d,r.layout,t,routed=r); print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code,f.where,f.msg)
w=place_wires(d,r.layout,keep_off=off)
l,poles,ports=join_standing(w.layout,st)
c=place_poles(l,pole="medium-electric-pole",standing=poles,keep_off=off)
for f in c.findings: print(f)
write_layout(merge(l,c.layout),H+"/out/plant.fkp")
