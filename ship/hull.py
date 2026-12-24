"""A drawing board for a space platform: pieces by their top left cell, belts and pipes laid by a small router, floor only under what stands.
   out: a blueprint (the game's own string), which is what the bench builds and what the run pastes."""
import base64, heapq, json, zlib
N, E, S, W = 0, 4, 8, 12; NE, SE, SW, NW = 2, 6, 10, 14
STEP = {N: (0, -1), E: (1, 0), S: (0, 1), W: (-1, 0)}; BACK = {N: S, S: N, E: W, W: E}
SIZE = {"railgun-turret": (3, 5), "rocket-turret": (3, 3), "gun-turret": (2, 2), "laser-turret": (2, 2), "substation": (2, 2), "medium-electric-pole": (1, 1), "thruster": (4, 5), "cargo-bay": (4, 4), "beacon": (3, 3),
        "foundry": (5, 5), "cryogenic-plant": (5, 5), "chemical-plant": (3, 3), "assembling-machine-3": (3, 3), "crusher": (2, 3), "asteroid-collector": (3, 3), "fusion-reactor": (6, 6), "fusion-generator": (3, 5),
        "storage-tank": (3, 3), "turbo-splitter": (2, 1), "pump": (1, 2), "electromagnetic-plant": (4, 4), "accumulator": (2, 2), "solar-panel": (3, 3), "nuclear-reactor": (5, 5), "rocket-silo": (9, 9), "roboport": (4, 4)}
MODS = {"beacon": 1}
class Hull:
    def __init__(s, name, hub=True):
        s.name, s.ents, s.cell, s.tiles, s.hole = name, [], {}, set(), set()
        if hub: s.block(-4, -4, 8, 8, "hub")
        s.net = {}; s.open = {}; s.port = {}; s.spans = {}; s.legs = {}
    def block(s, x, y, w, h, what, floor=True):
        for i in range(x, x + w):
            for j in range(y, y + h):
                if (i, j) in s.cell: raise SystemExit(f"{s.name}: {what} at {x},{y} on {s.cell[i, j]} ({i},{j})")
                if (i, j) in s.hole: raise SystemExit(f"{s.name}: {what} at {x},{y} on the hole {i},{j}")
                s.cell[i, j] = what
                if floor: s.tiles.add((i, j))
    def put(s, name, x, y, d=N, q="legendary", mods=None, fuel=None, **k):
        """name at its top left cell; the size turns with d. k: blueprint fields as they are"""
        w, h = SIZE.get(name, (1, 1)); w, h = (h, w) if d in (E, W) else (w, h)
        if name == "asteroid-collector":            # its mouth row stands over nothing
            for i in range(3):
                for j in range(3):
                    if (i, j)[d in (N, S)] == (0 if d in (N, W) else 2): s.cell[x + i, y + j] = "mouth"
                    else: s.block(x + i, y + j, 1, 1, name)
        else: s.block(x, y, w, h, name)
        e = dict(name=name, position=dict(x=x + w / 2, y=y + h / 2), quality=q)
        if d: e["direction"] = d
        if mods:
            inv = MODS.get(name, 4); n = 0; items = []
            for m, c in mods: items.append(dict(id=dict(name=m, quality="legendary"), items=dict(in_inventory=[dict(inventory=inv, stack=n + i) for i in range(c)]))); n += c
            e["items"] = items
        if fuel: e["items"] = [dict(id=dict(name=fuel[0]), items=dict(in_inventory=[dict(inventory=1, stack=0, count=fuel[1])]))]
        e.update(k); s.ents.append(e); return e
    def hand(s, x, y, d, want=None, cond=None, q="legendary", name="stack-inserter", keep=None):
        """a hand on cell x,y that carries towards d. want: item or items it takes; cond: (item, '<', n) read from the hub's store"""
        k = {}
        if want: want = [want] if isinstance(want, str) else want; k |= dict(use_filters=True, filters=[dict(index=i + 1, name=w, quality="normal", comparator="=") for i, w in enumerate(want)])
        if cond: k["control_behavior"] = dict(connect_to_logistic_network=True, logistic_condition=dict(first_signal=dict(name=cond[0]), comparator=cond[1], constant=cond[2]))
        if keep: k["override_stack_size"] = keep
        return s.put(name, x, y, BACK[d], q, **k)      # an inserter's direction is where it picks up
    def belt(s, *pts, name="turbo-transport-belt"):
        """belts through the corner cells pts; the last cell faces on as the leg before it. (x, y, d) as the last point sets its way out"""
        cells = []; last = None
        for a, b in zip(pts, pts[1:]):
            if (a[0], a[1]) == (b[0], b[1]): last = N if len(b) < 3 else b[2]; continue
            dx, dy = (b[0] > a[0]) - (b[0] < a[0]), (b[1] > a[1]) - (b[1] < a[1]); d = [k for k, v in STEP.items() if v == (dx, dy)][0]
            x, y = a[0], a[1]
            while (x, y) != (b[0], b[1]): cells.append((x, y, d)); x += dx; y += dy
            last = d
        e = pts[-1]; cells.append((e[0], e[1], e[2] if len(e) > 2 else last))
        for x, y, d in cells: s.put(name, x, y, d, "normal")
    def dive(s, x, y, d, n, name="turbo-underground-belt"):
        """underground: in at x,y heading d, out n cells on; the span wants floor (a dive does not cross empty space)"""
        dx, dy = STEP[d]; s.floor(min(x, x + n * dx), min(y, y + n * dy), max(x, x + n * dx), max(y, y + n * dy)); s.put(name, x, y, d, "normal", type="input"); s.put(name, x + n * dx, y + n * dy, d, "normal", type="output")
    def split(s, x, y, d): return s.put("turbo-splitter", x, y, d, "normal")
    # ---- pipes: cells of one fluid; a pipe may not lie beside another fluid's pipe or a port not its own
    def pipes(s, fluid, cells):
        for x, y in cells: s.put("pipe", x, y, N, "normal"); s.net[x, y] = fluid; s.open[x, y] = set(STEP)
    def pdive(s, fluid, x, y, d, n):
        """pipe-to-ground pair: mouth at x,y looking back against d, the other n cells on looking along d"""
        dx, dy = STEP[d]; s.floor(min(x, x + n * dx), min(y, y + n * dy), max(x, x + n * dx), max(y, y + n * dy)); s.put("pipe-to-ground", x, y, BACK[d], "normal"); s.put("pipe-to-ground", x + n * dx, y + n * dy, d, "normal"); s.net[x, y] = fluid; s.net[x + n * dx, y + n * dy] = fluid
        s.open[x, y] = {BACK[d]}; s.open[x + n * dx, y + n * dy] = {d}
        for i in range(n + 1): s.spans.setdefault((x + i * dx, y + i * dy), set()).add(d in (N, S))
    def ports(s, x, y, w, h, d, fluid, cells):
        """a machine's own pipe ends: cells are the cells just outside it as measured from its middle when it faces north"""
        cx, cy = x + w / 2, y + h / 2; out = []
        for px, py in cells:
            for _ in range(d // 4): px, py = -py, px
            c = (int(cx + px - .5), int(cy + py - .5)) if (cx + px - .5) == int(cx + px - .5) else (round(cx + px - .5), round(cy + py - .5))
            way = [k for k, (dx, dy) in STEP.items() if x <= c[0] + dx < x + w and y <= c[1] + dy < y + h][0]     # from the cell into the machine
            s.port[c, way] = fluid; out.append((c, way))
        return out
    def fits(s, c, dirs, fluid):
        """may a piece open on these sides stand on c without touching another fluid"""
        for d in dirs:
            if s.port.get((c, d), fluid) != fluid: return False
            n = (c[0] + STEP[d][0], c[1] + STEP[d][1])
            if n in s.net and BACK[d] in s.open[n] and s.net[n] != fluid: return False
        return True
    def join(s, fluid, *ends, box=(-25, -10, 27, 60), new=3.0, avoid=()):
        """ties machine ends (lists from ports(), or a plain cell) into one net of the fluid, nearest way first; dives where it must"""
        def cost(c): return 1 if c in s.tiles else new
        def free(c): return c not in s.cell and c not in s.hole and c not in avoid and box[0] <= c[0] <= box[2] and box[1] <= c[1] <= box[3]
        ends = list(ends); have = [("cell", c) for c in s.net if s.net[c] == fluid and len(s.open[c]) == 4]
        if not have:
            e = ends.pop(0); have = [("port", p) for p in e] if isinstance(e, list) else [("bare", e)]
        while ends:
            goals = {}
            for i, e in enumerate(ends):
                for p in (e if isinstance(e, list) else [(e, None)]): goals[p[0]] = (i, p[1])
            Q, best, came, n = [], {}, {}, 0
            for k, v in have:
                if k == "port": (c, way) = v; st = ((c[0] + STEP[way][0], c[1] + STEP[way][1]), BACK[way])
                elif k == "bare": st = (v, None); s.pipes(fluid, [v]) if v not in s.cell else None
                else: st = (v, None)
                best[st] = 0; n += 1; Q.append((0, n, st))
            heapq.heapify(Q); end = None
            while Q:
                c0, _, st = heapq.heappop(Q)
                if c0 > best[st]: continue
                (x, y), m = st
                if st in came and (x, y) in goals and (m is None or m == goals[x, y][1]): end = st; break
                mine, lines, z = set(), set(), st                      # what this very way already stands on
                while z in came:
                    prev, how = came[z]; mine.add(z[0])
                    if how != "p":
                        mine.add(how[0]); lines |= {(how[0][0] + STEP[how[1]][0] * i, how[0][1] + STEP[how[1]][1] * i, how[1] in (N, S)) for i in range(how[2] + 1)}
                    z = prev
                for d, (dx, dy) in STEP.items():
                    if m is not None and m != d: continue
                    t = (x + dx, y + dy)
                    if not free(t) or t in mine:
                        continue
                    if s.fits(t, STEP, fluid):
                        s2, c2 = (t, None), c0 + cost(t)
                        if c2 < best.get(s2, 1e9): best[s2] = c2; came[s2] = (st, "p"); n += 1; heapq.heappush(Q, (c2, n, s2))
                    if s.fits(t, [BACK[d]], fluid) and (d in (N, S)) not in s.spans.get(t, ()) and (*t, d in (N, S)) not in lines:
                        c2 = c0 + cost(t)
                        for L in range(1, 11):
                            u = (t[0] + L * dx, t[1] + L * dy)
                            if u in s.hole or u in avoid or not (box[0] <= u[0] <= box[2] and box[1] <= u[1] <= box[3]) or (d in (N, S)) in s.spans.get(u, ()) or (*u, d in (N, S)) in lines: break
                            c2 += .3 + (cost(u) - 1)
                            if L > 1 and free(u) and u not in mine and s.fits(u, [d], fluid):
                                s3 = (u, d); c3 = c2 + 2.5
                                if c3 < best.get(s3, 1e9): best[s3] = c3; came[s3] = (st, (t, d, L)); n += 1; heapq.heappush(Q, (c3, n, s3))
            if end is None: raise SystemExit(f"{s.name}: no way for {fluid} to {sorted(goals)}")
            i = goals[end[0]][0]; st = end; laid = []
            while st in came:
                prev, how = came[st]
                if how == "p": s.pipes(fluid, [st[0]]); laid.append(st[0])
                else: s.pdive(fluid, *how[0], how[1], how[2])
                st = prev
            ends.pop(i); have = [("cell", c) for c in s.net if s.net[c] == fluid and len(s.open[c]) == 4] + [h for h in have if h[0] == "port" and h[1][0] not in s.cell]     # a machine does not pass fluid on: only the first end gives from all its mouths
    def power(s, reach=14, far=28, box=(-24, -26, 24, 60), skip=("pipe", "hub")):
        """substations where floor and room allow until every piece that wants power is covered"""
        want = {}
        for i, e in enumerate(s.ents):
            nme = e["name"]
            if any(k in nme for k in ("inserter", "beacon", "foundry", "plant", "assembling", "crusher", "collector", "turret", "reactor", "generator", "pump", "solar", "silo", "roboport")) and nme not in ("gun-turret", "rocket-turret"): want[i] = (e["position"]["x"], e["position"]["y"])
        subs = [(e["position"]["x"], e["position"]["y"]) for e in s.ents if e["name"] == "substation"]
        cover = lambda c, p: abs(c[0] - p[0]) < reach and abs(c[1] - p[1]) < reach
        left = {i for i, p in want.items() if not any(cover(c, p) for c in subs)}
        spots = [(x, y) for x in range(box[0], box[2]) for y in range(box[1], box[3]) if all((x + i, y + j) not in s.cell and (x + i, y + j) not in s.hole for i in (0, 1) for j in (0, 1)) and any((x + i, y + j) in s.tiles for i in range(-1, 3) for j in range(-1, 3))]
        def put(q):
            nonlocal spots, left
            s.put("substation", *q); c = (q[0] + 1, q[1] + 1); subs.append(c); left = {i for i in left if not cover(c, want[i])}; spots = [p for p in spots if abs(p[0] - q[0]) > 1 or abs(p[1] - q[1]) > 1]
        bare = lambda q: sum((q[0] + i, q[1] + j) not in s.tiles for i in (0, 1) for j in (0, 1))
        while left:
            q = max(spots, key=lambda q: sum(cover((q[0] + 1, q[1] + 1), want[i]) for i in left) - .5 * bare(q))
            if not any(cover((q[0] + 1, q[1] + 1), want[i]) for i in left): print("no power for", [s.ents[i]["name"] + str(want[i]) for i in left]); break
            put(q)
        near = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
        while True:                                       # then one net of them all
            main, todo = [subs[0]], subs[1:]; grew = True
            while grew:
                grew = [c for c in todo if any(near(c, m) <= far ** 2 for m in main)]; main += grew; todo = [c for c in todo if c not in grew]
            if not todo: break
            ok = [q for q in spots if any(near((q[0] + 1, q[1] + 1), m) <= far ** 2 for m in main)]
            put(min(ok, key=lambda q: (max(far ** 2, min(near((q[0] + 1, q[1] + 1), c) for c in todo)), bare(q))))
    # ---- what comes out
    def floor(s, x0, y0, x1, y1): s.tiles |= {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1) if (x, y) not in s.hole}
    def islands(s):
        todo, out = set(s.tiles), []
        while todo:
            q = [todo.pop()]; k = 1
            while q:
                x, y = q.pop()
                for dx, dy in STEP.values():
                    if (x + dx, y + dy) in todo: todo.discard((x + dx, y + dy)); q.append((x + dx, y + dy)); k += 1
            out.append(k)
        return sorted(out, reverse=True)
    def bridge(s):
        """floor from every loose island to the nearest other floor"""
        while True:
            todo = set(s.tiles); parts = []
            while todo:
                q = [todo.pop()]; part = set(q)
                while q:
                    x, y = q.pop()
                    for dx, dy in STEP.values():
                        if (x + dx, y + dy) in todo: todo.discard((x + dx, y + dy)); q.append((x + dx, y + dy)); part.add((x + dx, y + dy))
                parts.append(part)
            if len(parts) < 2: return
            a = min(parts, key=len); b = s.tiles - a; p, q = min(((p, q) for p in a for q in b), key=lambda z: abs(z[0][0] - z[1][0]) + abs(z[0][1] - z[1][1])); x, y = p
            while (x, y) != q:
                if x != q[0]: x += (q[0] > x) - (q[0] < x)
                else: y += (q[1] > y) - (q[1] < y)
                if (x, y) in s.hole: raise SystemExit("bridge over a hole")
                s.tiles.add((x, y))
    def fill(s):
        """floor in every empty cell the outside does not reach: the hub never lays a tile that would close a ring round empty space, so a hull with holes can not be built or mended"""
        xs = [x for x, y in s.tiles]; ys = [y for x, y in s.tiles]; a, b, c, d = min(xs) - 1, min(ys) - 1, max(xs) + 1, max(ys) + 1
        q = [(a, b)]; out = {(a, b)}
        while q:
            x, y = q.pop()
            for dx, dy in STEP.values():
                p = x + dx, y + dy
                if a <= p[0] <= c and b <= p[1] <= d and p not in s.tiles and p not in out: out.add(p); q.append(p)
        lost = s.hole - out
        if lost: raise SystemExit("a kept hole is shut in: " + str(sorted(lost)[:4]))
        new = {(x, y) for x in range(a, c + 1) for y in range(b, d + 1)} - out - s.tiles; s.tiles |= new; return len(new)
    def blueprint(s, tiles=True, label=None):
        for i, e in enumerate(s.ents): e["entity_number"] = i + 1
        b = dict(item="blueprint", label=label or s.name, icons=[dict(signal=dict(name="thruster"), index=1)], entities=s.ents, version=562954250223620)
        # copper wires between the substations, nearest first, so that they stand as one net whoever builds them
        subs = [e for e in s.ents if e["name"] == "substation"]; done, todo, wires = subs[:1], subs[1:], []
        while todo:
            d, i, j = min(((p["position"]["x"] - q["position"]["x"]) ** 2 + (p["position"]["y"] - q["position"]["y"]) ** 2, i, j) for i, p in enumerate(done) for j, q in enumerate(todo))
            if d <= 27.5 ** 2: wires.append([done[i]["entity_number"], 5, todo[j]["entity_number"], 5])
            else: print("substations too far apart:", done[i]["position"], todo[j]["position"], round(d ** .5, 1))
            done.append(todo.pop(j))
        if wires: b["wires"] = wires
        if tiles: b["tiles"] = [dict(position=dict(x=x, y=y), name="space-platform-foundation") for x, y in sorted(s.tiles)]
        return b
    def string(s, **k): return "0" + base64.b64encode(zlib.compress(json.dumps(dict(blueprint=s.blueprint(**k)), separators=(",", ":")).encode(), 9)).decode()
    MARK = {"hub": "H", "railgun-turret": "R", "rocket-turret": "K", "gun-turret": "G", "substation": "o", "thruster": "T", "cargo-bay": "Y", "beacon": "B", "foundry": "F", "cryogenic-plant": "C", "chemical-plant": "c", "assembling-machine-3": "A",
            "crusher": "X", "asteroid-collector": "L", "mouth": "~", "fusion-reactor": "P", "fusion-generator": "g", "pipe": "-", "pipe-to-ground": "=", "turbo-transport-belt": "+", "turbo-underground-belt": "u", "turbo-splitter": "s", "stone-wall": "W", "medium-electric-pole": "o"}
    def show(s):
        xs = [x for x, y in s.tiles]; ys = [y for x, y in s.tiles]; arrow = {}
        for e in s.ents:
            if e["name"] == "turbo-transport-belt": arrow[int(e["position"]["x"] // 1), int(e["position"]["y"] // 1)] = {0: "^", 4: ">", 8: "v", 12: "<"}[e.get("direction", 0)]
            if "inserter" in e["name"]: arrow[int(e["position"]["x"] // 1), int(e["position"]["y"] // 1)] = {8: "n", 12: "e", 0: "w", 4: "i"}[e.get("direction", 0)]   # n: carries north, e: east, w: south, i: west
        o = ["     " + "".join(str(abs(x) % 10) for x in range(min(xs), max(xs) + 1))]
        for y in range(min(ys), max(ys) + 1): o.append(f"{y:4} " + "".join(arrow.get((x, y)) or s.MARK.get(s.cell.get((x, y)), "?" if (x, y) in s.cell else ("," if (x, y) in s.tiles else ("O" if (x, y) in s.hole else " "))) for x in range(min(xs), max(xs) + 1)))
        return "\n".join(o)
    def bill(s):
        from collections import Counter
        c = Counter()
        for e in s.ents:
            c[e["name"], e.get("quality", "normal")] += 1
            for m in e.get("items", []): c[m["id"]["name"], "legendary"] += sum(q.get("count", 1) for q in m["items"]["in_inventory"])
        c["space-platform-foundation", "normal"] = len(s.tiles); return c
