"""The kit's reactor on the lake: compiled by the toolkit's router. Writes out/plant.fkp"""
import os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.dirname(H)]
from fk.api import *
force(research="none"); cat=Catalog.load()
g=read_terrain(H+"/ground.txt"); st=read_reading(H+"/kit.json")
off=set(g.blocking())|set(g.cliffs)|set(g.trees)
for e in st.layout.entities.values(): off|=set(st.layout.cells(cat,e))
d=elaborate(H+"/plant.fk"); base=standing_layout(d)
off-={tuple(c) for e in base.entities.values() for c in base.cells(cat,e)}
t=asks(d); r=route(d,base,t,options=Options(keep_off=frozenset(off)))
j=judge(d,r.layout,t,routed=r); print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code,f.where,f.msg)
w=place_wires(d,r.layout,keep_off=off)
lay,poles,ports=join_standing(w.layout,st)
c=place_poles(lay,pole="medium-electric-pole",standing=poles,keep_off=off)
print(c.findings)
write_layout(merge(lay,c.layout),H+"/out/plant.fkp")
