"""Layouts as blueprints: a list of entities at absolute cells, given to the game as a blueprint string and
built as ghosts, as a player pastes a blueprint.  Everything in this run goes through `Layout.paste`."""
import json, zlib, base64, sys
sys.path.insert(0, '/home/runner/factorio-toolkit')
from fk.facts import catalog as _c

N, E, S, W = 0, 4, 8, 12
VEC = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
SIZE = {}

class Layout:
    def __init__(self):
        self.ents = []; self.occ = {}; self.wires = []; self.clash = []
    def add(self, name, x, y, d=0, w=1, h=1, **kw):
        """x, y: the CENTRE of the entity, as the game has it. w, h: its size as it stands (for the clash check)."""
        e = dict(name=name, position=dict(x=x, y=y)); e.update(kw)
        if d: e['direction'] = d
        self.ents.append(e); e['entity_number'] = len(self.ents)
        if w:
            for cx in range(int(round(x - w/2)), int(round(x + w/2))):
                for cy in range(int(round(y - h/2)), int(round(y + h/2))):
                    if (cx, cy) in self.occ: self.clash.append((cx, cy, name, self.occ[cx, cy]))
                    self.occ[cx, cy] = name
        return e
    def at(self, name, cx, cy, w=1, h=1, d=0, **kw):
        """cx, cy: the upper left cell."""
        return self.add(name, cx + w/2, cy + h/2, d, w, h, **kw)
    def belt(self, x, y, d, n=1, tier='transport-belt'):
        """n belts from cell x, y on in direction d; returns the cell after the last."""
        dx, dy = VEC[d]
        for i in range(n): self.at(tier, x + dx*i, y + dy*i, d=d)
        return x + dx*n, y + dy*n
    def path(self, pts, tier='transport-belt', last=None):
        """belts along corner points (inclusive); the last belt faces `last` or goes on straight."""
        cells = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            sx = (b[0] > a[0]) - (b[0] < a[0]); sy = (b[1] > a[1]) - (b[1] < a[1])
            assert not (sx and sy), (a, b)
            c = a
            while c != b: c = (c[0]+sx, c[1]+sy); cells.append(c)
        inv = {v: k for k, v in VEC.items()}
        for i, c in enumerate(cells):
            if i+1 < len(cells): d = inv[cells[i+1][0]-c[0], cells[i+1][1]-c[1]]
            elif last is not None: d = last
            self.at(tier, c[0], c[1], d=d)
    def merge(self, o, dx=0, dy=0):
        m = {}
        for e in o.ents:
            f = json.loads(json.dumps(e)); f['position']['x'] += dx; f['position']['y'] += dy
            f['entity_number'] = len(self.ents) + 1; m[e['entity_number']] = f['entity_number']; self.ents.append(f)
        for w in o.wires: self.wires.append([m[w[0]], w[1], m[w[2]], w[3]])
        for (x, y), n in o.occ.items():
            k = (x+dx, y+dy)
            if k in self.occ: self.clash.append((*k, n, self.occ[k]))
            self.occ[k] = n
    def json(self, **kw):
        b = dict(item='blueprint', version=562954248388608, entities=self.ents, **{'snap-to-grid': dict(x=2, y=2), 'absolute-snapping': True})
        b.update(kw)
        if self.wires: b['wires'] = self.wires
        return dict(blueprint=b)
    def string(self, **kw):
        return '0' + base64.b64encode(zlib.compress(json.dumps(self.json(**kw)).encode())).decode()
    def bill(self):
        t = {}
        for e in self.ents: t[e['name']] = t.get(e['name'], 0) + 1
        return dict(sorted(t.items(), key=lambda a: -a[1]))
    def paste(self, g, surface='nauvis', free=False, **kw):
        """ghosts for robots; free=True (benches only) revives them at once."""
        s = self.string(**kw)
        for i in range(0, len(s), 60000):
            g.lua(("BP=BP or '' " if i else "BP='' ") + f"BP=BP..'{s[i:i+60000]}'")
        return g.lua(f"""local inv=game.create_inventory(1) local st=inv[1] local r=st.import_stack(BP) BP=nil
local s=game.surfaces['{surface}']
local L=st.build_blueprint{{surface=s,force='player',position={{0,0}},build_mode=defines.build_mode.forced,skip_fog_of_war=false}}
local n=st.get_blueprint_entity_count() local got,bad=#L,0
if {str(free).lower()} then for p=1,4 do for _,e in pairs(L) do if e.valid and e.type=='entity-ghost' then local a,b=e.silent_revive{{raise_revive=false}} end end end
 for _,e in pairs(L) do if e.valid and e.type=='entity-ghost' then bad=bad+1 end end end
inv.destroy() rcon.print('import '..r..' entities '..n..' ghosts '..got..' left '..bad)""").strip()

POWERED = ('assembling-machine', 'inserter', 'drill', 'lab', 'chemical-plant', 'oil-refinery', 'pumpjack', 'electric-furnace', 'roboport', 'beacon', 'radar', 'turbine', 'steam-engine', 'solar', 'accumulator', 'laser', 'small-lamp', 'rocket-silo', 'crusher', 'combinator')
POLE = {'small-electric-pole': (2.5, 7.5, 1), 'medium-electric-pole': (3.5, 9, 1), 'big-electric-pole': (2, 32, 2), 'substation': (9, 18, 2)}
def dims(e):
    from math import inf
    n = e['name']; cat = dims.cat
    w, h = cat.size(n)
    if e.get('direction', 0) in (4, 12) and w != h: w, h = h, w
    return w, h
dims.cat = _c.Catalog.load() if hasattr(_c, 'Catalog') else None

def poles(L, kind='medium-electric-pole', off=(), standing=(), box=None, spare=0.0):
    """Greedy poles so that every powered entity of L is supplied and the poles are one net (with `standing`
    [(x, y, kind)] centres of poles that stand, which are put into the layout too so that the wires join them)."""
    import math
    area, reach, size = POLE[kind]
    blocked = set(L.occ) | set(off)
    need = []
    for e in L.ents:
        if any(p in e['name'] for p in POWERED) and 'burner' not in e['name']:
            w, h = dims(e); need.append((e['position']['x'], e['position']['y'], w/2, h/2))
    P = [(x, y, k) for x, y, k in standing]
    own = [(e['position']['x'], e['position']['y'], e['name']) for e in L.ents if e['name'] in POLE]
    P += own
    def sup(px, py, n, a): return abs(px-n[0]) < a + n[2] - .01 and abs(py-n[1]) < a + n[3] - .01
    left = {i for i, n in enumerate(need) if not any(sup(p[0], p[1], n, POLE[p[2]][0]) for p in P)}
    cand = {}
    if box is None and not L.occ: box = (min(int(n[0]) for n in need)-8, min(int(n[1]) for n in need)-8, max(int(n[0]) for n in need)+9, max(int(n[1]) for n in need)+9)
    if box is None:
        xs = [c[0] for c in L.occ]; ys = [c[1] for c in L.occ]; box = (min(xs)-1, min(ys)-1, max(xs)+2, max(ys)+2)
        if P and P[0:len(standing)]:
            q = min(P[:len(standing)], key=lambda p: max(box[0]-p[0], p[0]-box[2], 0) + max(box[1]-p[1], p[1]-box[3], 0))
            box = (min(box[0], int(q[0])-2), min(box[1], int(q[1])-2), max(box[2], int(q[0])+2), max(box[3], int(q[1])+2))
    off_c = size/2
    from collections import defaultdict
    grid = defaultdict(list)
    for i in left: grid[int(need[i][0])//8, int(need[i][1])//8].append(i)
    def free(cx, cy): return all((cx+i, cy+j) not in blocked for i in range(size) for j in range(size))
    r = int((area+3)//8)+1
    for cx in range(box[0], box[2]):
        for cy in range(box[1], box[3]):
            if not free(cx, cy): continue
            px, py = cx+off_c, cy+off_c
            s = {i for gx in range(int(px)//8-r, int(px)//8+r+1) for gy in range(int(py)//8-r, int(py)//8+r+1) for i in grid.get((gx, gy), ()) if sup(px, py, need[i], area)}
            cand[cx, cy] = s
    def dist(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
    def rch(a, b): return min(POLE[a[2]][1], POLE[b[2]][1])
    new = []
    def put(c):
        p = (c[0]+off_c, c[1]+off_c, kind); P.append(p); new.append(p)
        for i in range(size):
            for j in range(size): blocked.add((c[0]+i, c[1]+j))
        gone = cand.get(c, set()) & left; left.difference_update(gone)
        for d in [d for d in cand if abs(d[0]-c[0]) < size and abs(d[1]-c[1]) < size]: del cand[d]
    while left:
        best = max(cand, key=lambda c: (len(cand[c] & left), any(dist((c[0]+off_c, c[1]+off_c, kind), p) <= rch((0,0,kind), p) for p in P), -abs(c[0])-abs(c[1])), default=None)
        if best is None or not cand[best] & left: break
        put(best)
    L.unpowered = [need[i] for i in left]
    # join the parts (a union kept up as poles are added)
    par = list(range(len(P))); XY = [(p[0], p[1]) for p in P]; RC = [POLE[p[2]][1] for p in P]; cellmap = {}
    def f(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    G_ = 32
    def link(i):
        x, y = XY[i]; gx, gy = int(x)//G_, int(y)//G_
        for u in (gx-1, gx, gx+1):
            for v in (gy-1, gy, gy+1):
                for j in cellmap.get((u, v), ()):
                    if math.hypot(x-XY[j][0], y-XY[j][1]) <= min(RC[i], RC[j]) + 1e-6: par[f(i)] = f(j)
        cellmap.setdefault((gx, gy), []).append(i)
    for i in range(len(P)): link(i)
    dead = set()
    for _ in range(1500):
        roots = [f(i) for i in range(len(P))]; cnt = {}
        for r in roots: cnt[r] = cnt.get(r, 0)+1
        if len(cnt) <= 1: break
        main = max(cnt, key=cnt.get); others = [r for r in cnt if r != main and r not in dead]
        if not others: break
        r0 = min(others, key=cnt.get); J = [j for j in range(len(P)) if roots[j] != r0]
        a, b = min(((i, min(J, key=lambda j: (XY[i][0]-XY[j][0])**2+(XY[i][1]-XY[j][1])**2)) for i in range(len(P)) if roots[i] == r0), key=lambda q: dist(P[q[0]], P[q[1]]))
        A, B = P[a], P[b]
        rr = min(reach, POLE[A[2]][1]); ir = int(rr)+1
        ok = [(int(A[0])+i, int(A[1])+j) for i in range(-ir, ir+1) for j in range(-ir, ir+1) if dist((int(A[0])+i+off_c, int(A[1])+j+off_c), A) <= rr and free(int(A[0])+i, int(A[1])+j)]
        k = min(ok, key=lambda k: dist((k[0]+off_c, k[1]+off_c), B)) if ok else None
        if k is None or dist((k[0]+off_c, k[1]+off_c), B) >= dist(A, B): dead.add(r0); continue
        put(k); par.append(len(par)); XY.append((P[-1][0], P[-1][1])); RC.append(POLE[kind][1]); link(len(P)-1)
    L.pole_parts = len({f(i) for i in range(len(P))}) if P else 0
    num = {}
    for e in L.ents:
        if e['name'] in POLE: num[e['position']['x'], e['position']['y']] = e['entity_number']
    for x, y, k in standing:
        if (x, y) not in num: num[x, y] = L.add(k, x, y, w=0)['entity_number']
    for x, y, k in new: num[x, y] = L.add(k, x, y, 0, size, size)['entity_number']
    # wires: a tree, and one loop per pole at most
    E = sorted((dist(P[i], P[j]), i, j) for i in range(len(P)) for j in range(i) if dist(P[i], P[j]) <= rch(P[i], P[j]) + 1e-6)
    par = list(range(len(P))); deg = [0]*len(P)
    def f(i):
        while par[i] != i: i = par[i]
        return i
    for d, i, j in E:
        if f(i) != f(j) or (deg[i] < 2 and deg[j] < 2):
            par[f(i)] = f(j); deg[i] += 1; deg[j] += 1
            L.wires.append([num[P[i][0], P[i][1]], 5, num[P[j][0], P[j][1]], 5])
    return new
