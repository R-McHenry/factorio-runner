"""Draws a Vulcanus drawing on its ground: campmap.py FILE x0 y0 x1 y1"""
import sys; a=sys.argv; sys.argv=['x']
from make_vulcan import *
l=read_layout(f"{OUT}/{a[1]}.fkp"); x0,y0,x1,y1=map(int,a[2:6])
sym={"transport-belt":"b","inserter":"i","fast-inserter":"i","medium-electric-pole":"+","pipe":"p","pipe-to-ground":"g","solar-panel":"S","foundry":"F","steam-turbine":"T","roboport":"R","electric-mining-drill":"D","steel-chest":"c","storage-chest":"c","requester-chest":"q","passive-provider-chest":"v","offshore-pump":"O","chemical-plant":"C","assembling-machine-2":"A","rocket-silo":"Z","electric-furnace":"E"}
C={tuple(c):sym.get(e.name,"?") for e in l.entities.values() for c in l.cells(CAT,e)}
print("     "+"".join(str(x//10%10) if x%10==0 else " " for x in range(x0,x1+1)))
for y in range(y0,y1+1): print(f"{y:4d} "+"".join(C.get((x,y),"~" if (x,y) in hard else "r" if (x,y) in rock else "s" if (x,y) in calc else ".") for x in range(x0,x1+1)))
