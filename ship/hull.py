"""A drawing board for a space platform: pieces by their top left cell, belts and pipes laid by a small router, floor only under what stands.
   out: a blueprint (the game's own string), which is what the bench builds and what the run pastes."""
import base64, heapq, json, zlib
N, E, S, W = 0, 4, 8, 12; NE, SE, SW, NW = 2, 6, 10, 14
STEP = {N: (0, -1), E: (1, 0), S: (0, 1), W: (-1, 0)}; BACK = {N: S, S: N, E: W, W: E}
SIZE = {"railgun-turret": (3, 5), "rocket-turret": (3, 3), "gun-turret": (2, 2), "laser-turret": (2, 2), "substation": (2, 2), "medium-electric-pole": (1, 1), "thruster": (4, 5), "cargo-bay": (4, 4), "beacon": (3, 3),
        "foundry": (5, 5), "cryogenic-plant": (5, 5), "chemical-plant": (3, 3), "assembling-machine-3": (3, 3), "crusher": (2, 3), "asteroid-collector": (3, 3), "fusion-reactor": (6, 6), "fusion-generator": (3, 5),
        "storage-tank": (3, 3), "turbo-splitter": (2, 1), "pump": (1, 2), "electromagnetic-plant": (4, 4), "accumulator": (2, 2), "solar-panel": (3, 3), "nuclear-reactor": (5, 5)}
MODS = {"beacon": 1}
class Hull:
    def __init__(s, name): s.name, s.ents, s.cell, s.tiles, s.hole = name, [], {}, set(), set(); s.block(-4, -4, 8, 8, "hub"); s.net = {}
    def block(s, x, y, w, h, what, floor=True):
        for i in range(x, x + w):
            for j in range(y, y + h):
                if (i, j) in s.cell: raise SystemExit(f"{s.name}: {what} at {x},{y} on {s.cell[i, j]} ({i},{j})")
                if (i, j) in s.hole: raise SystemExit(f"{s.name}: {what} at {x},{y} on the hole {i},{j}")
                s.cell[i, j] = what
                if floor: s.tiles.add((i, j))
    def put(s, name, x, y, d=N, q="legendary", mods=None, **k):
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
        for x, y in cells: s.put("pipe", x, y, N, "normal"); s.net[x, y] = fluid
    def pdive(s, fluid, x, y, d, n):
        """pipe-to-ground pair: mouth at x,y looking back against d, the other n cells on looking along d"""
        dx, dy = STEP[d]; s.floor(min(x, x + n * dx), min(y, y + n * dy), max(x, x + n * dx), max(y, y + n * dy)); s.put("pipe-to-ground", x, y, BACK[d], "normal"); s.put("pipe-to-ground", x + n * dx, y + n * dy, d, "normal"); s.net[x, y] = fluid; s.net[x + n * dx, y + n * dy] = fluid
    def pipe_route(s, fluid, a, b, ports=(), box=(-30, -40, 30, 60)):
        """lays pipe from cell a to cell b round what stands; diving where it must. ports: other machines' port cells to keep away from"""
        def free(c): return c not in s.cell and c not in s.hole
        def clean(c): return all(s.net.get((c[0] + dx, c[1] + dy), fluid) == fluid for dx, dy in STEP.values()) and c not in ports
        start = (a, None); Q = [(0, 0, start)]; cost = {start: 0}; came = {}; n = 0
        ok0 = a in s.net and s.net[a] == fluid
        while Q:
            _, c, st = heapq.heappop(Q); (x, y), _m = st
            if st == (b, None): break
            for d, (dx, dy) in STEP.items():
                t = (x + dx, y + dy)
                mouth = st[1]                                   # leaving a dive's far end only straight on
                if mouth is not None and mouth != d: continue
                if free(t) and clean(t) or t == b and (free(t) or s.net.get(t) == fluid):
                    st2 = (t, None); c2 = c + 1
                    if c2 < cost.get(st2, 1e9): cost[st2] = c2; came[st2] = (st, "p"); n += 1; heapq.heappush(Q, (c2 + abs(t[0] - b[0]) + abs(t[1] - b[1]), c2, st2))
                    if free(t):
                        for L in range(2, 11):
                            u = (t[0] + L * dx, t[1] + L * dy)
                            if free(u) and box[0] <= u[0] <= box[2] and box[1] <= u[1] <= box[3]:
                                st3 = (u, d); c3 = c + 3 + L * 1.0
                                if c3 < cost.get(st3, 1e9): cost[st3] = c3; came[st3] = (st, ("d", t, d, L)); heapq.heappush(Q, (c3 + abs(u[0] - b[0]) + abs(u[1] - b[1]), c3, st3))
        else: raise SystemExit(f"no way for {fluid} from {a} to {b}")
        while st != start:
            prev, how = came[st]
            if how == "p":
                if st[0] not in s.cell: s.pipes(fluid, [st[0]])
            else: s.pdive(fluid, how[1][0], how[1][1], how[2], how[3])
            st = prev
        if a not in s.cell: s.pipes(fluid, [a])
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
    def blueprint(s, tiles=True, label=None):
        for i, e in enumerate(s.ents): e["entity_number"] = i + 1
        b = dict(item="blueprint", label=label or s.name, icons=[dict(signal=dict(name="thruster"), index=1)], entities=s.ents, version=562954250223620)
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
            for m in e.get("items", []): c[m["id"]["name"], "legendary"] += len(m["items"]["in_inventory"])
        c["space-platform-foundation", "normal"] = len(s.tiles); return c
