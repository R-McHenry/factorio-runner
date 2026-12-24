"""The ship: writes out/STAGE.fkp and out/STAGE_bom.json.   python make_ship.py STAGE
North spine (assembly and fluids) and south spine (crushing and smelting) are each three belts: ring up, return, ring down.
Machines stand on both sides; a hand takes from the ring, a long hand puts on the return belt, which ends at the hub.
Coordinates are cells; the hub is -4..3. The south spine is the north one mirrored (y -> -1-y)."""
import json, os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(H), H]
N, E, S, W = "N", "E", "S", "W"
FLIP = {N: S, S: N, E: E, W: W}
SIZE = {"assembling-machine-1": (3, 3), "assembling-machine-2": (3, 3), "assembling-machine-3": (3, 3), "chemical-plant": (3, 3), "electric-furnace": (3, 3), "lab": (3, 3),
        "solar-panel": (3, 3), "asteroid-collector": (3, 3), "oil-refinery": (5, 5), "cargo-bay": (4, 4), "crusher": (2, 3), "decider-combinator": (1, 2), "arithmetic-combinator": (1, 2),
        "gun-turret": (2, 2), "rocket-turret": (3, 3), "thruster": (4, 5), "storage-tank": (3, 3)}
POLE = "medium-electric-pole"


def sig(n, t="item"):
    return {"type": t, "name": n}


class Ship:
    def __init__(self):
        self.e, self.w, self.cell, self.floor = {}, [], {}, set()

    def cells(self, name, x, y, d=N):
        w, h = SIZE.get(name, (1, 1))
        if d in (E, W): w, h = h, w
        x0, y0 = x - w // 2, y - h // 2
        return [(i, j) for i in range(x0, x0 + w) for j in range(y0, y0 + h)]

    def add(self, key, name, x, y, d=N, **kv):
        for c in self.cells(name, x, y, d):
            if c in self.cell: raise SystemExit(f"{key} {name} at {x},{y} lies on {self.cell[c]} at {c}")
            self.cell[c] = key
        assert key not in self.e, key
        self.e[key] = (name, x, y, d, kv)
        return key

    def centre(self, k):
        n, x, y, d, _ = self.e[k]; c = self.cells(n, x, y, d)
        return sum(a for a, b in c) / len(c) + .5, sum(b for a, b in c) / len(c) + .5

    def dist(self, a, b):
        (x, y), (u, v) = self.centre(a.split(".")[0]), self.centre(b.split(".")[0]); return math.hypot(x - u, y - v)

    def net(self, color, ends, reach=8.9, islands=False):
        """the shortest tree of wires over these ends"""
        ends = list(dict.fromkeys(ends)); 
        if not ends: return
        done, left = [ends[0]], ends[1:]
        near = {b: (self.dist(ends[0], b), ends[0]) for b in left}
        while left:
            b = min(left, key=lambda k: near[k][0]); r, a = near[b]
            if r > reach:
                if not islands: raise SystemExit(f"{color} net: {b} is {r:.1f} from {a}")
            else: self.w.append((color, a, b))
            left.remove(b)
            for k in left:
                q = self.dist(b, k)
                if q < near[k][0]: near[k] = (q, b)

    def write(self, name):
        q = lambda v: "'" + json.dumps(v, separators=(",", ":")) + "'" if isinstance(v, (dict, list)) else ("true" if v is True else "false" if v is False else str(v))
        L = [f"fkp 3 {name}", "inst ship literal origin 0,0 rot 0"]
        for k, (n, x, y, d, kv) in self.e.items(): L.append(f"e ship/{k} {n} {x},{y} {d} " + " ".join(f"{a}={q(v)}" for a, v in kv.items()))
        for i, (c, a, b) in enumerate(self.w): L.append(f"w {i} {c} ship/{a} ship/{b}")
        from fk.api import layout_loads, write_layout
        write_layout(layout_loads("\n".join(L) + "\n", name), f"{H}/out/{name}.fkp")

    def lay_floor(self, name):
        """the floor: every cell something stands on but a collector's mouth and a thruster's flame, and the shortest strips that join what would be an island"""
        want, never = set(), set()
        for k, (n, x, y, d, kv) in self.e.items():
            c = self.cells(n, x, y, d)
            if n == "asteroid-collector":
                f = {N: (0, -1), S: (0, 1), E: (1, 0), W: (-1, 0)}[d]; front = {(a + f[0], b + f[1]) for a, b in self.cells("lab", x, y)} - {(a, b) for a, b in c}
                front = {(a - f[0], b - f[1]) for a, b in front}; c = [q for q in c if q not in front]
                never |= {(a + f[0] * i, b + f[1] * i) for a, b in front for i in range(5)}
            if n == "thruster": never |= {(a, b) for a in range(x - 2, x + 2) for b in range(y + 3, y + 90)}
            want |= set(c)
        want |= {(a, b) for a in range(-4, 4) for b in range(-4, 4)}
        STEP = {N: (0, -1), S: (0, 1), E: (1, 0), W: (-1, 0)}; tubes = {(x, y): d for n, x, y, d, _ in self.e.values() if n == "pipe-to-ground"}
        for (x, y), d in tubes.items():       # nothing runs under empty space: a pipe below needs floor all the way
            a, b = STEP[FLIP[d] if d in (N, S) else (W if d == E else E)]; back = {N: S, S: N, E: W, W: E}[d]; run = []
            for i in range(1, 11):
                c = (x + a * i, y + b * i); run.append(c)
                if tubes.get(c) == back: want |= set(run); break
        while True:
            seen, q = {(0, 0)}, [(0, 0)]
            for a, b in q:
                for c in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                    if c in want and c not in seen: seen.add(c); q.append(c)
            if len(seen) == len(want): break
            back, q, hit = {c: None for c in seen}, list(seen), None
            for c in q:
                for m in ((c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)):
                    if m in back or m in never: continue
                    back[m] = c; q.append(m)
                    if m in want: hit = m; break
                if hit or len(q) > 60000: break
            if not hit: raise SystemExit("an island cannot be joined")
            while hit: want.add(hit); hit = back[hit]
        runs = []
        for b in sorted({b for a, b in want}):
            xs = sorted(a for a, c in want if c == b); i = 0
            while i < len(xs):
                j = i
                while j + 1 < len(xs) and xs[j + 1] == xs[j] + 1: j += 1
                runs.append(f"{b},{xs[i]},{xs[j]}"); i = j + 1
        open(f"{H}/out/{name}_floor.txt", "w").write(" ".join(runs)); self.nfloor = len(want)
        open(f"{H}/out/{name}_floor.lua", "w").write("""-- The floor of stage %s as tile ghosts for the hub to build. ARGS surface=platform-N [tidy=1: take back ghosts of floor outside it (a collector's mouth)]
local s,n,want=game.surfaces[ARGS.kv.surface],0,{}
for b,x0,x1 in ("%s"):gmatch("(%%-?%%d+),(%%-?%%d+),(%%-?%%d+)") do for x=x0,x1 do want[x..","..b]=true
 if not ARGS.kv.tidy and s.get_tile(x,b).name=="empty-space" and s.count_entities_filtered{type="tile-ghost",position={x+.5,b+.5}}==0 then s.create_entity{name="tile-ghost",inner_name="space-platform-foundation",position={x,b},force="player"} n=n+1 end end end
if ARGS.kv.tidy then for _,g in pairs(s.find_entities_filtered{type="tile-ghost"}) do if not want[math.floor(g.position.x)..","..math.floor(g.position.y)] then g.destroy() n=n+1 end end end
rcon.print((ARGS.kv.tidy and "taken back " or "floor ghosts ")..n)
""" % (name, " ".join(runs)))

    def bom(self):
        b = {}
        for n, *_ in self.e.values(): b[n] = b.get(n, 0) + 1
        return b


def cond(item, op, k, t="item"):
    return dict(circuit_enabled=True, circuit_condition={"first_signal": sig(item, t), "comparator": op, "constant": k})


def flt(*items):
    return dict(use_filters=True, filters=[{"index": i + 1, "name": n, "quality": "normal", "comparator": "="} for i, n in enumerate(items)])


def const(bill):
    return dict(sections={"sections": [{"index": 1, "filters": [{"index": i + 1, "type": "item", "name": n, "quality": "normal", "comparator": "=", "count": c} for i, (n, c) in enumerate(bill.items())]}]})


READ = dict(circuit_read_hand_contents=True, circuit_contents_read_mode=2)
EACH = {"type": "virtual", "name": "signal-each"}
RED, GREEN = {"red": True, "green": False}, {"red": False, "green": True}
WANT = dict(decider_conditions={"conditions": [{"first_signal": EACH, "comparator": ">", "second_signal": EACH, "first_signal_networks": RED, "second_signal_networks": GREEN}],
                                "outputs": [{"signal": EACH, "copy_count_from_input": False}]})
HELD = dict(decider_conditions={"conditions": [{"first_signal": EACH, "comparator": ">", "constant": 0, "first_signal_networks": GREEN}], "outputs": [{"signal": EACH, "copy_count_from_input": False}]})
TOOMUCH = dict(decider_conditions={"conditions": [{"first_signal": EACH, "comparator": ">", "second_signal": EACH, "first_signal_networks": GREEN, "second_signal_networks": RED}, {"first_signal": EACH, "comparator": ">", "constant": 0, "first_signal_networks": RED, "compare_type": "and"}],
                                   "outputs": [{"signal": EACH, "copy_count_from_input": False}]})
TIMES = dict(arithmetic_conditions={"first_signal": EACH, "second_signal": EACH, "operation": "*", "output_signal": EACH, "first_signal_networks": RED, "second_signal_networks": GREEN})


FAST = {"gear", "cable", "ec", "u1", "u2", "cm1", "cm2", "cm3"}

BULK = {"c1", "c2", "r1", "p1", "adv", "adv2", "blue", "ec"}      # what is wanted comes round in bunches: a slow hand takes too little of each


class Spine:
    bulk = False

    """one ring with its return belt; top is the ring's far row, in north coordinates"""

    def __init__(self, sh, tag, top, bill, belt="transport-belt", hand="fast-inserter", rhand="fast-inserter", south=False):
        self.s, self.t, self.south, self.poles = sh, tag, south, []
        self.machines, self.top = [], top
        b, k = belt, 0
        def run(cells):
            nonlocal k
            for x, y, d in cells:
                k += 1; self.add(f"{tag}ring{k}", b, x, y, d)
        ug = b.replace("transport", "underground")
        run([(1, y, S) for y in range(top, -8)] + [(1, -8, E), (2, -8, E), (3, -8, E), (4, -8, S), (4, -7, S), (4, -6, W), (3, -6, W), (2, -6, N), (2, -7, W)])
        self.add(f"{tag}ringu1", ug, 1, -7, W, ug="in"); self.add(f"{tag}ringu2", ug, -2, -7, W, ug="out")
        run([(-3, -7, W), (-4, -7, S), (-4, -6, E), (-3, -6, E), (-2, -6, E), (-1, -6, N), (-1, -7, N)])      # the west hands lay on one lane, the east hands on the other
        run([(-1, y, N) for y in range(-8, top, -1)] + [(-1, top, E), (0, top, E)])
        self.readbelt = f"{tag}ringread"
        n, x, y, d, kv = sh.e.pop(self.key_at(3, -6)); sh.e[self.readbelt] = (n, x, y, d, dict(circuit_read_hand_contents=True, circuit_contents_read_mode=2)); sh.cell[x, y] = self.readbelt
        for i, y in enumerate(range(top + 1, -6)): self.add(f"{tag}ret{i}", b, 0, y, S)
        self.add(f"{tag}retA", b, 0, -6, E); self.add(f"{tag}retB", b, 1, -6, S)      # its end looks at the hub: facing on, it would drip onto the ring
        self.src = [self.add(f"{tag}src{i}", hand, x, -5, S, use_filters=True, circuit_set_filters=True) for i, x in enumerate((-4, -3, -2, 2, 3))]
        for i, x in enumerate((0, 1)): self.add(f"{tag}back{i}", rhand, x, -5, N)
        # what the ring lacks and the hub holds
        K = self.add(f"{tag}K", "constant-combinator", 6, -7, N, **const(bill))
        D1 = self.add(f"{tag}D1", "decider-combinator", 7, -7, N, **HELD); A1 = self.add(f"{tag}A1", "arithmetic-combinator", 8, -7, N, **TIMES); D2 = self.add(f"{tag}D2", "decider-combinator", 9, -7, N, **WANT)
        self.post = self.pole(10, -7)
        sh.net("red", [D1 + ".out", A1 + ".in"]); sh.net("green", [K, A1 + ".in"]); sh.net("red", [A1 + ".out", D2 + ".in"]); sh.net("green", [D2 + ".in", self.readbelt])
        sh.net("red", [D2 + ".out"] + self.src)
        self.hubnet = [D1 + ".in"]

    def key_at(self, x, y):
        return self.s.cell[x, -1 - y if self.south else y]

    def add(self, key, name, x, y, d=N, **kv):
        if self.south:
            c = self.s.cells(name, x, y, d); w, h = SIZE.get(name, (1, 1)); h = w if d in (E, W) else h
            y0 = min(j for _, j in c); y = (-1 - (y0 + h - 1)) + h // 2; d = FLIP[d] if name not in ("crusher", "gun-turret", "decider-combinator", "arithmetic-combinator") else N
        return self.s.add(key, name, x, y, d, **kv)

    def pole(self, x, y):
        k = self.add(f"{self.t}pole{x}_{y}".replace("-", "m"), POLE, x, y); self.poles.append(k); return k

    def cell(self, side, c, key, entity, limit=None, d=N, pole=True, inp=True, out=True, infilter=None, outfilter=None, gated=True, hand=None, mx=None, in2=False, extra=None, **kv):
        """a machine beside the spine: side W or E, c its middle row; limit (item, n): it works while the hub holds fewer"""
        hand = hand or ("bulk-inserter" if key in BULK and self.bulk else "fast-inserter" if key in FAST else "inserter"); s = -1 if side == W else 1; hx = 2 * s; mx = mx if mx is not None else 4 * s
        lim = dict(cond(limit[0], "<", limit[1])) if limit else {}
        k = self.add(key, entity, mx, c, d, **{**lim, **kv, **(extra or {})})
        toring = W if side == E else E; toside = E if side == E else W
        if inp: self.add(f"{key}_in", hand, hx, c - 1, toring, **(flt(*infilter) if infilter else {}))
        if out: self.add(f"{key}_out", "long-handed-inserter", hx, c, toside, **(flt(*outfilter) if outfilter else {}))
        if pole: self.pole(hx, c + 1)
        elif in2: self.add(f"{key}_in2", hand, hx, c + 1, toring, **(flt(*infilter) if infilter else {}))
        if limit: self.hubnet.append(k)
        return k

NBILL = {"iron-plate": 130, "copper-plate": 70, "steel-plate": 20, "iron-gear-wheel": 40, "copper-cable": 60, "electronic-circuit": 50, "advanced-circuit": 14, "pipe": 8, "iron-stick": 6, "plastic-bar": 20, "coal": 40, "sulfur": 30,
         "carbon": 110, "ice": 40, "calcite": 10, "stone-brick": 15, "stone": 3, "battery": 4, "processing-unit": 8, "engine-unit": 4, "electric-engine-unit": 8, "low-density-structure": 12, "inserter": 14, "transport-belt": 14,
         "automation-science-pack": 8, "logistic-science-pack": 8, "chemical-science-pack": 8, "space-science-pack": 8, "production-science-pack": 8, "utility-science-pack": 8, "military-science-pack": 8}
MORE = {"assembling-machine-1": 1, "electric-furnace": 1, "productivity-module": 6, "rail": 12, "flying-robot-frame": 1, "stone-wall": 8, "grenade": 4, "firearm-magazine": 6, "piercing-rounds-magazine": 4, "fast-inserter": 1, "underground-belt": 2}
SBILL = {"iron-ore": 90, "copper-ore": 70, "iron-plate": 60}
CHUNK = {"metallic-asteroid-chunk": 18, "carbonic-asteroid-chunk": 16, "oxide-asteroid-chunk": 10}
OVER = {"iron-ore": 300, "copper-ore": 150, "iron-plate": 600, "copper-plate": 400, "carbon": 500, "sulfur": 200, "ice": 300, "calcite": 150}
# what the free builder keeps in the hub, by stage; it makes the first of these (in the game's order) that is short
BUILD1 = {"pipe": 60, "stone-wall": 20, "grenade": 10, "piercing-rounds-magazine": 10}
BUILD2 = {"inserter": 30, "transport-belt": 40, "pipe": 80, "fast-inserter": 2, "medium-electric-pole": 5, "iron-stick": 10}


ROWS0 = {W: [16, 6, -4, -14, -24, -34], E: [36, 26, 16, 6, -4, -14, -24, -34]}


def ship(stage=9, build1=BUILD1, build2=BUILD2, am="assembling-machine-2", more=True):
    s = Ship(); early = stage < 2; ROWS = {k: v + [-44] for k, v in ROWS0.items()} if stage == 13 else ROWS0
    if stage == 13: build2 = {**build2, "gun-turret": 6, "firearm-magazine": 400}
    if early: am = "assembling-machine-1"
    # ---- south: crushers and furnaces
    fly = stage in (10, 13); STOP = -56 if fly else -41; FY = -53 if fly else -38
    B = Spine(s, "S", STOP, {**SBILL, **({"carbon": 30, "ice": 16} if fly else {})}, rhand="bulk-inserter", south=True)
    def furnace(key, side, c, recipe):
        src = {"iron-plate": "iron-ore", "copper-plate": "copper-ore", "steel-plate": "iron-plate"}[recipe]
        B.cell(side, c, key, "electric-furnace", (recipe, {"iron-plate": 500, "copper-plate": 400, "steel-plate": 300}[recipe]), infilter=[src])
    def crusher(key, side, c, recipe, lim, outs):
        chunk = recipe.replace("advanced-", "").replace("-crushing", "-chunk")
        k = B.cell(side, c, key, "crusher", lim, mx=-3 if side == W else 4, pole=False, infilter=[chunk], outfilter=outs, recipe=recipe)
        B.add(f"{key}_back", "inserter", -2 if side == W else 2, c + 1, W if side == W else E, **flt(chunk))
        B.machines.append(k)
    Y = [-11 - 3 * k for k in range(9)]
    for i, c in enumerate(Y):
        if i % 2 == 0:
            furnace(f"fw{i}", W, c, ["iron-plate", None, "iron-plate", None, "copper-plate", None, "iron-plate", None, "steel-plate"][i])
            furnace(f"fe{i}", E, c, ["iron-plate", None, "copper-plate", None, "steel-plate", None, "iron-plate", None, "steel-plate"][i])
    if not early:      # the two furnaces nearest the hub take ore straight off the return belt: its two hands into the hub are what the south can pass at most
        for k in ("fw0_in", "fe0_in"): n, x, y, d, kv = s.e[k]; s.e[k] = ("long-handed-inserter", x, y, FLIP[d], kv) if False else ("long-handed-inserter", x, y, d, kv)
    M, C, O = ["iron-ore", "copper-ore"], ["carbon", "sulfur"], ["ice", "calcite"]
    crusher("cm1", W, Y[1], "advanced-metallic-asteroid-crushing", ("copper-plate", 250), M)
    crusher("cm2", E, Y[1], "advanced-metallic-asteroid-crushing", ("copper-plate", 250), M)
    crusher("cc1", W, Y[3], "carbonic-asteroid-crushing", ("carbon", 150), C)
    crusher("cc2", E, Y[3], "advanced-carbonic-asteroid-crushing", ("sulfur", 200), C)
    crusher("co1", W, Y[5], "oxide-asteroid-crushing", ("ice", 300), O)
    crusher("co2", E, Y[5], "advanced-oxide-asteroid-crushing", ("calcite", 100), O)
    crusher("cm3", W, Y[7], "metallic-asteroid-crushing", ("iron-ore", 60), M)
    # chunk feeders along both edges, joining the ring by its far end
    for side, x0 in ((W, -1), (E, 1)):
        rows = ROWS[side]; X = 15 * x0; n = 0
        for y in range(rows[0], FY, -1): B.add(f"feed{side}{n}", "transport-belt", X, y, N); n += 1
        end = 3 * x0 if fly else x0      # flying, the belts carry rounds beside the chunks: hands take the chunks off at the end
        for x in range(X, end, -x0):
            if x == (5 if fly else 3) * x0: setattr(B, "rd" + side, f"feed{side}{n}")
            B.add(f"feed{side}{n}", "transport-belt", x, FY, E if side == W else W, **(READ if x == (5 if fly else 3) * x0 else {})); n += 1
        if fly:
            for y in (FY, FY - 1): B.add(f"feed{side}{n}", "transport-belt", end, y, N); n += 1; B.add(f"over{side}{y - FY}".replace("-", "m"), "fast-inserter", 2 * x0, y, side, **flt(*CHUNK))
        else:
            n = 0      # and from the stern
            for x in range(14 * x0, 2 * x0, -x0):
                B.add(f"stern{side}{n}", "transport-belt", x, -43, E if side == W else W, **(READ if x == 3 * x0 else {})); n += 1
            setattr(B, "rs" + side, f"stern{side}{n - 1}")
            for y in (-43, -42, -41): B.add(f"stern{side}{n}", "transport-belt", 2 * x0, y, S); n += 1
            B.add(f"stern{side}{n}", "transport-belt", 2 * x0, -40, E if side == W else W)
            for i, x in enumerate((7, 14)):
                B.add(f"cols{side}{i}", "asteroid-collector", x * x0, -46, N, circuit_set_filters=True)
                B.add(f"hands{side}{i}", "inserter", x * x0, -44, N, use_filters=True, circuit_set_filters=True); B.pole((x + 1) * x0, -44)
        for i, y in enumerate(rows):
            B.add(f"col{side}{i}", "asteroid-collector", 18 * x0, y, side, circuit_set_filters=True)
            B.add(f"hand{side}{i}", "inserter", 16 * x0, y, W if side == W else E, use_filters=True, circuit_set_filters=True)
            B.pole(16 * x0, y - 1)
            if y > -10 or (stage == 13 and y == -34): B.pole(16 * x0, y - 6)
        for g in range(4):
            b = -10 - 7 * g
            for r in (b - 1, b - 4):
                for k, x in enumerate((13, 10, 7)): B.add(f"sun{side}{g}_{-r}_{k}", "solar-panel", x * x0, r)
            for x in (12, 7): B.pole(x * x0, b - 6)
    n, x, y, d, kv = s.e.pop("Sring%d" % 0) if "Sring0" in s.e else (None,) * 5
    far = B.key_at(-1, STOP + 2); n, x, y, d, kv = s.e.pop(far); s.e["Sfar"] = (n, x, y, d, dict(circuit_read_hand_contents=True, circuit_contents_read_mode=2)); s.cell[x, y] = "Sfar"
    K = B.add("chunkK", "constant-combinator", -5, STOP + 1, N, **const({k: 4 * v for k, v in CHUNK.items()} if fly else CHUNK)); D = B.add("chunkD", "decider-combinator", -4, STOP + 1, N, **WANT)
    s.net("red", [K, D + ".in"]); s.net("green", [D + ".in", "Sfar", B.rdW, B.rdE] + ([] if fly else [B.rsW, B.rsE]))
    chunky = [f"{h}{q}{i}" for q in (W, E) for i in range(len(ROWS[q])) for h in ("hand", "col")] + ([] if fly else [f"{h}{q}{i}" for q in (W, E) for i in (0, 1) for h in ("hands", "cols")])
    if fly: engines(s, B)
    if stage == 10: chunky += bow(s, B)
    if stage in (12, 13): chunky += rim(s, B, stage == 13, ROWS)
    s.net("red", [D + ".out"] + B.poles + chunky)
    # ---- north: assembly and fluids
    quick = not early and stage != 9      # stage 11: s9 with quick belts and big hands in the north
    A = Spine(s, "N", -65 if stage == 10 else -61, {**NBILL, **(MORE if more else {}), **({"firearm-magazine": 120} if fly else {})}, belt="fast-transport-belt" if quick else "transport-belt"); A.bulk = quick
    def asm(key, side, c, recipe, lim, item=None, entity=None, **kw):
        A.cell(side, c, key, entity or am, (item or recipe, lim), recipe=recipe, **kw)
    asm("gear", E, -11, "iron-gear-wheel", 100)
    asm("cable", E, -14, "copper-cable", 200)
    asm("ec", E, -18, "electronic-circuit", 400)
    A.add("cable_ec1", "inserter", 3, -16, S); A.add("cable_ec2", "inserter", 4, -16, S)
    asm("red", E, -21, "automation-science-pack", 600)
    asm("green", E, -24, "logistic-science-pack", 600)
    asm("eng", E, -30, "engine-unit", 50)
    A.cell(E, -36, "u1", am, set_recipe=True); A.cell(W, -49, "u2", am, set_recipe=True)
    if early:
        for y in (-26, -32, -38, -41, -44, -56): A.pole(2, y)
        for y in (-10, -16, -22, -28, -34, -40, -45, -51): A.pole(-2, y)
    if not early:
        asm("blue", E, -27, "chemical-science-pack", 2000)
        asm("adv", E, -33, "advanced-circuit", 100)
        asm("adv2", E, -39, "advanced-circuit", 100)
        asm("lds", E, -42, "low-density-structure", 25)
        asm("white", E, -45, "space-science-pack", 600)
        asm("purple", W, -52, "production-science-pack", 200)
        asm("yellow", W, -55, "utility-science-pack", 200)
        asm("mil", W, -58, "military-science-pack", 150)
        asm("frame", E, -57, "flying-robot-frame", 20)
    for i, c in enumerate((-48, -51, -54)):
        A.cell(E, c, f"lab{i}", "lab", out=False)
        if i < (2 if early else 3) and not early or i < 2:
            A.add(f"lab{i}_h", "inserter", 6, c, W); A.add(f"lab{i}b", "lab", 8, c); 
            if not early: A.add(f"lab{i}_h2", "inserter", 10, c, W); A.add(f"lab{i}c", "lab", 12, c)
            A.pole(6, c + 1)
            if not early: A.pole(10, c + 1)
    # fluids: the pipes as routed, the machines gated
    chem = {"w1": (-11, None, False), "w2": (-20, None, False), "c1": (-14, ("coal", 30), True), "c2": (-17, ("coal", 30), True), "s1": (-24, None, False), "r1": (-31, None, False), "pu": (-37, ("processing-unit", 30), True),
            "b1": (-40, ("battery", 100), True), "p1": (-43, ("plastic-bar", 100), True), "ee": (-46, ("electric-engine-unit", 50), True)}
    if not early:
        for l in open(H + "/out/fluids.fkp"):
            p = l.split()
            if p[0] != "e": continue
            x, y = map(int, p[3].split(",")); d = p[4] if p[4] in "NESW" else N; kv = dict(a.split("=") for a in p[4:] if "=" in a and not a.startswith("net="))
            k = p[1].split("/")[0]
            if k in chem:
                c, lim, out = chem[k]; A.cell(W, c, k, p[2], lim, d, out=out, mx=x, pole=k != "r1", **kv)
                if k == "r1": A.pole(-2, -30)
            else: s.add(p[1].replace("~", "f_").replace("/", "_"), p[2], x, y, d, **kv)
        for x, y in ((-10, -26), (-10, -35), (-10, -43)): A.pole(x, y)
        # coal is made only while the hold is short of it and has sulfur to spare: else blue science goes without
        g = {"type": "virtual", "name": "signal-C"}
        gate = A.add("coalgate", "decider-combinator", -7, -9, N, decider_conditions={"conditions": [{"first_signal": sig("coal"), "comparator": "<", "constant": 30}, {"first_signal": sig("sulfur"), "comparator": ">", "constant": 15, "compare_type": "and"}], "outputs": [{"signal": g, "copy_count_from_input": False}]})
        A.hubnet.append(gate + ".in"); s.net("red", [gate + ".out", "c1", "c2"])
        s.e["r1"][4].update(cond("coal", ">", 8)); A.hubnet.append("r1")      # and the refinery leaves some coal for plastic and grenades, which come after it on the ring
        for k in ("c1", "c2"): s.e[k][4].update(circuit_enabled=True, circuit_condition={"first_signal": g, "comparator": ">", "constant": 0})
    if stage == 13:      # rounds are made by u1; from the ring's tip a hand a side lays them on the belts that run round the ship
        for side, x0 in ((W, -1), (E, 1)): A.add(f"mag{side}", "bulk-inserter", 2 * x0, -61, W if x0 > 0 else E, **flt("firearm-magazine")); A.pole(2 * x0, -60)
    if stage == 10:      # rounds: two makers fill the hold, and from the ring's tip hands lay them on the belts that run round the ship
        for side, x0 in ((W, -1), (E, 1)):
            A.cell(side, -61, f"mag{side}", am, ("firearm-magazine", 3000), recipe="firearm-magazine", hand="fast-inserter"); A.pole(2 * x0, -63)
            for y in (-65, -64): A.add(f"mag{side}{y + 65}", "bulk-inserter", 2 * x0, y, W if x0 > 0 else E, **flt("firearm-magazine"))
    # the free builders' recipes: u1 on the east poles' red wire, u2 on the west poles'
    for i, (bill, ux, side) in enumerate(((build1, 13, E), (build2, -9, W))):
        K2 = A.add(f"UK{i}", "constant-combinator", ux - (1 if i == 0 else -1), -7, N, **const(bill)); D3 = A.add(f"UD{i}", "decider-combinator", ux, -7, N, **WANT)
        s.net("red", [K2, D3 + ".in"]); A.hubnet.append(D3 + ".in")
        ps = [p for p in A.poles if s.e[p][1] == (2 if side == E else -2)]
        if i == 0: ps.append(A.post)
        else: ps.append(A.pole(-7, -7))
        s.net("red", [D3 + ".out", f"u{i + 1}"] + ps)
    if not early:      # overboard: when the hold has too much of a thing, a hand throws it off the ship. Without this the hold fills, the return belts stop and so does everything
        ov = [B.add(f"over{i}", "long-handed-inserter", x, -9, W if x > 0 else E, use_filters=True, circuit_set_filters=True) for i, x in enumerate((2, -2))]      # (a cargo bay gives a hand nothing, so they take from the return belt just before the hub)
        K3 = B.add("OVK", "constant-combinator", -7, -7, N, **const(OVER)); D4 = B.add("OVD", "decider-combinator", -6, -7, N, **TOOMUCH)
        s.net("red", [K3, D4 + ".in"]); s.net("red", [D4 + ".out"] + ov); B.hubnet.append(D4 + ".in")
    # ---- wires: copper, and the hub's stock on green, over every pole
    poles = [k for k, v in s.e.items() if v[0] == POLE]
    for sp in (A, B): s.net("copper", sp.poles)
    s.bridge(A, B)
    for sp in (A, B): s.net("green", [sp.post] + sp.hubnet + [p for p in sp.poles if p != sp.post])
    for i, (x, y) in enumerate(((-6, -2), (-6, 2), (6, -2), (6, 2), (-10, -2), (-10, 2))): s.add(f"bay{i}", "cargo-bay", x, y)
    return s


def bow(s, B, ROWS=ROWS0):
    """the front: a belt with rounds on one lane and chunks on the other runs from the bow round both sides; guns and collectors stand along it. Real cells here. Returns what hears which chunks are wanted"""
    def pole(x, y): k = s.add(f"bow{x}_{y}".replace("-", "m"), POLE, x, y); B.poles.append(k)
    def gun(k, x, y, hx, hy, d): s.add(f"gun{k}", "gun-turret", x, y); s.add(f"gun{k}_in", "inserter", hx, hy, d)
    hear = []
    for side, q, inward in ((W, -1, E), (E, 1, W)):
        out = side; edge = -21 if q < 0 else 15; m = -1 if q < 0 else 0
        run = [(3 * q, -65, S), (3 * q, -64, S), (3 * q, -63, out), (4 * q, -63, out), (5 * q, -63, out), (6 * q, -63, N), (6 * q, -64, N), (6 * q, -65, N)] + [(x, -66, inward) for x in range(6 * q, m, -q)] + [(m, -66, N)]
        run += [(x, -67, out) for x in range(m, edge, q)]
        run += [(edge, y, S) for y in range(-67, -19 if q < 0 else -37)]
        if q < 0: run += [(x, -19, E) for x in range(-21, -15)] + [(-15, -19, S), (-15, -18, S)]
        for i, (x, y, d) in enumerate(run): s.add(f"bow{side}{i}", "transport-belt", x, y, d)
        for i, x in enumerate((-17, -8) if q < 0 else (5,)):
            s.add(f"colf{side}{i}", "asteroid-collector", x, -70, N, circuit_set_filters=True); s.add(f"handf{side}{i}", "inserter", x, -68, N, use_filters=True, circuit_set_filters=True); hear += [f"colf{side}{i}", f"handf{side}{i}"]
        for x in (-20, -13, -11, -4, -1) if q < 0 else (2, 8, 10, 13, 15): gun(f"f{side}{x}".replace("-", "m"), x, -69, x, -68, S)
        for x in (-19, -14, -9, -3) if q < 0 else (4, 9, 14): pole(x, -68)
        for y in (-65, -61, -57, -53, -49, -45, -41, -37, -33, -29, -25) if q < 0 else (-65, -61, -57, -53, -49, -45):
            gun(f"s{side}{-y}", -23 if q < 0 else 18, y, -22 if q < 0 else 16, y, inward)
            if y % 8 == 3: pole(-22 if q < 0 else 16, y + 1)
    for side, q, inward in ((W, -1, E), (E, 1, W)):
        for i, y in enumerate(ROWS[side]): B.add(f"gung{side}{i}", "gun-turret", -17 if q < 0 else 18, y - 4); B.add(f"gung{side}{i}_in", "inserter", 16 * q, y - 4, inward)
    return hear


def rim(s, B, armed=False, ROWS=ROWS0):
    """a belt from the bow round both sides of the north half, with ten more collectors along it; armed: rounds on its other lane and guns between the collectors. Real cells. Returns what hears which chunks are wanted"""
    def pole(x, y): k = s.add(f"rim{x}_{y}".replace("-", "m"), POLE, x, y); B.poles.append(k)
    def gun(k, x, y, hx, hy, d): s.add(f"gun{k}".replace("-", "m"), "gun-turret", x, y); s.add(f"gun{k}_in".replace("-", "m"), "inserter", hx, hy, d)
    hear = []; F = -63
    for side, q, inward in ((W, -1, E), (E, 1, W)):
        edge = -21 if q < 0 else 15; m = -1 if q < 0 else 0; run = []
        if armed: run = [(3 * q, -61, S), (3 * q, -60, side), (4 * q, -60, side), (5 * q, -60, side), (6 * q, -60, N), (6 * q, -61, N)] + [(x, F + 1, inward) for x in range(6 * q, m, -q)] + [(m, F + 1, N)]
        run += [(x, F, side) for x in range(m, edge, q)] + [(edge, y, S) for y in range(F, -19 if q < 0 else -37)]
        if q < 0: run += [(x, -19, E) for x in range(-21, -15)] + [(-15, -19, S), (-15, -18, S)]
        for i, (x, y, d) in enumerate(run): s.add(f"rim{side}{x}_{y}".replace("-", "m"), "transport-belt", x, y, d)
        def col(k, x, y, hx, hy, d): s.add(f"colr{k}", "asteroid-collector", x, y, d, circuit_set_filters=True); s.add(f"handr{k}", "inserter", hx, hy, d, use_filters=True, circuit_set_filters=True); hear.extend([f"colr{k}", f"handr{k}"])
        for i, x in enumerate((-4, -14) if q < 0 else (5,) if armed else (5, 13)): col(f"f{side}{i}", x, F - 3, x, F - 1, N); pole(x + (1 if q > 0 else 2), F - 1)
        if armed and q > 0: pole(14, F - 1)
        if q < 0: pole(-9, F - 1); pole(-20, F - 1)
        for i, y in enumerate((-58, -48, -38, -28) if q < 0 else (-57, -47)): col(f"s{side}{i}", -24 if q < 0 else 18, y, -22 if q < 0 else 16, y, side); pole(-22 if q < 0 else 16, y + 1)
        for y in (-53, -43, -33, -23) if q < 0 else (-61, -52, -42): pole(-22 if q < 0 else 16, y)
        if armed:
            for x, hx in ((-1, -1), (-7, -7), (-10, -10), (-17, -17), (-20, -21)) if q < 0 else ((2, 2), (8, 8), (10, 10), (12, 12), (14, 13), (16, 15)): gun(f"f{x}", x, F - 2, hx, F - 1, S)
            for y in (-61, -55, -45, -35, -25) if q < 0 else (-60, -54, -50, -44): gun(f"s{side}{y}", -23 if q < 0 else 18, y, -22 if q < 0 else 16, y, inward)
            for i, y in enumerate(ROWS[side]): B.add(f"gung{side}{i}", "gun-turret", -17 if q < 0 else 18, y - 4); B.add(f"gung{side}{i}_in", "inserter", 16 * q, y - 4, inward)
    return hear


def engines(s, B):
    for l in open(H + "/out/stern.fkp"):
        p = l.split()
        if p[0] != "e": continue
        x, y = map(int, p[3].split(",")); d = p[4] if len(p) > 4 and p[4] in "NESW" else N; kv = dict(a.split("=") for a in p[4:] if "=" in a and not a.startswith("net="))
        k = p[1].split("/")[0]
        if p[2] == "chemical-plant": B.cell(W, -1 - y, k, p[2], None, FLIP[d], out=False, **kv)
        else: s.add(p[1].replace("~", "e_").replace("/", "_"), p[2], x, y, d, **kv)
    for y in (-37, -40, -43, -46, -49, -52): B.pole(2, y + 1 if y < -37 else y)


def near(self, x, y, r=8.5):
    y = -1 - y if self.south else y
    return list(self.poles)


Spine.poles_near = near


def bridge(self, A, B):
    """the two spines' poles are joined past the hub by one pole beside the bays"""
    k = self.add("mid", POLE, 8, 0); self.w += [("copper", k, a.post) if self.dist(k, a.post) < 9 else exec("raise SystemExit('bridge')") for a in (A, B)]
    self.net("green", [k, A.post]); self.net("green", [k, B.post])


Ship.bridge = bridge

if __name__ == "__main__":
    st = sys.argv[1] if len(sys.argv) > 1 else "s9"
    s = ship(int(st[1:])); s.write(st); s.lay_floor(st)
    b = s.bom(); json.dump(b, open(f"{H}/out/{st}_bom.json", "w"), indent=1)
    print(st, len(s.e), "pieces", len(s.w), "wires", s.nfloor, "floor"); print(dict(sorted(b.items(), key=lambda t: -t[1])))
