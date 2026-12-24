"""north.py: the northern works. Ring 4 carries what rockets are made of; oil gives it acid, lubricant and rocket fuel, and more circuit columns stand beside the first."""
from labs import *
from fk.api import read_layout

def coalhand(w):
    """The pit cannot keep up with the plastic: two hands take coal off the mine's belt for the store. Another takes ore, for concrete."""
    with w.stage("hands"):
        for y in (55, 56): w.put("fast-inserter", 34, y, "W", logi=("coal", "<", 600)); w.put("passive-provider-chest", 35, y)
    with w.stage("orehand"):
        w.put("inserter", 10, 65, "N", logi=("iron-ore", "<", 200)); w.put("passive-provider-chest", 10, 66)
        w.autopoles("orehand", "iron2", [w.at[10, 65]])

def chests(w):
    """Chests that make chests: steel, then the logistic kinds, each column of ring 2 feeding the one across."""
    r = w.r2; A = dict(am="assembling-machine-2"); lines = [w.clear(r.xc(k) - 1, 25, r.xc(k) + 1, 28) for k in (1, 2)]      # two engine makers give way: further east no port reaches
    for k, i, st in ((1, "storage-chest", "chests1"), (2, "passive-provider-chest", "chests2")):          # the first pair stands on what the spidertron's trunk and the kit hold: an iron chest and a storage chest
        r.inner("L", k, "steel-chest", 20, st, chest="iron-chest" if k == 1 else "storage-chest", **A); r.inner("U", k, i, 20, st, chain=True, **A)
        if k == 1:                       # an iron chest is on no network: a wire says what it holds
            x = r.xc(1); c = w.at[x, 30]
            for e in (w.at[x, 33], w.at[x, 31]): e.attrs.update(circuit_enabled=True, circuit_condition=cond(("steel-chest", "<", 5))); w.link(c, e, "green")
    return lines

def chem(w):
    """The oil works as the router grew them: what it dropped goes to robots, what it added comes as a stage."""
    new = read_layout("out/oil2_raw.fkp"); way = {0: "N", 4: "E", 8: "S", 12: "W", None: "N"}
    have = {(e.name, e.x, e.y, e.d, e.attrs.get("ug")): e for k, e in w.ents.items() if k.startswith("w/Loil")}
    want = {}
    for k, e in new.entities.items(): x, y = new.xy(e); want[e.name, x, y, way[new.dir(e)], dict(e.attrs).get("ug")] = (k, e)
    sym = lambda t: t if t[0] != "pipe" else t[:3] + ("N", None)
    have = {sym(t): e for t, e in have.items()}; want = {sym(t): v for t, v in want.items()}; lines = []
    for t, e in have.items():
        if t in want: continue
        if e.name not in ("pipe", "pipe-to-ground"): raise SystemExit(f"the router moved {t}")
        lines += [w.clear(e.x, e.y, e.x, e.y)]
    r = w.r4; red = lambda i, op, n: dict(on=(i, op, n), wire="red:oil")
    with w.stage("oil2"):
        for t, (k, e) in sorted(want.items()):
            if t in have: continue
            n, x, y, d, _ = t; a = {p: v for p, v in dict(e.attrs).items() if p in ("ug", "recipe")}
            if "recipe" in a: a["recipe"] = str(a["recipe"]).split("@")[0]
            c = a.get("recipe")
            if y == -37 and x >= 45: r.outer("T", (x - 45) // 3, c, {"electric-engine-unit": 30, "processing-unit": 30, "battery": 30}[c], "ring4_b", am=n, inp="fast-inserter"); continue
            kw = {"sulfuric-acid": red(c, "<", 15000), "lubricant": red(c, "<", 15000), "solid-fuel-from-light-oil": red("rocket-fuel", "<", 60), "rocket-fuel": red("rocket-fuel", "<", 60), "concrete": dict(logi=("concrete", "<", 1000))}.get(c, {})
            if n == "storage-tank": kw = dict(wire="red:oil")
            w.put(n, x, y, d, key="Loil2" + k.replace("/", "_").replace("+", "").replace("=", ""), **a, **kw)
        # acid and concrete share a chest: each hand takes only what its machine wants
        w.put("requester-chest", 35, -37, request_filters=request(iron_plate=20, sulfur=50, stone_brick=100, iron_ore=50)); w.put("inserter", 34, -37, "E"); w.put("inserter", 36, -37, "W")
        w.put("inserter", 38, -35, "N"); w.put("passive-provider-chest", 38, -34)
        # solid fuel from hand to hand, rocket fuel on a belt
        for y in (-20, -14):
            w.put("inserter", 30, y, "E", **red("rocket-fuel", "<", 60)); w.put("inserter", 34, y, "W", **red("rocket-fuel", "<", 60))
            for x in (28, 36): w.put("inserter", x, -18 if y == -20 else -16, "N" if y == -20 else "S")
        b = w.belt([(27, -17), (38, -17), (38, -31), (40, -31)]); read_belt(b[3]); w.hang(b[3], "red", "oil")
    r.gate(41, -31, "E", "rocket-fuel", 30, "oil2")
    return lines

def ring4(w):
    r = Ring(w, -34, "ring4", n=14, st="ring4_a", x0=42); w.r4 = r; st = "ring4_a"
    with w.stage(st):
        w.pole(41, -18, "ring4") if False else None
        # plastic: off its belt
        e = w.at.pop((40, -40)); del w.ents[e.key]; w.put("splitter", 40, -39, "E"); w.belt([(41, -39), (41, -34)])
    r.gate(41, -33, "E", "plastic-bar", 80, st) if False else None
    with w.stage(st): pass
    return r

def ring4in(w):
    r = w.r4; st = "ring4_a"
    with w.stage(st): w.pole(43, -21, "ring4") if (43, -21) not in w.at else None
    r.gate(41, -33, "E", "plastic-bar", 80, st)
    # circuits: four more columns, their own belt; copper, iron and circuits go on north together
    N, X, Y, n = "circ2", 65, 4, 4; r2 = "circuits2"
    with w.stage(r2):
        w.belt([(64, 4), (78, 4), (78, -20)]); w.belt([(64, 14), (79, 14), (79, -20)])
        o = w.belt([(65, 15), (81, 15), (81, -20)]); read_belt(o[2]); w.hang(o[2], "red", N)
        w.pole(77, 9, N); w.pole(77, 13, N)
        for k in range(n):
            x = X + 1 + 3 * k; c = dict(on=("electronic-circuit", "<", 160), wire="red:" + N)
            w.put("fast-inserter", x, Y + 1, "N"); w.put("assembling-machine-2", x, Y + 3, recipe="copper-cable", **c)
            w.put("fast-inserter", x, Y + 5, "N"); w.put("inserter", x + 1, Y + 5, "N"); w.put("assembling-machine-2", x, Y + 7, recipe="electronic-circuit", **c)
            w.put("fast-inserter", x - 1, Y + 9, "S"); w.put("long-handed-inserter", x + 1, Y + 9, "N")
            if k % 2 == 0:
                for y in (Y + 1, Y + 5, Y + 9): w.pole(x + (1 if y != Y + 5 else -1), y, N) if y != Y + 9 else w.pole(x, y, N)
        w.ug(81, -21, "N", 2); w.belt([(81, -24), (79, -24)]); w.belt([(79, -24), (79, -24)]) if False else None
    r.gate(78, -21, "N", "copper-plate", 110, r2); r.gate(79, -21, "N", "iron-plate", 60, r2)
    e = w.at[79, -24]; e.d = "S"
    r.gate(79, -23, "S", "electronic-circuit", 120, r2)

def bridge24(w):
    """Ring 2 gives ring 4 steel, red circuits and engines."""
    st = "bridge24"
    with w.stage(st):
        a = w.belt([(42, 30), (42, 29), (41, 29), (41, 28)]); w.ug(41, 27, "N", 4); w.ug(41, 22, "N", 4); w.belt([(41, 17), (41, 17)]) if False else w.put("transport-belt", 41, 17, "N"); w.ug(41, 16, "N", 4)
        b = w.belt([(41, 11), (41, -24)]); b[-1].d = "E"
        for y in (26, 19, 12, 5, -2, -9, -16): 
            x = next(x for x in (43, 39, 40, 42, 37) if (x, y) not in w.at); w.pole(x, y, "ring4")
    w._b = b
    bridge(w, st, [(43, 30, "E"), (43, 29, "E")], "ring2", "ring4", a[1], {"steel-plate": 50, "advanced-circuit": 40, "engine-unit": 20}, (39, 30), (39, 28))

def tops(w):
    r = w.r4; A = dict(am="assembling-machine-2"); st = "ring4_c"
    for k in (7, 8): r.outer("T", k, "flying-robot-frame", 10, st, **A)
    for k in range(9, 14): r.outer("T", k, "low-density-structure", 30, st, inp="fast-inserter", **A)
    # the silo, and who makes it
    with w.stage("silo"):
        w.put("rocket-silo", 53, -16, recipe="rocket-part", use_transitional_requests=True, on=("processing-unit", ">", 1), wire="red:ring4")
        for x, i in ((51, "low-density-structure"), (53, "processing-unit"), (55, "rocket-fuel")): w.put("fast-inserter", x, -21, "N", use_filters=True, filters=[{"index": 1, "name": i, "quality": "normal", "comparator": "="}], on=(i, ">", 2), wire="red:ring4")
    P = dict(chest="passive-provider-chest", **A)
    r.inner("U", 0, "rocket-silo", 1, st, **P)
    with w.stage(st):
        w.put("requester-chest", 48, -31, request_filters=request(concrete=500, pipe=100, steel_plate=200, space_platform_foundation=60))
        w.put("inserter", 47, -31, "E"); w.put("inserter", 49, -31, "W")
    r.inner("U", 2, "space-platform-starter-pack", 1, st, **P)
    for row, k, i, n in (("L", 4, "logistic-robot", 50), ("U", 4, "construction-robot", 50), ("U", 5, "solar-panel", 30)): r.inner(row, k, i, n, st, **P)
    # what a platform is made of
    for row, k, i, n in (("L", 0, "asteroid-collector", 4), ("L", 2, "crusher", 4), ("L", 6, "cargo-bay", 4), ("U", 6, "thruster", 4), ("U", 7, "accumulator", 20)): r.inner(row, k, i, n, "ring4_d", **P)

def mall2(w):
    r = w.r2; P = dict(chest="passive-provider-chest", am="assembling-machine-2")
    for k, i, n in ((3, "roboport", 2), (5, "space-platform-foundation", 200), (6, "electric-furnace", 6)): 
        r.inner("L", k, i, n, "mall2", inp="fast-inserter", **P)

def plant2(w):
    """The kit's reactor warms two exchangers and could warm four: the other side of it, with what the kit still holds."""
    with w.stage("plant2"):
        for x in range(-16, -8):
            for y in range(-30, -16): w.hard.discard((x, y))
        for x in (-14, -10):
            w.put("heat-pipe", x, -17); w.put("heat-exchanger", x, -18); w.put("steam-turbine", x, -22); w.put("steam-turbine", x, -27)
        w.put("pipe", -12, -18); w.pole(-12, -19, "main"); w.pole(-12, -24, "main")

def boards(w):
    """Bricks go from the first loop to the second too, for electric furnaces."""
    k = w.at[42, 37]; k.attrs["sections"] = board({"steel-plate": 40, PACKS[0]: 25, PACKS[1]: 25, "stone-brick": 12}); g = w.at[43, 26]; g.attrs["circuit_condition"] = cond(("copper-plate", "<", 120)); w.retune("board12", [k, g])

def padmaker(w):
    """Once the silo stands its maker makes the landing pad: the same chest of concrete serves both."""
    g = cond(("cargo-landing-pad", "<", 1)); m, h = w.at[45, -31], w.at[45, -29]; m.attrs.update(recipe="cargo-landing-pad", logistic_condition=g); h.attrs.update(logistic_condition=g); w.retune("padmaker", [m, h])

def ports2(w):
    """Ports for the two eastern rings: their stores were out of the robots' reach."""
    for st, x, y in (("port_n", 77, -27), ("port_e", 80, 31)):
        with w.stage(st): w.put("roboport", x, y)
        w.autopoles(st, "ring4" if y < 0 else "ring2", [w.at[x, y]])

def all_north():
    w = all_labs(); coalhand(w); w.chestlines = chests(w); ring4(w); lines = chem(w); ring4in(w); bridge24(w); tops(w); mall2(w); plant2(w); ports2(w); boards(w)
    with w.stage("oil2"): w.pole(32, -43, "oil")
    w.autopoles("oil2", "oil", [e for e in w.ents.values() if e.stage == "oil2"])
    w.autopoles("silo", "ring4", [e for e in w.ents.values() if e.stage == "silo"])
    return w, lines

if __name__ == "__main__":
    w, lines = all_north(); w.write(only=w.stages[w.stages.index("hands"):] + ["ring2_d"]); print("\n".join(w.chestlines))
    print(len(lines), "pipes dropped"); open("drop.inc", "w").write("\n".join(lines) + "\n")
    es = [e for e in w.ents.values() if e.name == "oil-refinery"]
    for e in es: e.attrs["recipe"] = "advanced-oil-processing"
    w.retune("advanced", es); padmaker(w); w.retune("siloauto", [w.at[53, -16]])
    for s in w.stages[w.stages.index("hands"):]: print(s, w.bill(s))
