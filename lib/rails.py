"""Rail geometry from the game itself (rails.json: each rail kind's two ends and signal places, read with
LuaEntity.get_rail_end). A track is a walk: `walk(start, pieces)`; `find(a, b)` the shortest piece list between two ends."""
import json, heapq, os
R = {}
for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rails.json'))):
    R.setdefault((r['n'], r['d']), r)
MOVES = {}      # heading in -> [(kind, dir, dx, dy of the entity centre, dx, dy, heading out, length, out signal rel)]
LEN = {'straight-rail': 2, 'curved-rail-a': 5.1, 'curved-rail-b': 4.4, 'half-diagonal-rail': 4.47}
for (n, d), r in R.items():
    e = r['ends']
    for i in (0, 1):
        a, b = e[i]['loc'], e[1-i]['loc']
        MOVES.setdefault((a[2]+8) % 16, []).append((n, d, r['x']-a[0], r['y']-a[1], b[0]-a[0], b[1]-a[1], b[2], LEN[n] if not (n == 'straight-rail' and d % 4) else 2.83,
              [e[1-i]['out_signal_location'][0]-a[0], e[1-i]['out_signal_location'][1]-a[1], e[1-i]['out_signal_location'][2]]))
def find(a, b, box=None, limit=200000):
    """a, b: (x, y, heading). -> list of moves"""
    import math
    q = [(0, 0, a, None)]; best = {a: 0}; back = {}; k = 0
    while q:
        f, _, s, _2 = heapq.heappop(q)
        if s == b:
            out = []
            while s != a: p, m = back[s]; out.append((p, m)); s = p
            return out[::-1]
        for m in MOVES.get(s[2], ()):
            t = (s[0]+m[4], s[1]+m[5], m[6])
            if box and not (box[0] <= t[0] <= box[2] and box[1] <= t[1] <= box[3]): continue
            c = best[s] + m[7] + (0.5 if 'curved' in m[0] else 0)
            if c < best.get(t, 1e9):
                best[t] = c; back[t] = (s, m); k += 1
                if k > limit: return None
                heapq.heappush(q, (c + math.hypot(t[0]-b[0], t[1]-b[1]), k, t, None))
    return None
class Track:
    """rails of one drawing: laid once each, with signals by the place a train leaves a rail"""
    def __init__(self): self.rails = {}; self.sig = {}
    def lay(self, a, b, **kw):
        p = find(a, b, **kw)
        assert p, ('no way', a, b)
        for s, m in p: self.rails[m[0], s[0]+m[2], s[1]+m[3], m[1]] = 1
        return p
    def signal(self, p, i, kind='rail-signal'):
        """at the far end of piece i of path p, on the right of a train going that way"""
        s, m = p[i]; self.sig[s[0]+m[8][0], s[1]+m[8][1]] = (kind, m[8][2])
    def put(self, L):
        for (n, x, y, d) in self.rails: L.add(n, x, y, d, w=0)
        for (x, y), (k, d) in self.sig.items(): L.add(k, x, y, d, 1, 1)
