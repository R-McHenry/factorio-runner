"""The rail grid: one-way streets, 96 apart. Line i of the vertical streets stands at X0+96i and runs north (i even)
or south (i odd); line j of the level streets at Y0+96j and runs east (j even) or west (j odd). With an even number of
lines each way the outer ring is a round trip, so every place can be reached from every other.
Street coordinates: s along the way of travel from the node, u to its right (cells from the middle of the track)."""
from rails import *; from bp import *
P = 96; X0, Y0 = 137, -95
S0, S1, S2, S3 = 17, 31, 55, 69      # a siding leaves at S0, runs beside the street from S1 to S2 and is back at S3
STOP = 52
OFF = 4
def vx(i): return X0 + P*i
def hy(j): return Y0 + P*j
def vdir(i): return N if i % 2 == 0 else S
def hdir(j): return E if j % 2 == 0 else W
class Seg:
    """the street between two nodes: ('v', i, j) from line j to j+1 on column i; ('h', i, j) from column i to i+1 on row j"""
    def __init__(s, kind, i, j):
        s.kind, s.i, s.j = kind, i, j
        if kind == 'v': s.d = vdir(i); s.o = (vx(i), hy(j+1) if s.d == N else hy(j))
        else: s.d = hdir(j); s.o = (vx(i) if s.d == E else vx(i+1), hy(j))
    def at(s, a, u=0):
        dx, dy = VEC[s.d]; rx, ry = -dy, dx          # right of the way of travel
        return (s.o[0] + dx*a + rx*u, s.o[1] + dy*a + ry*u)
    def loc(s, a, u=0): return (*s.at(a, u), s.d)
def rot(d, k): return (d + 4*k) % 16
class Yard:
    """rails, signals, stops and street poles of a set of streets"""
    def __init__(self): self.T = Track(); self.L = Layout(); self.segs = {}; self.stations = []; self.poles = {}
    def seg(self, kind, i, j): return self.segs.setdefault((kind, i, j), Seg(kind, i, j))
    def streets(self):
        T = self.T
        for g in self.segs.values():
            p = T.lay(g.loc(13), g.loc(P-13))
            for i, (s, m) in enumerate(p):
                a = 13 + 2*(i+1)
                if a in (S1, S2): T.signal(p, i)
                if a == P-13: T.signal(p, i, 'rail-chain-signal')
            for a in (40, 71): self.pole(g.at(a, 2))
        nodes = {}
        for g in self.segs.values():
            a, b = (g.i, g.j), (g.i, g.j+1) if g.kind == 'v' else (g.i+1, g.j)
            if g.d in (N, W): a, b = b, a
            nodes.setdefault(a, {}).setdefault('out', []).append(g); nodes.setdefault(b, {}).setdefault('in', []).append(g)
        for (i, j), io in nodes.items():
            for a in io.get('in', ()):
                for b in io.get('out', ()):
                    p = T.lay(a.loc(P-13), b.loc(13), box=(vx(i)-14, hy(j)-14, vx(i)+14, hy(j)+14)); T.signal(p, len(p)-1)
            for sx in (-1, 1):
                for sy in (-1, 1): self.pole((vx(i)+10*sx, hy(j)+10*sy))
        self.nodes = nodes
    def pole(self, c): self.poles[c] = 1
    def station(self, kind, i, j, side, name, limit=1, stop=True, train=True):
        """side: 1 the block on the right of the way of travel, -1 the one on the left. -> the station's frame"""
        g = self.seg(kind, i, j); T = self.T
        p = T.lay(g.loc(S0), g.loc(S1, OFF*side)); T.signal(p, len(p)-1)
        p = T.lay(g.loc(S1, OFF*side), g.loc(S2, OFF*side)); T.signal(p, len(p)-1)
        T.lay(g.loc(S2, OFF*side), g.loc(S3))
        x, y = g.at(STOP, OFF*side + 2)
        if stop: self.L.add('train-stop', x, y, g.d, 2, 2, station=name, manual_trains_limit=limit)
        st = Station(g, side, name); self.stations.append(st); return st
    def out(self):
        L = self.L; self.T.put(L)
        for x, y in self.poles: L.add('big-electric-pole', x, y, 0, 2, 2)
        P_ = [(e['position']['x'], e['position']['y'], e['entity_number']) for e in L.ents if e['name'] == 'big-electric-pole']
        import math
        for a in range(len(P_)):
            near = sorted((math.dist(P_[a][:2], P_[b][:2]), b) for b in range(len(P_)) if b != a)
            for d, b in near[:4]:
                if d <= 32 and (a < b or a not in [x for _, x in sorted((math.dist(P_[b][:2], P_[c][:2]), c) for c in range(len(P_)) if c != b)[:4]]): L.wires.append([P_[a][2], 5, P_[b][2], 5])
        return L
class Station:
    def __init__(self, g, side, name): self.g, self.side, self.name = g, side, name
    def cell(self, a, u):
        """the cell a along the platform and u into the block from the siding's edge (u=0 is the row of hands)"""
        x, y = self.g.at(a + .5, self.side*(OFF + 1.5 + u)); import math
        return math.floor(x), math.floor(y)
    def wagons(self):
        """the 'a' of the twelve wagon cells, front wagon first"""
        return [[STOP - 8 - k for k in range(6)], [STOP - 15 - k for k in range(6)]]
    @property
    def inward(self):
        """the way from the track into the block"""
        return (self.g.d + (4 if self.side > 0 else 12)) % 16
def block(i, j):
    """the block between columns i, i+1 and rows j, j+1: its sides as (kind, i, j, side) and its corner"""
    r = {}
    for nm, kind, a, b in (('N','h',i,j), ('S','h',i,j+1), ('W','v',i,j), ('E','v',i+1,j)):
        g = Seg(kind, a, b); mid = g.at(48, 10); cx, cy = vx(i)+48, hy(j)+48; other = g.at(48, -10)
        side = 1 if abs(mid[0]-cx)+abs(mid[1]-cy) < abs(other[0]-cx)+abs(other[1]-cy) else -1
        r[nm] = (kind, a, b, side)
    r['o'] = (vx(i), hy(j)); return r
def box_segs(i0, j0, i1, j1):
    """the streets round and between blocks i0..i1, j0..j1 (inclusive)"""
    return [('v', i, j) for i in range(i0, i1+2) for j in range(j0, j1+1)] + [('h', i, j) for i in range(i0, i1+1) for j in range(j0, j1+2)]
