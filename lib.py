"""World model for the run: every entity ever placed, with overlap, pole wiring, power cover and a belt/pipe finder.
Cells follow the toolkit: 3x3 origin = middle, 2x2 origin = higher-x higher-y cell. An inserter faces the side it picks from."""
import sys, os, heapq, math, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fk.api import Catalog
from fk.terrain import load as _tl
HERE = os.path.dirname(os.path.abspath(__file__))
CAT = Catalog.load()
D = dict(N=(0, -1), E=(1, 0), S=(0, 1), W=(-1, 0)); OPP = dict(N='S', S='N', E='W', W='E')
RT = dict(N='E', E='S', S='W', W='N'); LT = {v: k for k, v in RT.items()}
IDX = dict(N=0, E=4, S=8, W=12)
REACH = {'small-electric-pole': 7.5, 'medium-electric-pole': 9, 'big-electric-pole': 32, 'substation': 18}
SUP = {'small-electric-pole': 2.5, 'medium-electric-pole': 3.5, 'big-electric-pole': 2, 'substation': 9}
SIZE2 = {'big-electric-pole', 'substation'}
POWERED = ('assembling', 'collector', 'inserter', 'electric-mining', 'lab', 'roboport', 'pumpjack', 'refinery', 'chemical', 'pump', 'beacon', 'electric-furnace', 'rocket-silo', 'centrifuge', 'radar', 'foundry', 'electromagnetic', 'turbine', 'solar', 'accumulator', 'steam-engine', 'big-mining', 'crusher', 'biochamber', 'cryogenic', 'recycler', 'agricultural')

def q(v):
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, (dict, list)): return "'" + json.dumps(v, separators=(',', ':'), sort_keys=True) + "'"
    return str(v)

class Clash(Exception): pass

class World:
    def __init__(s, ground=None):
        s.occ = {}; s.ents = {}; s.wires = []; s.cw = {}; s.poles = []; s.reserve = {}
        s.groups = {}; s.n = 0; s.variants = {}; s.done = set(); s.removed = []
        g = _tl(os.path.join(HERE, ground or 'ground.txt')); s.g = g
        s.block = set(g.blocking()) | set(g.cliffs)
        s.trees = set(g.trees)
        s.ore = {c: n for n, cs in g.resources.items() for c in cs}
    def cells(s, name, x, y, d='N'): return [tuple(c) for c in CAT.cells(name, (x, y), IDX[d])]
    def center(s, e):
        c = e['cells']; return (sum(a for a, _ in c) / len(c) + .5, sum(b for _, b in c) / len(c) + .5)
    def add(s, g, name, x, y, d='N', key=None, **a):
        cs = s.cells(name, x, y, d)
        for c in cs:
            if c in s.occ:
                o = s.occ[c]
                raise Clash(f'{g}: {name} {x},{y} {d} on {c}: {s.ents[o]["name"]} {s.ents[o]["x"]},{s.ents[o]["y"]} of {s.ents[o]["g"]}')
            if c in s.block and 'offshore' not in name: raise Clash(f'{g}: {name} {x},{y} on blocked ground {c}')
        s.n += 1; key = key or f'{g}/{s.n}'
        e = dict(key=key, g=g, name=name, x=x, y=y, d=d, a=a, cells=cs); s.ents[key] = e
        for c in cs: s.occ[c] = key
        s.groups.setdefault(g, []).append(key)
        if name in REACH: s._pole(e)
        return key
    def _pole(s, e, extra=1):
        """a new pole joins its nearest poles: the nearest of every separate net in reach, plus one more"""
        x, y = s.center(e); r = REACH[e['name']]; near = []
        for k in s.poles:
            p = s.ents[k]; px, py = s.center(p); dd = math.hypot(px - x, py - y)
            if dd <= min(r, REACH[p['name']]) + 1e-6: near.append((dd, k))
        near.sort(); s.cw.setdefault(e['key'], set()); n = 0
        for dd, k in near:
            if s.root(k) != s.root(e['key']): s.join(k, e['key'])
            elif n < extra and dd > 0 and len(s.cw[k]) < 5: s.join(k, e['key']); n += 1
        s.poles.append(e['key'])
    def root(s, k):
        seen = {k}; st = [k]
        while st:
            a = st.pop()
            for b in s.cw.get(a, ()):
                if b not in seen: seen.add(b); st.append(b)
        return min(seen)
    def join(s, a, b): s.cw.setdefault(a, set()).add(b); s.cw.setdefault(b, set()).add(a)
    def wire(s, a, b, col='red'): s.wires.append((col, a, b))
    def at(s, x, y): k = s.occ.get((x, y)); return s.ents[k] if k else None
    def rm(s, x0, y0, x1, y1):
        """forget what stands in a box (the plan orders it out)"""
        ks = {s.occ[c] for c in list(s.occ) if x0 <= c[0] <= x1 and y0 <= c[1] <= y1}
        for k in ks: s.rmkey(k)
        return len(ks)
    def rmkey(s, k):
        e = s.ents.pop(k)
        for c in e['cells']: s.occ.pop(c, None)
        s.groups[e['g']].remove(k)
        if k in s.poles:
            s.poles.remove(k)
            for b in s.cw.pop(k, ()): s.cw[b].discard(k)
        s.wires = [w for w in s.wires if k not in (w[1].split('.')[0], w[2].split('.')[0])]
    # power
    def unpowered(s, g=None):
        out = []; sup = set()
        for k in s.poles:
            p = s.ents[k]; x, y = s.center(p); r = SUP[p['name']]
            for cx in range(math.floor(x - r), math.ceil(x + r)):
                for cy in range(math.floor(y - r), math.ceil(y + r)): sup.add((cx, cy))
        for k in (s.groups[g] if g else s.ents):
            e = s.ents[k]
            if any(w in e['name'] for w in POWERED) and 'burner' not in e['name'] and 'offshore' not in e['name'] and not any(c in sup for c in e['cells']):
                out.append((e['name'], e['x'], e['y']))
        return out
    def nets(s):
        r = {}
        for k in s.poles: r.setdefault(s.root(k), []).append((s.ents[k]['x'], s.ents[k]['y']))
        return r
    def autopole(s, g, cand=None, pole='medium-electric-pole'):
        """greedy poles for what group g leaves unpowered, joined to what stands"""
        def sup(x, y): return {(cx, cy) for cx in range(x - 3, x + 4) for cy in range(y - 3, y + 4)}
        n = 0
        while True:
            todo = s.unpowered(g)
            if not todo: break
            tc = {c: i for i, (nm, x, y) in enumerate(todo) for k in [s.occ[(x, y)]] for c in s.ents[k]['cells']}
            cs = {(x + dx, y + dy) for (x, y) in tc for dx in range(-3, 4) for dy in range(-3, 4)}
            best = None; mypoles = [s.center(s.ents[k]) for k in s.poles]
            for c in cs:
                if c in s.occ or c in s.block or c in s.reserve: continue
                gain = len({tc[z] for z in sup(*c) if z in tc})
                dm = min((math.hypot(px - c[0] - .5, py - c[1] - .5) for px, py in mypoles), default=0)
                if dm < 1: continue
                sc = (dm <= 9, gain, -dm) if dm <= 9 else (False, -dm, gain)
                if best is None or sc > best[0]: best = (sc, c)
            if best is None: print('NO POLE SPOT', g, todo[:5]); break
            if not best[0][0]:   # too far: bridge from the nearest pole
                s.bridge(g, best[1]); 
            s.add(g, pole, *best[1]); n += 1
        s.connect(g); return n
    def connect(s, g, pole='medium-electric-pole'):
        """joins every net the group's poles left apart to the kit's net"""
        while True:
            main = s.root(s.poles[0]); far = [k for k in s.poles if s.root(k) != main]
            if not far: return
            M = [k for k in s.poles if s.root(k) == main]
            dd, k = min((math.dist(s.center(s.ents[a]), s.center(s.ents[b])), a) for a in far for b in M)
            e = s.ents[k]; s.bridge(g, (e['x'], e['y']), pole, near=M)
            if s.root(k) != main:
                m = min((p for p in s.poles if s.root(p) == s.root(s.poles[0])), key=lambda p: math.dist(s.center(s.ents[p]), s.center(e)))
                assert math.dist(s.center(s.ents[m]), s.center(e)) <= min(REACH[e['name']], REACH[s.ents[m]['name']]) + 1e-6; s.join(m, k)
    def bridge(s, g, to, pole='medium-electric-pole', step=8.9, near=None):
        x, y = to
        while True:
            root = s.root(s.poles[0])
            k = min([p for p in s.poles if near is None or s.root(p) == root], key=lambda k: math.hypot(s.center(s.ents[k])[0] - x - .5, s.center(s.ents[k])[1] - y - .5))
            px, py = s.center(s.ents[k]); dd = math.hypot(px - x - .5, py - y - .5)
            if dd <= 9: return
            best = None
            for cx in range(int(px) - 9, int(px) + 10):
                for cy in range(int(py) - 9, int(py) + 10):
                    if (cx, cy) in s.occ or (cx, cy) in s.block or (cx, cy) in s.reserve: continue
                    if math.hypot(cx + .5 - px, cy + .5 - py) > step: continue
                    d2 = math.hypot(cx - x, cy - y)
                    if best is None or d2 < best[0]: best = (d2, cx, cy)
            if best[0] >= dd - .5: raise Clash(f'bridge stuck at {px},{py} to {to}')
            s.add(g, pole, best[1], best[2])
    # belts
    def belt(s, g, pts, last=None, kind='transport-belt'):
        """a polyline of belts through corner cells; last = direction of the last cell"""
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            d = 'E' if x1 > x0 else 'W' if x1 < x0 else 'S' if y1 > y0 else 'N'
            x, y = x0, y0
            while (x, y) != (x1, y1): out.append((x, y, d)); x += D[d][0]; y += D[d][1]
        out.append((pts[-1][0], pts[-1][1], last or d))
        for x, y, d in out: s.add(g, kind, x, y, d)
    def path(s, g, a, da, b, db, kind='belt', maxug=5, avoid=(), pad=60, tier='', dry=False, ugcost=4):
        """A*: from cell a (first cell, leaving in any way but entered heading da) to b, whose last piece faces db"""
        belt = kind == 'belt'
        base = {'belt': tier + 'transport-belt', 'pipe': 'pipe'}[kind]; ug = {'belt': tier + 'underground-belt', 'pipe': 'pipe-to-ground'}[kind]
        if kind == 'pipe': maxug = 10 if maxug == 5 else maxug
        avoid = set(avoid)
        ends = {a, b}
        def free(c):
            if c in ends: return c not in s.occ
            return c not in s.occ and c not in s.block and c not in avoid and c not in s.reserve and not (belt and into(c)) and not (not belt and touch(c))
        def into(c):     # a standing belt that faces into c
            for d, (dx, dy) in D.items():
                k = s.occ.get((c[0] + dx, c[1] + dy))
                if k:
                    e = s.ents[k]
                    if ('belt' in e['name'] or 'splitter' in e['name']) and e['d'] == OPP[d] and e['a'].get('ug') != 'in': return True
            return False
        def touch(c):
            for d, (dx, dy) in D.items():
                n = (c[0] + dx, c[1] + dy)
                if n in ends: continue
                k = s.occ.get(n)
                if k and any(w in s.ents[k]['name'] for w in ('pipe', 'refinery', 'chemical', 'pumpjack', 'tank', 'exchanger', 'turbine', 'offshore', 'boiler', 'foundry', 'electromagnetic', 'cryo', 'engine')):
                    e = s.ents[k]
                    if e['name'] == 'pipe-to-ground' and e['d'] != OPP[d]: continue
                    return True
            return False
        x0, x1 = min(a[0], b[0]) - pad, max(a[0], b[0]) + pad; y0, y1 = min(a[1], b[1]) - pad, max(a[1], b[1]) + pad
        def h(c): return abs(c[0] - b[0]) + abs(c[1] - b[1])
        sts = [(a, q, 'g') for q in ('NESW' if da == '*' else (da,))]; pq = [(h(a), 0, q) for q in sts]; best = {q: 0 for q in sts}; prev = {}
        end = None
        while pq:
            f, c, cur = heapq.heappop(pq)
            if best.get(cur, 1e9) < c: continue
            (x, y), d, w = cur
            if (x, y) == b and w == 'g': end = cur; break
            # state 'g': standing on cell (x,y), entered heading d, its piece not yet laid
            for nd in ('N', 'E', 'S', 'W'):
                if nd == OPP[d]: continue
                n = (x + D[nd][0], y + D[nd][1])
                if not (x0 <= n[0] <= x1 and y0 <= n[1] <= y1): continue
                if free(n):
                    if n == b and nd == OPP[db]: pass
                    else:
                        t = (n, nd, 'g'); nc = c + 1 + (0.3 if nd != d else 0) + (0.2 if n in s.trees else 0)
                        if nc < best.get(t, 1e9): best[t] = nc; prev[t] = (cur, 's'); heapq.heappush(pq, (nc + h(n), nc, t))
                if nd == d:
                    for L in range(2, maxug + 1):
                        m = (x + D[d][0] * L, y + D[d][1] * L)
                        if not free(m) or m == b: continue
                        if any(s._sameug((x + D[d][0] * i, y + D[d][1] * i), d, ug) for i in range(1, L)): break
                        n = (m[0] + D[d][0], m[1] + D[d][1])
                        if not free(n): continue
                        if n == b and d == OPP[db]: continue
                        t = (n, d, 'g'); nc = c + L + 1 + ugcost
                        if nc < best.get(t, 1e9): best[t] = nc; prev[t] = (cur, L); heapq.heappush(pq, (nc + h(n), nc, t))
        if end is None: raise Clash(f'no path {g} {a}->{b}')
        seq = []; cur = end
        while cur in prev: p, how = prev[cur]; seq.append((p, how, cur)); cur = p
        seq.reverse(); out = []
        for p, how, c in seq:
            if how == 's': out.append((base, *p[0], c[1], {}))
            else:
                d = p[1]; out.append((ug, *p[0], d, dict(ug='in'))); out.append((ug, p[0][0] + D[d][0] * how, p[0][1] + D[d][1] * how, d, dict(ug='out')))
        out.append((base, *b, db, {}))
        if dry: return out
        for nm, x, y, d, a_ in out:
            if nm == 'pipe': s.add(g, nm, x, y)
            elif nm == 'pipe-to-ground': s.add(g, nm, x, y, OPP[d] if a_['ug'] == 'in' else d)   # its open end is where it faces
            else: s.add(g, nm, x, y, d, **a_)
        return len(out)
    def _sameug(s, c, d, ug):
        e = s.at(*c)
        return bool(e and e['name'] == ug and e['d'] in (d, OPP[d]))
    # output
    def flush(s):
        """write every group as it is now: what later stages take out stays in the earlier files"""
        for g in list(s.groups):
            if g != 'kit' and s.groups[g] and g not in s.done:
                s.write(g); s.done.add(g); u = s.unpowered(g)
                print(g, len(s.groups[g]), 'UNPOWERED ' + str(u) if u and not g.startswith('m_') else '')
        for n, L in s.variants.items(): open(os.path.join(HERE, 'out', n + '.fkp'), 'w').write('\n'.join(L) + '\n')
        s.variants = {}
    def write(s, g, others=True):
        """out/<g>.fkp: the group's entities, with every pole that stands and its wires"""
        L = [f'fkp 3 {g}']; keys = list(s.groups[g]); mine = set(keys)
        haspole = any(k in s.poles for k in keys)
        if haspole:      # the poles that stood before this group's last one
            last = max(i for i, k in enumerate(s.poles) if k in mine)
            keys = [k for k in s.poles[:last] if k not in mine] + keys
        ks = set(keys)
        for a in keys:
            for b in s.cw.get(a, ()):
                if a < b and b in ks: L.append(f'w 0 copper {a} {b}')
        for col, a, b in s.wires:
            if a.split('.')[0] in mine or b.split('.')[0] in mine:
                L.append(f'w {g} {col} {a} {b}')
                for z in (a.split('.')[0], b.split('.')[0]):
                    if z not in ks: ks.add(z); keys.append(z)
        nn = {l.split()[1] for l in L if l.startswith('w ') and l.split()[1] != '0'}
        L[1:1] = [f'net {n}' for n in sorted(nn)]
        for k in keys:
            e = s.ents[k]
            L.append(f"e {k} {e['name']} {e['x']},{e['y']}" + (f" {e['d']}" if e['d'] != 'N' else '') + ''.join(f' {n}={q(v)}' for n, v in sorted(e['a'].items())))
        open(os.path.join(HERE, 'out', g + '.fkp'), 'w').write('\n'.join(L) + '\n')
        return len(s.groups[g])
    def variant(s, g, new, change):
        """the same pieces written again with other settings: change(entity) gives the attributes that differ, or None"""
        L = [f'fkp 3 {new}']
        for k in s.groups[g]:
            e = s.ents[k]; c = change(e)
            if c is None: continue
            e['a'] = {**e['a'], **c}
            L.append(f"e {k} {e['name']} {e['x']},{e['y']}" + (f" {e['d']}" if e['d'] != 'N' else '') + ''.join(f' {n}={q(v)}' for n, v in sorted(e['a'].items())))
        s.variants[new] = L
    def bill(s, g):
        from collections import Counter
        return Counter({'splitter': 0, **{}}) + Counter(s.ents[k]['name'] for k in s.groups[g])
    def draw(s, x0, y0, x1, y1):
        ch = {'transport-belt': None, 'pipe': '+', 'pipe-to-ground': '%', 'medium-electric-pole': '|', 'requester-chest': 'R', 'passive-provider-chest': 'P', 'storage-chest': 'C'}
        for y in range(y0, y1 + 1):
            r = ''
            for x in range(x0, x1 + 1):
                e = s.at(x, y)
                if not e: r += '~' if (x, y) in s.block else ',' if (x, y) in s.ore else '.'
                elif e['name'].endswith('transport-belt'): r += dict(N='^', E='>', S='v', W='<')[e['d']]
                elif 'underground' in e['name']: r += dict(N='n', E=')', S='u', W='(')[e['d']]
                elif 'inserter' in e['name']: r += 'i'
                else: r += ch.get(e['name']) or e['name'][0].upper()
            print('%4d %s' % (y, r))

def limit(item, n, op='<'):
    return dict(connect_to_logistic_network=True, logistic_condition={"comparator": op, "constant": n, "first_signal": {"name": item, "type": "item"}})
def reqs(**it):
    return dict(request_filters={"sections": [{"index": 1, "filters": [{"index": i + 1, "name": k.replace('_', '-'), "quality": "normal", "comparator": "=", "count": c} for i, (k, c) in enumerate(it.items())]}]})
def filt(*items):
    return dict(use_filters=True, filters=[{"index": i + 1, "name": n, "quality": "normal", "comparator": "="} for i, n in enumerate(items)])
