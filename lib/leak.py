"""Which pipes of a drawing hang together, and which filtered pumps feed or drain each group: two fluids in one group that is no bus are a mistake seen before it is built."""
D = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
def groups(b, cells):
    owner, ports, up = {}, {}, {}
    def find(a):
        while up[a] != a: a = up[a]
        return a
    for e in b.ents:
        n, d = e["name"], e.get("direction", 0)
        if n not in ("pipe", "pipe-to-ground", "storage-tank", "pump"): continue
        cs = cells(e); k = e["entity_number"]; x0, y0 = min(c[0] for c in cs), min(c[1] for c in cs)
        if n == "pipe": P = [((x0, y0), (x0+dx, y0+dy)) for dx, dy in D.values()]
        elif n == "pipe-to-ground": P = [((x0, y0), (x0+D[d][0], y0+D[d][1]))]
        elif n == "storage-tank": P = [((x0, y0), (x0, y0-1)), ((x0, y0), (x0-1, y0)), ((x0+2, y0+2), (x0+2, y0+3)), ((x0+2, y0+2), (x0+3, y0+2))] if d in (0, 8) else [((x0+2, y0), (x0+2, y0-1)), ((x0+2, y0), (x0+3, y0)), ((x0, y0+2), (x0, y0+3)), ((x0, y0+2), (x0-1, y0+2))]
        else: P = []
        if n != "pump": up[k] = k
        for c in cs: owner[c] = e
        ports[k] = P
    for k, P in ports.items():
        for own, to in P:
            o = owner.get(to)
            if o and o["name"] != "pump" and any(t == own and f == to for f, t in ports[o["entity_number"]]): up[find(k)] = find(o["entity_number"])
    pt = {}
    for e in b.ents:      # undergrounds: nearest partner facing back
        if e["name"] == "pipe-to-ground":
            (x, y), = cells(e); dx, dy = D[e.get("direction", 0)]
            for i in range(1, 11):
                o = owner.get((x-dx*i, y-dy*i))
                if o and o["name"] == "pipe-to-ground" and D[o.get("direction", 0)] == (-dx, -dy): up[find(e["entity_number"])] = find(o["entity_number"]); break
            else: print("  !! underground without partner", x, y)
    G = {}
    for e in b.ents:
        if e["entity_number"] in up: G.setdefault(find(e["entity_number"]), dict(at=cells(e)[0], n=0, takes=[], gives=[]))["n"] += 1
    for e in b.ents:
        if e["name"] == "pump":
            cs = cells(e); dx, dy = D[e.get("direction", 0)]; head = max(cs, key=lambda c: c[0]*dx+c[1]*dy); tail = min(cs, key=lambda c: c[0]*dx+c[1]*dy)
            for c, w in (((head[0]+dx, head[1]+dy), "gives"), ((tail[0]-dx, tail[1]-dy), "takes")):
                o = owner.get(c)
                if o and o["entity_number"] in up: G[find(o["entity_number"])][w].append(e.get("fluid_filter", "any"))
    return list(G.values())
