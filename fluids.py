"""Which pipes hang together in drawings, and what each machine puts in or takes out there: a net with two fluids, or an end that meets nothing, is said."""
from lib import *
DN = {"N": 0, "E": 4, "S": 8, "W": 12, None: 0}; ST = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
def nets(*lays, quiet=()):
    E = []
    for L in lays:
        for k, (n, ax, ay, d, kw, cs) in L.e.items():
            if not CAT.has_fluid_boxes(n): continue
            x0, y0 = min(c[0] for c in cs), min(c[1] for c in cs); w, h = max(c[0] for c in cs) - x0 + 1, max(c[1] for c in cs) - y0 + 1
            r = kw.get("recipe")
            for b in CAT.fluid_boxes_at(n, x0 + w / 2, y0 + h / 2, DN[d], r):
                if n in ("assembling-machine-1",) or (n == "assembling-machine-2" and not b.fluid): continue
                E.append((n, (x0, y0), b, r))
    top = list(range(len(E)))
    def root(i):
        while top[i] != i: i = top[i]
        return i
    ends = {}
    for i, (n, p, b, r) in enumerate(E):
        for c in b.conns:
            if c.type == "normal": ends.setdefault((tuple(c.tile), c.dir), []).append(i)
    met = set()
    for i, (n, p, b, r) in enumerate(E):
        for c in b.conns:
            if c.type == "normal":
                for j in ends.get((tuple(c.target), (c.dir + 8) % 16), []): top[root(i)] = root(j); met.add(i)
            else:
                s = ST[c.dir]
                for q in range(1, c.reach + 1):
                    t = (c.tile[0] + s[0] * q, c.tile[1] + s[1] * q)
                    hit = [j for j, (n2, p2, b2, _) in enumerate(E) if n2 == n and p2 == t]
                    hit = [j for j in hit if any(c2.type == "underground" and c2.dir == (c.dir + 8) % 16 for c2 in E[j][2].conns)]
                    if hit: top[root(i)] = root(hit[0]); met.add((i, "u")); break
                else: print("  ug alone at", c.tile)
    G = {}
    for i in range(len(E)): G.setdefault(root(i), []).append(i)
    out = []
    for g in G.values():
        fl = {E[i][2].fluid for i in g if E[i][2].fluid}
        for i in g:
            if E[i][0] == "offshore-pump": fl.add("water")
            if E[i][0] == "pumpjack": fl.add("crude-oil")
        m = [(E[i][0], E[i][1], E[i][2].production, E[i][3]) for i in g if E[i][0] not in ("pipe", "pipe-to-ground")]
        cells = [E[i][1] for i in g if E[i][0] in ("pipe", "pipe-to-ground")]
        if len(fl) > 1: print("  MIXED", fl, cells[:6], m[:6])
        if len(g) == 1 and E[g[0]][2].fluid: print("  open", E[g[0]][0], E[g[0]][1], E[g[0]][2].fluid)
        out.append((sorted(fl), len(cells), len(m), {q[2] for q in m}))
    print("  nets:", [(",".join(f), c, m, "/".join(sorted(x))) for f, c, m, x in out if c])
