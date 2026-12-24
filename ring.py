"""The ring: guns along the whole edge of what stands, 5 to 9 cells outside it, one about every 9 cells, inside the ports' reach."""
import sys, glob
sys.path[:0] = ['..', '.']
from fit import Site
from grow import rect
from fk.api import *
S = Site('s17'); S.trees = set(); S.allore = set(); base = set(S.taken); have = []
from grow import cells
lay = read_layout('out/s17.fkp'); built = cells(lay)
for f in glob.glob('guns*.txt'):
    if f == 'guns11.txt': continue
    have += [tuple(map(int, l.split(','))) for l in open(f)]
import re
have += [tuple(map(int, m)) for m in re.findall(r"GunTurret @\((-?\d+), (-?\d+)\)", open('noodle.fk').read())]
coarse = {(x//4, y//4) for x, y in built}
def d(cx, cy): return min((max(abs(cx-a), abs(cy-b)) for a in range(cx-4, cx+5) for b in range(cy-4, cy+5) if (a, b) in coarse), default=9)
o = []
NEST = [tuple(map(int, w.split(','))) for w in open('nests.txt').read().split() if ',' in w]      # lua/nestlist.lua: a gun within reach of a nest costs more robots than it saves
xs = [x for x, _ in coarse]; ys = [y for _, y in coarse]
cand = [(cx, cy) for cx in range(min(xs)-3, max(xs)+4) for cy in range(min(ys)-3, max(ys)+4) if d(cx, cy) == 2]
for cx, cy in cand:
    p = (cx*4+2, cy*4+2)
    if any((p[0]-a)**2 + (p[1]-b)**2 < 81 for a, b in have + o): continue
    if not any(abs(p[0]-a) < 50 and abs(p[1]-b) < 50 for a, b in S.ports): continue
    if any((p[0]-a)**2 + (p[1]-b)**2 < 45**2 for a, b in NEST): continue
    if S.free(p[0], p[1], (-1, -1, 0, 0), 0, True): o.append(p)
print(len(o))
open('guns11.txt', 'w').write("\n".join(f"{x},{y}" for x, y in o)+"\n")
open('guns11.fk', 'w').write('import GunTurret from "defence.fk"\n'+"".join(f"g{i} = GunTurret @({x}, {y})\n" for i, (x, y) in enumerate(o)))
write_layout(standing_layout(elaborate('guns11.fk')), 'out/guns11.fkp')
