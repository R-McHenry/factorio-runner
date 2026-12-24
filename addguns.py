"""More guns: python addguns.py FILE x,y x,y ...: free places near those, written to FILE.txt and a layout out/FILE.fkp that robots set (trees ordered out)"""
import sys, glob
sys.path[:0] = ['..', '.']
from fit import Site
from grow import rect
from fk.api import *
name, near = sys.argv[1], sys.argv[2:]
S = Site('s16'); S.trees = set(); S.allore = set()
for f in glob.glob('guns*.txt'):
    for l in open(f):
        x, y = map(int, l.split(',')); S.taken |= rect(x-1, y-1, x, y)
o = []
for q in near:
    try: o.append(S.fit((-1,-1,0,0), tuple(map(int, q.split(','))), 1, r=15))
    except SystemExit as e: print(e)
open(name+'.txt','w').write("\n".join(f"{x},{y}" for x,y in o)+"\n")
open(name+'.fk','w').write('import GunTurret from "defence.fk"\n'+"".join(f"g{i} = GunTurret @({x}, {y})\n" for i,(x,y) in enumerate(o)))
l = standing_layout(elaborate(name+'.fk')); write_layout(l, f'out/{name}.fkp'); print(o)
