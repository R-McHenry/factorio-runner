"""Draws the raft with its sails."""
import sys; sys.argv=['x']
from isle import *
C={}; sym={"transport-belt":"b","underground-belt":"u","inserter":"i","fast-inserter":"f","medium-electric-pole":"+","pipe":"p","pipe-to-ground":"g","solar-panel":"S","thruster":"T","gun-turret":"G","asteroid-collector":"O","crusher":"X"}
for f in ("hull","sails","sails_pipes"):
    l=read_layout(f'{OUT}/{f}.fkp')
    for e in l.entities.values():
        for c in l.cells(CAT,e): C[tuple(c)]=sym.get(e.name,"A")
print("     x=-16")
for y in range(-13,29): print(f"{y:4d} "+"".join(C.get((x,y),'H' if -4<=x<=3 and -4<=y<=3 else '.') for x in range(-16,15)))
