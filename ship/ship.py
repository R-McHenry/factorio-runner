"""The fast ship. python ship.py -> out/ship.txt (blueprint string) and the drawing. y runs aft; the hub's middle is 0,0."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hull import *
AIM = {"front": ("huge", "big"), "launch": ("medium", "small"), "gun": ("medium", "small"), "flank": ("big", "huge"), "corner": ("big", "medium", "small")}      # who shoots at what
SKIP = tuple(int(x) for x in os.environ.get("SKIP", "").split(",") if x)      # launcher columns left empty: the works feed 16 launchers, and the four at the corners stand last on the belt
BARE = tuple(int(x) for x in os.environ.get("BARE", "2").split(",") if x)      # front columns (from the middle) with no rail: rounds are made at 13 a second, a rail fires 0.7
ROCK = ("metallic", "carbonic", "oxide", "promethium")
def aim(*sizes): return {"priority-list": [dict(index=i + 1, name=f"{z}-{k}-asteroid") for i, (z, k) in enumerate((z, k) for z in sizes for k in ROCK)], "ignore-unprioritised": True}
def bow(h, x0, x1, top, mag="firearm-magazine", skip=(), side=True):
    """rails, belt A (rounds and rockets a lane each), launchers, guns, belt B (magazines). Two middle columns -1 and 0 are left for the risers."""
    for side in (-1, 1):
        cols = [(-1 - 3 * (i + 1)) if side < 0 else (1 + 3 * i) for i in range(((-1 - x0) if side < 0 else (x1)) // 3)]
        for c in cols:
            if cols.index(c) not in BARE: h.put("railgun-turret", c, top, **aim(*AIM["front"])); h.hand(c + 1, top + 5, N, name="bulk-inserter")
            if (cols.index(c) * side) in skip or cols.index(c) in skip: continue
            h.put("rocket-turret", c, top + 8, **aim(*AIM["launch"])); h.hand(c + 1, top + 7, S, name="bulk-inserter")
        two = [(-1 - 2 * (i + 1)) if side < 0 else (1 + 2 * i) for i in range(((-1 - x0) if side < 0 else (x1)) // 2)]
        for i, c in enumerate(two):
            if i in (3, 8): h.put("substation", c, top + 11)
            else: h.put("gun-turret", c, top + 11, **aim(*AIM["gun"])); h.hand(c, top + 13, N, name="fast-inserter")
    out = 6 if side else 0
    if side:                                             # bench/hits.py: what tears the hull open are big rocks drifting in from 34 tiles beside it, out of the front rails' arc
        # a rail turns only 36 degrees each way, so it looks AFT along the flank from the bow's corner: 40 tiles of lane beside the hull
        for b in (x0 - 3, x1 + 1):
            h.put("railgun-turret", b, top + 8, S, **aim(*AIM["flank"])); h.hand(b + 1, top + 7, S, name="bulk-inserter")
            h.put("rocket-turret", b, top + 2, **aim(*AIM["corner"])); h.hand(b + 1, top + 5, N, name="bulk-inserter")
        for a, d in ((x0 - 8, W), (x1 + 4, E)):          # and one looks out sideways for what is still far off
            h.put("railgun-turret", a, top + 8, d, **aim(*AIM["flank"])); h.hand(a + 2, top + 7, S, name="bulk-inserter")
            h.put("rocket-turret", a + 1, top + 2, **aim(*AIM["corner"])); h.hand(a + 2, top + 5, N, name="bulk-inserter")
    h.belt((-1, top + 7), (-1, top + 6), (x0 - out, top + 6)); h.belt((0, top + 7), (0, top + 6), (x1 + out, top + 6)); h.split(-1, top + 8, N)
    h.belt((-1, top + 11), (-1, top + 9)); h.dive(-1, top + 18, N, 6)
    h.belt((-1, top + 15), (-1, top + 14), (x0, top + 14)); h.belt((0, top + 15), (0, top + 14), (x1, top + 14)); h.split(-1, top + 16, N)
    # the hub's north side feeds them: rounds from the west, rockets from the east, magazines round the corner
    h.belt((0, -7), (0, top + 17)); h.belt((-1, -6), (-1, top + 19)) if top + 19 < -6 else h.belt((-1, -6), (-1, -6, N))
    h.belt((-2, -6), (-2, -6, E)); h.hand(-2, -5, N, "railgun-ammo"); h.belt((0, -6), (0, -6, W)); h.hand(0, -5, N, "explosive-rocket")
    h.belt((1, -6), (1, -7), (1, -7, W)); h.hand(1, -5, N, mag)
def engine(h, n, x0, y0):
    """n thrusters edge to edge, every second two rows lower. Rows: y0 fuel main, y0+2 oxidizer main (dives under the fuel's risers), y0+3 thrusters (bench/rigs.py tells why)"""
    x1 = x0 + 4 * n - 1; fuel, ox, dives = set(), set(), []
    for i in range(n):
        a = x0 + 4 * i; low = i % 2; h.put("thruster", a, y0 + 3 + 2 * low)
        if low: ox.add((a, y0 + 3)); fuel.add((a + 3, y0 + 3)); h.floor(a, y0 + 3, a + 3, y0 + 4)
    fuel.add((x0 - 1, y0 + 3)); fc = {x for x, y in fuel}
    ox |= {(x1 + 1, y) for y in range(y0 + 2, (y0 + 3 if n % 2 else y0 + 5) + 1)}
    for x in fc: fuel |= {(x, y0 + 2), (x, y0 + 1)}
    fuel |= {(x, y0) for x in range(x0 - 1, max(fc) + 1)}
    for x in range(x0 + 4, x1 + 1):           # not over the first thruster: there the row would touch the first fuel riser and mix
        if x in fc or x + 1 in fc: continue
        if x - 1 in fc and x - 1 >= x0: continue
        ox.add((x, y0 + 2))
    h.pipes("fuel", sorted(fuel)); h.pipes("ox", sorted(ox))
    for x in fc:
        if x >= x0: h.pdive("ox", x - 1, y0 + 2, E, 2)
    h.floor(x0, y0 + 1, x1, y0 + 2)
P3, S3, E3 = "productivity-module-3", "speed-module-3", "efficiency-module-3"
RKT, RND, MAG = "explosive-rocket", "railgun-ammo", "firearm-magazine"
def beacon(h, x, y, kind=((S3, 2),)): h.put("beacon", x, y, mods=list(kind))
ENDS = {"iron-ore-melting": [("iron", [(-1, -3), (1, -3)])], "copper-ore-melting": [("copper", [(-1, -3), (1, -3)])], "casting-iron": [("iron", [(-1, 3), (1, 3)])], "casting-steel": [("iron", [(-1, 3), (1, 3)])],
        "casting-copper-cable": [("copper", [(-1, 3), (1, 3)])], "cryo": [("water", [(-2, 3), (0, 3), (2, 3)])], "fluoroketone-cooling": [("hot", [(-2, 3), (0, 3), (2, 3)]), ("cold", [(-2, -3), (0, -3), (2, -3)])],
        "coal-synthesis": [("water", [(-1, -2), (1, -2)])], "explosives": [("water", [(-1, -2), (1, -2)])], "empty-fluoroketone-cold-barrel": [("cold", [(0, 2)])], "ice-melting": [("water", [(-1, 2), (1, 2)])],
        "advanced-thruster-fuel": [("water", [(-1, -2), (1, -2)]), ("fuel", [(-1, 2), (1, 2)])], "advanced-thruster-oxidizer": [("water", [(-1, -2), (1, -2)]), ("ox", [(-1, 2), (1, 2)])]}
def made(h, name, x, y, recipe, mods, d=N, **k):
    """a machine with its recipe; gives back its pipe ends by fluid"""
    h.put(name, x, y, d, recipe=recipe, recipe_quality="normal", mods=mods, **k); w, t = SIZE[name]
    return {f: h.ports(x, y, w, t, d, f, c) for f, c in ENDS.get("cryo" if name[:4] == "cryo" and recipe == "explosives" else recipe, [])}
LIMIT = {"iron-ore": 400, "copper-ore": 150, "carbon": 400, "sulfur": 400, "ice": 300, "calcite": 200, RND: int(os.environ.get("RNDMAX", 300)), RKT: 2000, MAG: 800}
def crusher(h, x, y, up, kind, gives, dump=()):
    """an advanced crusher (2 wide, 3 high) with its top left at x,y between a chunk belt and the product belt. up: the chunk belt is above it.
       gives: product, limit in the hub; dump: the by-product, thrown overboard when the hub is full of it; the crusher stops when the main product is full. Returned chunks always go overboard."""
    made(h, "crusher", x, y, f"advanced-{kind}-asteroid-crushing", [(P3, 2)])
    inn, out = (y - 1, y + 3) if up else (y + 3, y - 1)
    h.hand(x, inn, S if up else N, f"{kind}-asteroid-chunk")
    for i, g in enumerate(gives): h.hand(x + i, out, S if up else N, g, (g, "<", LIMIT[g]))
    # the waste runs in a column of its own, dives under the chunk belt and the beacons and goes overboard at the hull's edge (no holes inside the hull: Hull.fill tells why)
    X, d, a, b, e = (x + 3, N, y + 2, y, y - 6) if up else (x + 3, S, y, y + 2, y + 8)
    h.belt((X, a), (X, b)); h.dive(X, b + (-1 if up else 1), d, 5); h.hand(X - 1, e, W, name="bulk-inserter")   # onto the outlet; it lies open beside the hull between hands that throw everything off
    if x > -16:
        h.dive(X - 2, e, W, 4); h.belt((X - 7, e), (-25, e)); t = N if up else S; f = -1 if up else 1      # no further west: outside the bow's shade the arms are shot away
        for k in range(-25, -19): h.hand(k, e + f, t, name="bulk-inserter"); h.hole.add((k, e + 2 * f))
    h.hand(x + 2, y + 1, E, f"{kind}-asteroid-chunk")
    for i, g in enumerate(dump): h.hand(x + 2, y + 2 * i, E, g, (g, ">", LIMIT[g] - 1))
def sixth(h):
    """a sixth assembler of rounds: 18 rails fire 12.7 a second and five made 12.9, so after any interruption the store never came back and the ship died of it. Long hands reach over to the explosives' belt."""
    made(h, "assembling-machine-3", 15, 4, RND, [(S3, 4)]); h.hand(18, 4, W, "steel-plate"); h.hand(18, 5, W, "steel-plate")
    h.hand(13, 6, E, "explosives", name="long-handed-inserter"); h.hand(14, 5, W, RND, (RND, "<", LIMIT[RND])); h.belt((13, 5), (12, 5))      # from the side: onto the lane the explosives leave free
    cable = made(h, "foundry", 15, -2, "casting-copper-cable", [(P3, 2), (S3, 2)], E); h.hand(15, 3, S, "copper-cable"); h.hand(17, 3, S, "copper-cable")      # its own cable: the belt's lane is spent
    for x, y in ((20, 4), (20, 1)): beacon(h, x, y)
    return cable
def works(h):
    # ---- catching (four carbonic: with three the works starved past half way at 190 km/s, one metallic is plenty): collectors in the pocket west of the works, mouths west. chunk belts: carbon above (y -6), metal and oxide a lane each below (y 6)
    for y, k in ((-9, "carbonic"), (-6, "carbonic"), (-3, "carbonic"), (0, "carbonic"), (3, "metallic"), (6, "oxide")):
        h.put("asteroid-collector", -24, y, W, **{"chunk-filter": [dict(index=1, name=k + "-asteroid-chunk")]}); h.hand(-21, y + 1, E)
    h.belt((-20, -8), (-20, -7)); h.belt((-20, 1), (-20, -5)); h.belt((-20, -6), (-15, -6))
    h.belt((-20, 3), (-20, 5)); h.belt((-20, 8), (-20, 7)); h.belt((-20, 6), (-15, 6))
    # ---- crushing: product belt y 0 runs east to the hub's west side
    crusher(h, -19, -4, True, "carbonic", ("carbon", "sulfur"), ("carbon",)); crusher(h, -15, -4, True, "carbonic", ("carbon", "sulfur"), ("carbon",))
    crusher(h, -19, 2, False, "metallic", ("iron-ore", "copper-ore"), ("copper-ore",)); crusher(h, -15, 2, False, "oxide", ("ice", "calcite"), ("calcite",))
    h.belt((-19, 0), (-8, 0)); h.split(-7, -1, E); h.belt((-6, 0), (-6, 2)); h.belt((-6, -1), (-6, -2)); h.ents[-1]["direction"] = N
    # five hands into the store. A stack hand waits for a full hand of one thing, so it gets one thing only; each branch ends at a bulk hand that takes anything
    for y, w in ((-2, None), (-1, "carbon"), (0, "carbon"), (1, "iron-ore"), (2, None)): h.hand(-5, y, E, w, name="stack-inserter" if w else "bulk-inserter")
    for x in (-19, -16, -13): beacon(h, x, -9); beacon(h, x, 7)
    P = {}
    # ---- fuel and oxidizer, off the product belt
    P["ox"] = made(h, "chemical-plant", -9, -4, "advanced-thruster-oxidizer", [(P3, 3)]); h.hand(-8, -1, N, ("iron-ore", "calcite"), name="bulk-inserter")
    P["fu"] = made(h, "chemical-plant", -9, 2, "advanced-thruster-fuel", [(P3, 3)]); h.hand(-8, 1, S, ("carbon", "calcite"), name="bulk-inserter")
    for y, a in ((-3, "iron-ore"), (3, "carbon")): h.hand(-5, y, W, (a, "calcite"), name="long-handed-inserter")      # both also straight from the store
    h.put("cargo-bay", -6, -8); h.put("cargo-bay", -10, -10); [h.put("cargo-bay", x, y) for x, y in ((-6, -12), (-6, -16), (-10, -16))]      # spares decide how long it lives
            # bays lie on a grid of two
    # ---- water, coal, explosives (east). Seven beacons round the explosives plant; it gives south, onto a belt that swaps lanes at y 7
    P["ice"] = made(h, "chemical-plant", 2, -8, "ice-melting", [(P3, 3)]); h.hand(3, -5, N, "ice"); beacon(h, 6, -7); beacon(h, 9, -7); beacon(h, 12, -7)
    P["exp"] = made(h, "cryogenic-plant", 5, -4, "explosives", [(P3, 8)], E); h.hand(4, -1, E, "sulfur")
    for x, y in ((10, -4), (10, -1), (12, 2), (8, 3), (6, 6)): beacon(h, x, y)
    P["coal"] = made(h, "chemical-plant", 5, 2, "coal-synthesis", [(P3, 3)]); h.hand(4, 2, E, "carbon"); h.hand(4, 3, E, "sulfur"); h.hand(6, 1, N, "coal")
    h.hand(8, 1, S, "explosives"); h.hand(9, 1, S, "explosives")
    h.belt((8, 2), (11, 2), (11, 6)); h.belt((10, 7), (12, 7), (12, 19))            # sideloaded at 11,7: from here on explosives run in the east lane, the west lane is the rounds'
    # ---- rounds: X runs south past five assemblers, SC (steel and cable, a lane each) comes up on their far side
    for i in range(5):
        y = 7 + 3 * i; made(h, "assembling-machine-3", 14, y, RND, [(S3, 4)])
        h.hand(13, y + 2 * (i == 4), E, "explosives"); h.hand(13, y + 2 * (i != 4) - (i == 4) * 0, W, RND, (RND, "<", LIMIT[RND])); h.hand(17, y, W); h.hand(17, y + 1, W)
    for y in (7, 10, 13): beacon(h, 19, y)
    for y in (8, 11, 14, 17): beacon(h, 9, y)
    h.put("turbo-splitter", 11, 20, S, "normal", filter=dict(name=RND, quality="normal", comparator="="), output_priority="right")
    h.belt((11, 21), (7, 21), (7, 16), (0, 16)); h.belt((12, 21), (12, 22), (-22, 22))         # rounds go home; Z: explosives on its south lane, plates on its north lane
    # ---- rockets and magazines: Z below, O (what is done) above, beacons on both sides
    made(h, "assembling-machine-3", -22, 18, MAG, [(S3, 4)]); h.hand(-22, 21, N, "iron-plate"); h.hand(-21, 21, N, "iron-plate"); h.hand(-21, 17, N, MAG, (MAG, "<", LIMIT[MAG]))
    made(h, "assembling-machine-3", 4, 18, MAG, [(S3, 4)]); h.hand(4, 21, N, "iron-plate"); h.hand(5, 21, N, "iron-plate"); h.hand(4, 17, N, MAG, (MAG, "<", LIMIT[MAG]))
    for x in (-19, -8):
        made(h, "assembling-machine-3", x, 18, RKT, [(S3, 4)]); made(h, "assembling-machine-3", x + 4, 18, "rocket", [(S3, 4)]); made(h, "assembling-machine-3", x + 8, 18, RKT, [(S3, 4)])
        h.hand(x + 3, 19, W, "rocket"); h.hand(x + 7, 19, E, "rocket"); h.hand(x + 4, 21, N, "iron-plate"); h.hand(x + 5, 21, N, "explosives")
        for a in (x, x + 8): h.hand(a + 1, 21, N, "explosives"); h.hand(a + 1, 17, N, RKT, (RKT, "<", LIMIT[RKT]))
    for x in (-21, -18, -15, -12, -7, -4, -1): beacon(h, x, 23)
    for x in (-21, -18, -15, -12, -6, 0): beacon(h, x, 13)
    h.belt((-22, 16), (-2, 16)); h.belt((-1, 16), (-1, 5), (-2, 5)); h.hand(-1, 4, N, name="bulk-inserter"); h.hand(-2, 4, N, name="bulk-inserter")
    # ---- metal: melters at the hub, plates under Z, cable and steel in the south east either side of the belt that starts SC
    F4 = [(P3, 4)]
    P["cu"] = made(h, "foundry", -7, 5, "copper-ore-melting", F4, E); h.hand(-4, 4, S, "copper-ore"); h.hand(-3, 4, S, "calcite")
    P["fe"] = made(h, "foundry", 0, 5, "iron-ore-melting", F4, E); h.hand(0, 4, S, "iron-ore"); h.hand(1, 4, S, "calcite"); beacon(h, 3, 12)
    P["plate"] = made(h, "foundry", 2, 24, "casting-iron", F4, S)
    for x in (2, 4, 6): h.hand(x, 23, N, "iron-plate")
    for y in (24, 27): beacon(h, 8, y)
    beacon(h, 11, 24)
    P["cable"] = made(h, "foundry", 20, 16, "casting-copper-cable", F4, E); h.hand(21, 21, S, "copper-cable"); h.hand(23, 21, S, "copper-cable")
    for y in (16, 18): h.hand(19, y, W, "copper-cable")                    # a lane carries 120 a second and five assemblers want 150: more cable where the first ones have emptied it
    P["steel"] = made(h, "foundry", 20, 24, "casting-steel", F4, E); h.hand(21, 23, N, "steel-plate"); h.hand(23, 23, N, "steel-plate"); beacon(h, 14, 24); beacon(h, 17, 24); beacon(h, 15, 27); P["cable2"] = sixth(h)
    h.belt((23, 22), (18, 22), (18, 6), (19, 6), (19, 4)); beacon(h, 15, 21) if False else None
    for y in range(14, 31): h.put("stone-wall", 26, y); h.put("stone-wall", 27, y)          # a rampart: what drifts in from starboard breaks on it and not on the foundries; the hub puts it up again
    for x, y0, y1 in ((-25, 24, 30), (-24, 24, 30), (-25, 34, 39), (-24, 34, 39), (-22, 40, 50), (-21, 40, 50), (21, 41, 50), (22, 41, 50)):       # the same at the port side and beside the outer engines, which are hit first of all
        for y in range(y0, y1 + 1): h.put("stone-wall", x, y)
    # ---- power: two fusion sets lying west to east, one plant cools for both
    P["cool"] = made(h, "cryogenic-plant", -4, 27, "fluoroketone-cooling", [(S3, 4), (E3, 4)], S); P["hot"] = []; P["cold"] = []
    for X, Y in ((-11, 33), (7, 31)):
        h.put("fusion-reactor", X + 5, Y + 1, E, fuel=("fusion-power-cell", 50))
        for i in (0, 1): h.put("fusion-generator", X, Y + 3 * i, W); h.put("fusion-generator", X + 11, Y + 3 * i, E)
        P["hot"] += [h.ports(x, Y + 3 * i, 5, 3, d, "hot", [(-1, -3), (1, -3)]) for x, d in ((X, W), (X + 11, E)) for i in (0, 1)]
        P["cold"] += [h.ports(X + 5, Y + 1, 6, 6, E, "cold", [(-3.5, 1.5), (3.5, 1.5), (-3.5, -1.5), (3.5, -1.5)])]
    # what wakes the plants in orbit: four solar panels, and barrels of coolant emptied into the cold side (the empties go overboard)
    P["barrel"] = made(h, "assembling-machine-3", -20, 31, "empty-fluoroketone-cold-barrel", [(S3, 1)])["cold"]; h.hand(-21, 32, W, name="bulk-inserter"); h.hole.add((-22, 32))
    for x, y in ((-20, 27), (-17, 27), (-14, 27), (-16, 31)): h.put("solar-panel", x, y)
    return P
def lines(h, P, y0, n, order):
    """every pipe of the ship. The engine and the pumps first, then the nets in the order given (ship() tries orders)"""
    x0 = -2 * n; x1 = x0 + 4 * n - 1; engine(h, n, x0, y0); OX, FU = (x1 + 1, y0 - 1), (-16, y0 - 2)
    h.pipes("ox", [(x1 + 1, y0 + 1)])
    for x, y in (OX, FU): h.put("pump", x, y, S)
    h.put("substation", FU[0] + 2, FU[1]); h.put("substation", OX[0] + 1, OX[1])          # the pumps hang on a wire from the hub, which reaches no further
    lane = {(-9, -1), (-7, -1), (-8, 5), *((-8, y) for y in range(5, 10)), *((-9, y) for y in (-2, 0, 2, 5, 6, 7, 8, 9))}      # kept for what the chemical plants give
    def water(): h.join("water", P["ice"]["water"], P["exp"]["water"], P["coal"]["water"], P["ox"]["water"], avoid=lane); h.join("water", (-11, 2), avoid=lane | {(-10, 1)}); h.join("water", P["fu"]["water"], avoid=lane)
    todo = dict(water=water, copper=lambda: h.join("copper", P["cu"]["copper"], P["cable"]["copper"], P["cable2"]["copper"]), iron=lambda: (h.join("iron", P["fe"]["iron"], (7, 11)), h.join("iron", P["plate"]["iron"], P["steel"]["iron"])),
                ox=lambda: h.join("ox0", P["ox"]["ox"], [((OX[0], OX[1] - 1), S)], box=(-25, -10, 27, y0 - 1)), fuel=lambda: h.join("fuel0", P["fu"]["fuel"], [((FU[0], FU[1] - 1), S)]),
                cold=lambda: (h.join("cold", P["cool"]["cold"], *P["cold"], box=(-24, 25, 27, y0 - 1)), h.join("cold", P["barrel"], box=(-24, 25, 27, y0 - 1))), hot=lambda: h.join("hot", *P["hot"], P["cool"]["hot"], box=(-24, 23, 27, y0 - 1)))
    for k in order: todo[k]()
def build(n, y0, order):
    h = Hull("Dart"); bow(h, -25, 24, -31, skip=SKIP); P = works(h)
    for f in ("fuel", "ox"):                             # the chemical plants' side of the pumps is a net of its own
        for q in P["fu" if f == "fuel" else "ox"][f]: h.port[q] = f + "0"
    lines(h, P, y0, n, order); h.put("substation", 0, 10); h.power(); h.bridge(); h.fill(); return h
def ship(n=9, y0=41, tries=30):
    """the lightest of many orders of laying the pipes; the order found is kept beside the script"""
    import random; memo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "order.txt"); R = random.Random(int(os.environ.get("SEED", 1)))
    if os.path.exists(memo):
        try: return build(n, y0, open(memo).read().split())
        except SystemExit as e: print("the kept order fails:", e)
    best = None; nets = ["water", "copper", "iron", "ox", "fuel", "cold", "hot"]; why = {}
    for i in range(tries):
        o = nets[:]; R.shuffle(o)
        try: h = build(n, y0, o)
        except SystemExit as e: why[str(e)] = why.get(str(e), 0) + 1; continue
        if best is None or len(h.tiles) < best[0]: best = (len(h.tiles), o, h)
    if not best: raise SystemExit("no order works: " + str(sorted(why.items(), key=lambda z: -z[1])[:4]))
    open(memo, "w").write(" ".join(best[1])); print("pipes laid in the order", best[1], "failed:", why); return best[2]
if __name__ == "__main__":
    h = ship(); print(h.show()); print(len(h.tiles), "tiles", h.islands(), "\n" + ", ".join(f"{q[:3] + ' ' if q != 'normal' else ''}{k} {v}" for (k, q), v in sorted(h.bill().items())))
    os.makedirs("out", exist_ok=True); open("out/ship.txt", "w").write(h.string())
    # stage 1: the whole floor, the power plants and what starts them, the bays; the rest is pasted once the plants run
    keep = ("fusion-reactor", "fusion-generator", "substation", "solar-panel", "cargo-bay")
    one = lambda e: e["name"] in keep or e.get("recipe") in ("fluoroketone-cooling", "empty-fluoroketone-cold-barrel") or e["position"] == dict(x=-20.5, y=32.5) or (e["name"].startswith("pipe") and h.net.get((int(e["position"]["x"] // 1), int(e["position"]["y"] // 1))) in ("hot", "cold"))
    alls = h.ents; h.ents = [e for e in alls if one(e)]; open("out/stage1.txt", "w").write(h.string()); print("stage 1:", len(h.ents), "pieces")
