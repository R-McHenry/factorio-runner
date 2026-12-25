"""Sushi rings: every machine eats from, and gives to, an endless belt of many items.

The ring is cut, for counting only, into stretches of K tiles, their belts chained by a green wire. A hand or drill
that puts an item on reads the stretch it drops on and stops while that holds its share: limit * K / ring length. Near the end of a stretch it reads the next.
So the mix is even all round. (The first version read the whole ring with one tile: the count was right, but the
items went round in one slug, and machines starved until it came by again.) `limit` is still said for the whole ring.
One tile (`reader`) still counts the whole ring, for looking at: lua/rings.lua.

Geometry. A Ring is a closed run of belts. `ring.side(x, y, along, out)` names a place beside it: (x, y) is a belt
cell, `out` the unit vector away from the belt. Counting v cells away from the belt:
  v=1 hands   v=2..4 a 3x3 machine (its middle v=3)   v=5 outer hand   v=6 goods belt or the ring's other run
"""
import json, os, math, collections
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + "/out"
D = {(0, -1): "N", (1, 0): "E", (0, 1): "S", (-1, 0): "W"}
SIZE = {}
for n in "assembling-machine-1 assembling-machine-2 assembling-machine-3 lab electric-mining-drill chemical-plant electric-furnace solar-panel storage-tank beacon pumpjack centrifuge".split(): SIZE[n] = (3, 3)
SIZE.update({"electromagnetic-plant": (4, 4), "recycler": (2, 4), "stone-furnace": (2, 2), "steel-furnace": (2, 2), "roboport": (4, 4), "burner-mining-drill": (2, 2), "gun-turret": (2, 2),
             "accumulator": (2, 2), "laser-turret": (2, 2), "substation": (2, 2), "big-electric-pole": (2, 2), "oil-refinery": (5, 5), "rocket-silo": (9, 9), "cargo-landing-pad": (8, 8), "radar": (3, 3), "decider-combinator": (1, 2), "arithmetic-combinator": (1, 2)})
REACH = {"small-electric-pole": 7.5, "medium-electric-pole": 9, "big-electric-pole": 32, "substation": 18}
SUPPLY = {"small-electric-pole": 2, "medium-electric-pole": 3, "big-electric-pole": 2, "substation": 9}

def cells_of(name, x, y, d="N"):
    """A layout file keeps an even piece by the cell it turns about: higher x and y when it faces north, lower when south."""
    w, h = SIZE.get(name, (1, 1)); q = "NESW".index(d); out = []
    for i in range(-(w // 2), w - w // 2):
        for j in range(-(h // 2), h - h // 2):
            a, b = i, j
            for _ in range(q): a, b = -b, a
            out.append((x + a, y + b))
    return out
def corner(name, x0, y0, d="N"):
    """The anchor of an even piece whose lowest cell is x0, y0."""
    w, h = SIZE[name]; return x0 + w // 2 - (d in "ES"), y0 + h // 2 - (d in "SW")
def mid(name, x, y, d="N"):
    c = cells_of(name, x, y, d); return sum(i for i, _ in c) / len(c) + .5, sum(j for _, j in c) / len(c) + .5
def stands(lay, file, tag="stands"):
    """Poles of a pasted file, so that the next paste keeps them wired."""
    for l in open(file):
        w = l.split()
        if w[:1] == ["e"] and "electric-pole" in w[2]: lay.pole(*map(int, w[3].split(",")), tag=tag, name=w[2])
_cat = None
def eats(recipe):
    """What a hand may pick for a recipe: its solid ingredients. A hand with no filter that stands before its machine does picks up the first thing that passes and holds it for ever."""
    global _cat
    if _cat is None:
        from fk.api import Catalog
        _cat = Catalog.load()
    return [i["name"] for i in _cat.recipe(recipe)["ingredients"] if i["type"] == "item"]
PACKS = ["automation-science-pack", "logistic-science-pack", "chemical-science-pack", "space-science-pack"]
PACKS2 = ["production-science-pack", "utility-science-pack", "military-science-pack", "metallurgic-science-pack", "electromagnetic-science-pack"]
def js(v): return json.dumps(v, separators=(",", ":"))
def cond(item, cmp, n, typ="item"): return {"first_signal": {"name": item, "type": typ}, "comparator": cmp, "constant": n}
def filt(items): return [{"index": i + 1, "name": n, "quality": "normal", "comparator": "="} for i, n in enumerate(items)]

def floor_lua(cells, name, what):
    """A platform's floor as ghosts its hub lays. No hole may stay inside: the hub never lays the cell that would close one."""
    base = {(x, y) for x in range(-5, 5) for y in range(-5, 5)}; F = set(cells) | base; near = ((1, 0), (-1, 0), (0, 1), (0, -1))
    xs = [c[0] for c in F]; ys = [c[1] for c in F]; seen = {(min(xs) - 1, min(ys) - 1)}; st = list(seen)
    while st:
        x, y = st.pop()
        for a, b in near:
            c = (x + a, y + b)
            if min(xs) - 1 <= c[0] <= max(xs) + 1 and min(ys) - 1 <= c[1] <= max(ys) + 1 and c not in F and c not in seen: seen.add(c); st.append(c)
    F |= {(x, y) for x in range(min(xs), max(xs) + 1) for y in range(min(ys), max(ys) + 1) if (x, y) not in seen}
    got = set(base); todo = F - got
    while True:
        more = {c for c in todo if any((c[0] + a, c[1] + b) in got for a, b in near)}
        if not more: break
        got |= more; todo -= more
    F -= base; print(f"  floor of {name}: {len(F)} cells beside the hub's own; cut off: {sorted(todo)}")
    open(f"{OUT}/{name}_floor.lua", "w").write(f"-- foundation ghosts of {what}, laid by its hub (written by a make script). ARGS name=PLATFORM\nlocal n, C = 0, {{" + ",".join("{%d,%d}" % c for c in sorted(F)) + """}
for _, p in pairs(game.forces.player.platforms) do if p.name == ARGS.kv.name and p.surface then local s = p.surface p.paused = false
  for _, g in pairs(s.find_entities_filtered{type = "tile-ghost"}) do g.destroy() end
  for _, c in pairs(C) do if s.get_tile(c[1], c[2]).name == "empty-space" and s.create_entity{name = "tile-ghost", inner_name = "space-platform-foundation", position = {c[1] + .5, c[2] + .5}, force = "player"} then n = n + 1 end end end end
rcon.print(n .. " cells of floor asked")
""")

class Lay:
    def __init__(s): s.e = {}; s.at = {}; s.w = []; s.bad = []; s.poles = {}
    def put(s, name, x, y, d="N", tag="", ring=None, wired=False, **a):
        k = f"{tag or 'x'}/{name}@{x},{y}"
        for c in cells_of(name, x, y, d):
            if c in s.at: s.bad.append((c, k, s.at[c]))
            s.at[c] = k
        s.e[k] = dict(name=name, x=x, y=y, d=d, tag=tag, a=a, ring=ring, wired=wired)
        return k
    def pole(s, x, y, ring=None, tag="", name="medium-electric-pole"):
        if (x, y) in s.at and s.e[s.at[x, y]]["name"] == name: return s.at[x, y]
        k = s.put(name, x, y, tag=tag, ring=ring); s.poles[k] = ring; return k
    def line(s, p, q, ring=None, tag="line", step=8.5):
        """Poles from p to q, both ends included; steps over what stands."""
        n = max(1, math.ceil(math.dist(p, q) / step)); out = []
        for i in range(n + 1):
            x, y = (round(p[k] + (q[k] - p[k]) * i / n) for k in (0, 1))
            if (x, y) in s.at:
                if "pole" in s.at[x, y]: out.append(s.at[x, y]); continue
                x, y = min(((x + a, y + b) for a in range(-3, 4) for b in range(-3, 4) if (x + a, y + b) not in s.at), key=lambda c: math.dist(c, (x, y)))
            out.append(s.pole(x, y, ring, tag))
        return out
    def wire_up(s, extra=()):
        """Copper: a spanning tree over all poles and the short spare links. Red: the same within each ring, and every wired piece to its ring's nearest pole."""
        P = {k: mid(s.e[k]["name"], s.e[k]["x"], s.e[k]["y"]) for k in s.poles}; ks = list(P)
        def span(ks, colour, spare):
            top = {k: k for k in ks}
            def root(k):
                while top[k] != k: k = top[k]
                return k
            late = lambda k: k.startswith(("white", "pad", "rust", "blue.rust"))      # what is pasted later never carries a link between earlier poles
            links = sorted((late(a) or late(b), math.dist(P[a], P[b]), a, b) for i, a in enumerate(ks) for b in ks[i + 1:] if abs(P[a][0] - P[b][0]) <= 32 and math.dist(P[a], P[b]) <= min(REACH[s.e[a]["name"]], REACH[s.e[b]["name"]]))
            deg = collections.Counter()
            for _, d, a, b in links:
                if root(a) != root(b) or (spare and deg[a] < 3 and deg[b] < 3):
                    top[root(a)] = root(b); s.w.append(f"w 0 {colour} {a} {b}"); deg[a] += 1; deg[b] += 1
            isl = collections.defaultdict(list)
            for k in ks: isl[root(k)].append(k)
            return sorted(isl.values(), key=len, reverse=True)
        i = span(ks, "copper", True)
        if len(i) > 1: print("  POWER ISLANDS", [len(v) for v in i], [v[0] for v in i[1:]])
        for r in {v for v in s.poles.values() if v}:
            mine = [k for k in ks if s.poles[k] == r]; i = span(mine, "red", False)
            if len(i) > 1: print("  COUNT ISLANDS of", r, [v[0] for v in i])
            for k, e in s.e.items():
                if e["ring"] == r and e["wired"] and "belt" not in e["name"]:
                    m = mid(e["name"], e["x"], e["y"], e["d"]); b = min(mine, key=lambda p: math.dist(P[p], m))
                    if math.dist(P[b], m) > 9: print("  TOO FAR for the count:", k)
                    s.w.append(f"w 0 red {b} {k}")
    def take_in(s, file, tag):
        """What the toolkit's router compiled, entity by entity, as it wrote it."""
        for l in open(file):
            w = l.rstrip("\n").split(" ", 4)
            if w[0] != "e": continue
            x, y = map(int, w[3].split(",")); rest = (w[4] if len(w) > 4 else ""); d = "N"
            if rest[:2].strip() in ("E", "S", "W"): d, rest = rest[0], rest[2:]
            import re
            rest = re.sub(r"\s*\bnet=\S+", "", rest).strip()
            k = s.put(w[2], x, y, d, tag=tag); s.e[k]["raw"] = rest
    def even(s, ring, K=7):
        """Wire every limited hand and drill of a ring to the stretch it drops on."""
        V = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}; idx = {c: i for i, (c, _) in enumerate(ring.path)}; n = len(ring.path); used = set(); dens = collections.Counter()
        cut = max(1, round(n / K)); seg = lambda i: i * cut // n; key = [s.at[c] for c, _ in ring.path]; tile = lambda i: "wired" in s.e[key[i]] and s.e[key[i]]["wired"]
        for k, e in list(s.e.items()):
            if e["ring"] != ring.name or "circuit_condition" not in e["a"] or "belt" in e["name"] or e["a"]["circuit_condition"]["first_signal"]["type"] == "virtual": continue
            dx, dy = V[e["d"]]; m = 2 if "drill" in e["name"] else 1 if e["a"]["circuit_condition"]["comparator"] == ">" else -1; c = (e["x"] + m * dx, e["y"] + m * dy)
            if c not in idx: print("  DROPS BESIDE THE RING:", k, c); continue
            i = idx[c]
            if seg((i + 2) % n) != seg(i):                 # near a stretch's end it would never see what it puts down: it reads the next one
                g = seg((i + 2) % n); i = next(j % n for j in range(i, i + K) if seg(j % n) == g)
            if tile(i): i = i - 1 if seg(i - 1) == seg(i) else i + 1
            cc = dict(e["a"]["circuit_condition"]); item = cc["first_signal"]["name"]; more = cc["comparator"] == ">"
            cc["constant"] = (0 if more else ring.dense.get(item)) or max(1, round(cc["constant"] * K / n))
            if not more: dens[item] = max(dens[item], cc["constant"])
            e["a"]["circuit_condition"] = cc; used.add(seg(i)); s.w.append(f"w 0 green {k} {key[i]}")
        if getattr(ring, "dec", None):
            s.e[ring.con]["a"]["sections"] = {"sections": [{"index": 1, "filters": [dict(f, type="item", count=-ring.limits[f["name"]]) for f in filt(sorted(ring.limits))]}]}
            P = {k: mid(s.e[k]["name"], s.e[k]["x"], s.e[k]["y"]) for k, r in s.poles.items() if r == ring.name}; m = (s.e[ring.dec]["x"], s.e[ring.dec]["y"]); rd = min((k for k in key if s.e[k]["wired"]), key=lambda k: math.dist((s.e[k]["x"], s.e[k]["y"]), m))
            s.w += [f"w 0 red {rd} {ring.dec}#in", f"w 0 red {ring.con} {ring.dec}#in", f"w 0 red {ring.dec}#out {min(P, key=lambda k: math.dist(P[k], m))}"]
        for g in used:
            mine = [i for i in range(n) if seg(i) == g and not tile(i)]
            for i in mine: s.e[key[i]]["a"].update(circuit_read_hand_contents=True, circuit_contents_read_mode=1)
            for i, j in zip(mine, mine[1:]): s.w.append(f"w 0 green {key[i]} {key[j]}")
        print(f"  ring {ring.name}: {n} belts; a stretch of {K} holds {8 * K}, asked {sum(dens.values())}: {dict(dens)}; limits {sum(ring.limits.values())} of {8 * n}")
    def powered(s):
        cov = set()
        for k in s.poles:
            e = s.e[k]; r = SUPPLY[e["name"]]
            for a in range(-r, r + 1):
                for b in range(-r, r + 1): cov.add((e["x"] + a, e["y"] + b))
        need = ("recycler", "electromagnetic", "inserter", "assembling", "lab", "radar", "electric-mining", "chemical", "electric-furnace", "roboport", "laser", "pump", "beacon", "refinery", "silo", "radar", "centrifuge", "decider", "arithmetic")
        for k, e in s.e.items():
            if any(n in e["name"] for n in need) and "burner" not in e["name"] and e["name"] != "offshore-pump" and not any(c in cov for c in cells_of(e["name"], e["x"], e["y"], e["d"])): print("  NO POLE reaches", k)
    def check(s, off=()):
        for b in s.bad: print("  OVERLAP", b)
        hit = [(c, k) for c, k in s.at.items() if c in off]
        if hit: print("  ON BLOCKED GROUND", hit[:10])
    def write(s, name, pick=lambda k, e: True):
        keep = {k for k, e in s.e.items() if pick(k, e)}; L = ["fkp 3 " + name]
        L += [w.replace("#", ".") for w in s.w if w.split()[3].split("#")[0] in keep and w.split()[4].split("#")[0] in keep]
        for k in sorted(keep):
            e = s.e[k]; a = "".join(f" {n}={v if isinstance(v, (int, str)) and not isinstance(v, bool) else (str(v).lower() if isinstance(v, bool) else chr(39) + js(v) + chr(39))}" for n, v in e["a"].items())
            a += " " + e["raw"] if e.get("raw") else ""
            L.append(f"e {k} {e['name']} {e['x']},{e['y']}{'' if e['d'] == 'N' else ' ' + e['d']}{a}")
        open(f"{OUT}/{name}.fkp", "w").write("\n".join(L) + "\n")
        return collections.Counter(s.e[k]["name"] for k in keep)

class Ring:
    def __init__(s, lay, name, belt="transport-belt"): s.l, s.name, s.belt, s.n, s.limits, s.dense = lay, name, belt, 0, {}, {}; s.path = []
    def run(s, pts, reader=None, tag="belt", close=True):
        """Belts through the corner points, back to the first."""
        cells = []; q = pts + ([pts[0]] if close else [])
        for (x0, y0), (x1, y1) in zip(q, q[1:]):
            dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
            assert dx == 0 or dy == 0
            while (x0, y0) != (x1, y1): cells.append(((x0, y0), D[dx, dy])); x0 += dx; y0 += dy
        for (x, y), d in cells:
            rd = (x, y) == reader; s.l.put(s.belt, x, y, d, tag=f"{s.name}.{tag}", ring=s.name, wired=rd, **(dict(circuit_read_hand_contents=True, circuit_contents_read_mode=2) if rd else {}))
        s.path = cells; s.n = len(cells); return s
    def pole(s, x, y, tag="frame"): return s.l.pole(x, y, s.name, f"{s.name}.{tag}")
    def hand(s, x, y, d, kind="inserter", items=None, limit=None, item=None, stock=None, over=None, tag="hands"):
        """limit: (item, n) stop when the ring holds n; stock: (item, n) stop when the robots' stock holds n; over: only while the ring holds more than n."""
        a = {}
        if items: a.update(use_filters=True, filters=filt(items))
        if limit: a.update(circuit_enabled=True, circuit_condition=cond(limit[0], "<", limit[1])); s.limits[limit[0]] = max(s.limits.get(limit[0], 0), limit[1])
        if over: a.update(circuit_enabled=True, circuit_condition=cond(over[0], ">", over[1]))
        if stock: a.update(connect_to_logistic_network=True, logistic_condition=cond(stock[0], "<", stock[1]))
        return s.l.put(kind, x, y, d, tag=f"{s.name}.{tag}", ring=s.name, wired=bool(limit or over), **a)
    def place(s, side, u, v): (x, y), al, n = side; return x + al[0] * u + n[0] * v, y + al[1] * u + n[1] * v
    def dirs(s, side): n = side[2]; return D[n], D[-n[0], -n[1]]          # away from the belt, towards it
    def sq(s, side, u, v):
        """Anchor of a 2x2 on cells u..u+1, v..v+1: its higher x, higher y cell."""
        a, b = s.place(side, u, v), s.place(side, u + 1, v + 1); return max(a[0], b[0]), max(a[1], b[1])
    def asm(s, side, u, recipe, limit=None, stock=None, machine="assembling-machine-1", tag=None, second=False, kind="inserter", outkind="inserter", over=None, **a):
        """A machine on cells u-1..u+1. limit: its product goes on the ring up to that count; stock: out at the far side onto the goods belt while the robots hold fewer."""
        out, inn = s.dirs(side); tag = tag or recipe
        if recipe in getattr(s, "quick", ()): machine = "assembling-machine-2"
        if recipe in ("copper-cable", "iron-gear-wheel") and limit: outkind = "fast-inserter"        # a plain hand lifts 50 a minute
        s.l.put(machine, *s.place(side, u, 3), tag=f"{s.name}.{tag}", ring=s.name, recipe=recipe, **a)
        s.hand(*s.place(side, u - 1, 1), inn, kind, items=eats(recipe), over=over, tag=tag + ".h")
        if second: s.hand(*s.place(side, u, 1), inn, kind, items=eats(recipe), over=over, tag=tag + ".h")
        if limit: s.hand(*s.place(side, u + 1, 1), out, outkind, limit=(recipe, limit), tag=tag + ".h")
        if stock: s.hand(*s.place(side, u + 1, 5), inn, outkind, stock=(recipe, stock), tag=tag + ".h")
    def furnace(s, side, u, ore, product, limit, name="stone-furnace", fuel="coal", kind="inserter", over=None):
        """over: it takes its ore only while the ring holds more than so many: steel leaves the plates to the circuits when there are few."""
        out, inn = s.dirs(side); tag = "smelt"
        s.l.put(name, *s.sq(side, u, 2), tag=f"{s.name}.{tag}")
        s.hand(*s.place(side, u, 1), inn, kind, items=[ore] + ([fuel] if fuel else []), over=(ore, over) if over else None, tag=tag)
        s.hand(*s.place(side, u + 1, 1), out, "inserter", limit=(product, limit), tag=tag)
    def drill(s, side, u, ore, limit, tag="drills"):
        out, inn = s.dirs(side); s.limits[ore] = max(s.limits.get(ore, 0), limit)
        s.l.put("electric-mining-drill", *s.place(side, u, 2), inn, tag=f"{s.name}.{tag}", ring=s.name, wired=True, circuit_enabled=True, circuit_read_resources=False, circuit_condition=cond(ore, "<", limit))
    def ask(s, side, u, item, count, limit, tag="ask", kind="fast-inserter", chest="requester-chest"):
        out, inn = s.dirs(side); s.l.put(chest, *s.place(side, u, 2), tag=f"{s.name}.{tag}", request_filters={"sections": [{"index": 1, "filters": [dict(f, count=count) for f in filt([item])]}]})
        s.hand(*s.place(side, u, 1), out, kind, limit=(item, limit), tag=tag)
    def tap(s, side, u, item, stock, tag="tap", chest="passive-provider-chest", over=None):
        """Off the ring into the robots' stock while that holds fewer than `stock`: a hand and a chest, for a pole row."""
        out, inn = s.dirs(side); s.l.put(chest, *s.place(side, u, 2), tag=f"{s.name}.{tag}"); s.hand(*s.place(side, u, 1), inn, "inserter", items=[item], stock=(item, stock), tag=tag)
    def labs(s, side, u, n=3, tag="labs", kind="inserter"):
        out, inn = s.dirs(side)
        for i in range(n):
            s.hand(*s.place(side, u, 1 + 4 * i), inn, kind, items=PACKS if i == 0 else None, tag=tag); s.l.put("lab", *s.place(side, u, 3 + 4 * i), tag=f"{s.name}.{tag}")
    def burner(s, side, u, tag="burners"):
        """A burner drill on cells u..u+1, v=1..2, dropping on the belt."""
        out, inn = s.dirs(side); a, b = s.place(side, u, 1), s.place(side, u + 1, 2); x0, y0 = min(a[0], b[0]), min(a[1], b[1])
        return s.l.put("burner-mining-drill", *corner("burner-mining-drill", x0, y0, inn), inn, tag=f"{s.name}.{tag}")
    def guard(s, x, y):
        """What the whole ring holds beyond its limits, on the ring's red wire: a hand adds it to what its stretch holds, so nobody makes more of what is over.
        A decider on x, y-1..y and a constant on x, y+1. `limits` is read when the wires are laid."""
        s.dec = s.l.put("decider-combinator", x, y, tag=f"{s.name}.guard", ring=s.name, decider_conditions={"conditions": [{"first_signal": {"type": "virtual", "name": "signal-each"}, "comparator": ">", "constant": 0}],
            "outputs": [{"signal": {"type": "virtual", "name": "signal-each"}, "copy_count_from_input": True}]})
        s.con = s.l.put("constant-combinator", x, y + 1, tag=f"{s.name}.guard", ring=s.name)
    def report(s):
        print(f"  ring {s.name}: {s.n} belts hold {8 * s.n}; limits sum {sum(s.limits.values())}: {s.limits}")
