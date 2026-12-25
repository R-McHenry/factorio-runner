"""Ring 6, "gold", on Fulgora: sushi out of scrap. Drills throw scrap straight into recyclers and those throw what comes out on the ring:
twelve kinds of goods on one belt, nothing sorted. What the ring holds beyond its limit of any item goes through a voiding
recycler, whose hands are told by wire what is over, and a quarter of what it was made of comes back: that is where plates, plastic
and circuits come from. The drills stop while the ring is full. Fluids: fulgora.fk."""
import sys, os
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from sushi import *
L = Lay(); G = Ring(L, "gold"); AM2 = "assembling-machine-2"
X0, X1, YT, YL = -16, 44, 88, 94
G.run([(X0, YT), (X1, YT), (X1, YL), (X0, YL)], reader=(X1, 91))
no = ((0, YT), (1, 0), (0, -1)); so = ((0, YL), (1, 0), (0, 1)); ni = ((0, YT), (1, 0), (0, 1)); si = ((0, YL), (1, 0), (0, -1))
G.limits.update({"iron-gear-wheel": 24, "solid-fuel": 34, "concrete": 20, "ice": 20, "steel-plate": 30, "battery": 24, "stone": 24, "advanced-circuit": 12, "copper-cable": 30, "processing-unit": 70, "low-density-structure": 70, "holmium-ore": 60,
    "electronic-circuit": 40, "plastic-bar": 16, "copper-plate": 16, "iron-plate": 40, "stone-brick": 8, "iron-ore": 6, "copper-ore": 4, "coal": 4, "recycler": 3, "pipe": 4, "electric-engine-unit": 1})
FULL = 430
SPENT = {(-2, 85), (-2, 97), (1, 82), (3, 85), (3, 97), (6, 97), (9, 100), (11, 97), (14, 85), (17, 82), (19, 85), (6, 85), (9, 82), (11, 85)}      # dug out by hour 52, their drills taken to the far field
def dig(side, r):
    """A recycler on cells r..r+1 with its mouth on the ring, and a drill on each side and one behind it."""
    out, inn = G.dirs(side); up = side[2][1] < 0
    lo = G.place(side, r, 1); hi = G.place(side, r + 1, 4); x0, y0 = min(lo[0], hi[0]), min(lo[1], hi[1])
    L.put("recycler", x0 + (inn == "N"), y0 + (2 if inn == "N" else 1), inn, tag="gold.dig")
    on = dict(ring="gold", wired=True, circuit_enabled=True, circuit_read_resources=False, circuit_condition=cond("signal-T", "<", FULL, "virtual"))
    for u, v, d in ((r - 2, 3, "E"), (r + 3, 3, "W"), (r + 1, 6, inn)):
        if G.place(side, u, v) not in SPENT: L.put("electric-mining-drill", *G.place(side, u, v), d, tag="gold.dig", **on)
    G.pole(*G.place(side, r - 1, 5))
for r in (0, 8, 16): dig(no, r)
for r in (0, 8): dig(so, r)
def far():
    """The field north-east of the ring: five recyclers mouth to mouth with one belt, three drills on each, so the belt carries what scrap gives and
    never scrap; its last belt is a gate that lets it onto the ring's outer lane while the ring has room."""
    B, D = 59, 85
    for sd, r in ((-1, 61), (1, 61), (1, 69), (1, 53), (-1, 53)):
        if sd < 0: L.put("recycler", B - 3, r + 1, "E", tag="far.dig")
        else: L.put("recycler", B + 3, r, "W", tag="far.dig")
        if "--far" in sys.argv:        # the drills: ninety thousand scrap in five hours, dug out at hour 58
          for dx, y, d in ((3, r - 2, "S"), (3, r + 3, "N"), (6, r + 1, "E" if sd < 0 else "W")): L.put("electric-mining-drill", B + sd * dx, y, d, tag="far.dig")
        L.pole(B + sd * 5, r - 1, tag="far.line")
    for y in range(53, D): L.put("transport-belt", B, y, "S", tag="far.belt")
    for x in range(B, 43, -1): L.put("transport-belt", x, D, "W", tag="far.belt")
    for y in (D, D + 1): L.put("transport-belt", 43, y, "S", tag="far.belt")
    L.put("transport-belt", 43, D + 2, "S", tag="far.gate", ring="gold", wired=True, circuit_enabled=True, circuit_condition=cond("signal-T", "<", FULL, "virtual"))
    for c in ((50, 86), (57, 84), (58, 76), (61, 74), (54, 68)): L.pole(*c, tag="far.line")
    for c in ((53, 58), (53, 70), (65, 58), (65, 66), (65, 50), (53, 50), (60, 80), (52, 83)): L.put("lightning-rod", *c, tag="far.rod")
far()
def north():
    """Hour 58: 50k scrap thirty tiles north. Seven drills on one belt of scrap, round the west of the accumulators, to two of the ring's recyclers whose own
    ground is empty; the long hands that lay it in stop while the ring is full. This belt carries scrap alone, to recyclers only: ore on its way, no production."""
    for x, y, d in ((6, 48, "W"), (6, 42, "W")) + (((2, 39, "E"), (2, 48, "E"), (2, 54, "E"), (6, 36, "W"), (2, 45, "E")) if "--far" in sys.argv else ()): L.put("electric-mining-drill", x, y, d, tag="far.north")
    for y in range(35, 57): L.put("transport-belt", 4, y, "S", tag="far.north")
    for x in range(4, -3, -1): L.put("transport-belt", x, 57, "W", tag="far.north")
    for y in range(57, 81): L.put("transport-belt", -3, y, "S", tag="far.north")
    for x in range(-3, 10): L.put("transport-belt", x, 81, "E", tag="far.north")
    for x in (0, 1, 8, 9): L.put("long-handed-inserter", x, 83, "N", tag="far.north", ring="gold", wired=True, circuit_enabled=True, circuit_condition=cond("signal-T", "<", FULL, "virtual"))
    for c in ((5, 39), (5, 45), (5, 53), (1, 60)): L.pole(*c, tag="far.line")
    for c in ((-2, 40), (9, 46), (-1, 52), (-4, 68), (8, 53)): L.put("lightning-rod", *c, tag="far.rod")
north()
def crumbs():
    """What is left round the ring, four more drills: two on the scrap belt's end, one inside the ring on a recycler of its own, one south of it by a short belt."""
    on = dict(ring="gold", wired=True, circuit_enabled=True, circuit_read_resources=False, circuit_condition=cond("signal-T", "<", FULL, "virtual"))
    L.put("electric-mining-drill", 14, 81, "W", tag="far.crumb")
    for x in range(12, 9, -1): L.put("transport-belt", x, 81, "W", tag="far.crumb")
    L.put("electric-mining-drill", 16, 90, "E", tag="far.crumb", **on); L.put("recycler", 19, 91, "N", tag="far.crumb")
    for x in (11, 10): L.put("transport-belt", x, 100, "W", tag="far.crumb")
    L.put("transport-belt", 9, 100, "N", tag="far.crumb"); L.put("fast-inserter", 9, 99, "S", tag="far.crumb"); L.pole(13, 100, tag="far.line")
crumbs()
L.put("assembling-machine-2", -2, 85, tag="fuel2", recipe="rocket-fuel"); G.hand(-2, YT - 1, "S", "fast-inserter", items=["solid-fuel"], tag="fuel2"); G.hand(-1, YT - 1, "N", limit=("rocket-fuel", 50), tag="fuel2")
L.put("chemical-plant", 3, 85, tag="solid", recipe="solid-fuel-from-light-oil"); G.hand(3, YT - 1, "N", "fast-inserter", limit=("solid-fuel", 34), tag="solid"); G.pole(5, YT - 1)
def more():
    """Hour 64: the next four: three to the scrap belt, two inside the ring where the silo's maker stood."""
    for x, y, d in ((12, 48, "S"), (9, 42, "S"), (-1, 46, "E")): L.put("electric-mining-drill", x, y, d, tag="far.more")
    for x in range(12, 4, -1): L.put("transport-belt", x, 50, "W", tag="far.more")
    for x in range(9, 4, -1): L.put("transport-belt", x, 44, "W", tag="far.more")
    for x in (1, 2, 3): L.put("transport-belt", x, 46, "E", tag="far.more")
    L.pole(10, 51, tag="far.line"); L.pole(2, 48, tag="far.line")
    on = dict(ring="gold", wired=True, circuit_enabled=True, circuit_read_resources=False, circuit_condition=cond("signal-T", "<", FULL, "virtual"))
    L.put("electric-mining-drill", 9, 90, "S", tag="far.more", **on); L.put("electric-mining-drill", 3, 90, "E", tag="far.more", **on); L.put("recycler", 6, 91, "N", tag="far.more")
    for x in (9, 8): L.put("transport-belt", x, 92, "W", tag="far.more")
    L.put("fast-inserter", 7, 92, "E", tag="far.more")
more()
for x, y in ((48, 66), (48, 67), (22, 76), (23, 76)): L.put("storage-chest", x, y, tag="yard.more")      # both chests full: eighteen of twenty robots hung in the air with their hands full
def void(side, u):
    """Hands on u..u+2, told by the guard's wire what is over; a recycler lying above them; three belts bring what is left back."""
    for k in range(3):
        L.put("fast-inserter", *G.place(side, u + k, 1), G.dirs(side)[1], tag="gold.void", ring="gold", wired=True, circuit_set_filters=True, use_filters=True)
    x0, y0 = G.place(side, u, 3); L.put("recycler", x0 + 1, y0 + 1, "E", tag="gold.void")
    for v in (3, 2, 1): L.put("transport-belt", *G.place(side, u + 4, v), G.dirs(side)[1], tag="gold.void")
for u in (22, 29): void(si, u)
def void_out(u):
    """The same outside the ring, on its south side."""
    for k in range(3): L.put("fast-inserter", *G.place(so, u + k, 1), G.dirs(so)[1], tag="gold.void", ring="gold", wired=True, circuit_set_filters=True, use_filters=True)
    L.put("recycler", u + 1, YL + 3, "E", tag="gold.void")
    for v in (3, 2, 1): L.put("transport-belt", *G.place(so, u + 4, v), G.dirs(so)[1], tag="gold.void")
void_out(2); G.pole(5, YL + 1)
# hands of what stands in fulgora.fk
def wet(side, u, rec, lim=0, item=None, n=1, dx=1, kind="fast-inserter", tag=None):
    out, inn = G.dirs(side)
    if eats(rec): G.hand(*G.place(side, u - dx, 1), inn, kind, items=eats(rec), tag=tag or rec)
    if n > 1: G.hand(*G.place(side, u, 1), inn, kind, items=eats(rec), tag=tag or rec)
    if lim: G.hand(*G.place(side, u + dx, 1), out, limit=(item or rec, lim), tag=tag or rec)
wet(no, -14, "ice-melting"); wet(no, -10, "ice-melting"); wet(no, -6, "rocket-fuel", 50)
wet(so, -14, "holmium-plate", 24); wet(so, -10, "refined-concrete", 4); wet(so, -6, "holmium-solution", n=2)
G.hand(18, YL + 1, "N", "inserter", items=["stone"], tag="lyte")
for u, rec, lim in ((26, "superconductor", 14), (34, "supercapacitor", 6), (42, "electromagnetic-science-pack", 20)):
    G.hand(u - 2, YL + 1, "N", "fast-inserter", items=eats(rec), tag=rec); G.hand(u - 1, YL + 1, "N", "fast-inserter", items=eats(rec), tag=rec); G.hand(u + 1, YL + 1, "S", limit=(rec, lim), tag=rec)
for x in (-16, -12, -8, -3): G.pole(x, YT - 1); G.pole(x, YL + 1)
for x in (17, 26, 34, 42): G.pole(x, YL + 1)
L.pole(-10, 101, tag="gold.line")
# inside: the dry makers
def dry(side, u, rec, lim, **k): G.asm(side, u, rec, limit=lim, machine=AM2, second=True, kind="fast-inserter", tag="in." + rec, **k)
for p in range(-14, 43, 7): G.pole(p, 91)
# until hour 58 there also stood makers of iron sticks, lightning rods, EM plants, recyclers and the silo: all of it is made now, and they went on making for the voiders
dry(ni, -9, "accumulator", 10);
dry(ni, 12, "firearm-magazine", 60)        # rounds for a ship's way home: iron plate is what this ring throws away

# the way home for the packs: a silo at the east end, three hands lay in what a rocket is made of
L.put("rocket-silo", 50, 91, tag="yard.silo", recipe="rocket-part", use_transitional_requests=True)
for y, it in ((91, "processing-unit"), (92, "low-density-structure"), (93, "rocket-fuel")): G.hand(45, y, "W", "fast-inserter", items=[it], tag="silo")
G.pole(45, 94)
G.guard(37, 91)
total = L.put("arithmetic-combinator", 40, 91, tag="gold.guard", arithmetic_conditions={"first_signal": {"type": "virtual", "name": "signal-each"}, "second_constant": 0, "operation": "+", "output_signal": {"type": "virtual", "name": "signal-T"}})
G.pole(38, 89)
VOID = L.put("decider-combinator", 36, 91, tag="gold.guard", decider_conditions={"conditions": [{"first_signal": {"type": "virtual", "name": "signal-each"}, "comparator": ">", "constant": 4}],
    "outputs": [{"signal": {"type": "virtual", "name": "signal-each"}, "copy_count_from_input": True}]})
# out of the ring, into the robots' stock
k0 = 0
for u, it, n in ((40, "electromagnetic-science-pack", 2000), (41, "electromagnetic-plant", 5), (34, "processing-unit", 300), (35, "firearm-magazine", 1500), (37, "lightning-rod", 30), (38, "rocket-silo", 1), (39, "low-density-structure", 300)): G.tap(no, u, it, n)
G.pole(36, YT - 1); G.pole(42, YT - 1)
# the yard north of the ring: accumulators, twelve to a pole; ports, the landing pad
for i, x in enumerate((2, 11, 20)):
    for y in (67, 73):
        L.pole(x, y, tag="yard.acc")
        for a in (-4, -2, 1, 3):
            for b in (-3, -1, 1): L.put("accumulator", x + a + 1, y + b + 1, tag="yard.acc")
PORTS = ((29, 75), (-2, 105))
for x, y in PORTS: L.put("roboport", x, y, tag="yard.port")
# what the ship drops lands beside the ring; three hands put on it what the first machines lack: what the ring should hold, less what it holds
ASK = {'transport-belt': 220, 'inserter': 30, 'long-handed-inserter': 4, 'fast-inserter': 44, 'assembling-machine-2': 13, 'chemical-plant': 5, 'offshore-pump': 1, 'pipe-to-ground': 44, 'pipe': 240, 'electric-engine-unit': 200, 'electric-mining-drill': 15, 'medium-electric-pole': 110, 'arithmetic-combinator': 2, 'constant-combinator': 4, 'decider-combinator': 1, 'passive-provider-chest': 9, 'storage-chest': 3, 'solar-panel': 40, 'accumulator': 32, 'steel-plate': 500, 'iron-gear-wheel': 300, 'processing-unit': 100, 'concrete': 200, 'copper-cable': 600, 'stone-brick': 200, 'construction-robot': 20, 'logistic-robot': 15}
L.put("cargo-landing-pad", 28, 82, tag="yard.pad", request_filters={"sections": [{"index": 1, "filters": [dict(f, count=ASK[f["name"]]) for f in filt(list(ASK))]}]})      # a paste without wishes would wipe the pad's
neg = L.put("arithmetic-combinator", 39, 91, tag="gold.guard", arithmetic_conditions={"first_signal": {"type": "virtual", "name": "signal-each"}, "second_constant": -1, "operation": "*", "output_signal": {"type": "virtual", "name": "signal-each"}})
L.w += [f"w 0 green {neg}#out {L.at[35, 91]}", f"w 0 green {L.at[35, 91]} {L.at[28, 91]}"]
SEED = ({"steel-plate": 40, "iron-gear-wheel": 30, "processing-unit": 8, "concrete": 30}, {"copper-cable": 24, "stone-brick": 8, "electronic-circuit": 20}, {"solid-fuel": 0, "holmium-ore": 0, "pipe": 20, "copper-plate": 10, "electric-engine-unit": 8})
for x, want in zip((25, 28, 30), SEED):
    h = L.put("long-handed-inserter", x, 86, "N", tag="gold.seed", circuit_set_filters=True, use_filters=True)
    k = L.put("constant-combinator", x + 1 if x < 30 else 32, 86, tag="gold.seed", sections={"sections": [{"index": 1, "filters": [dict(f, type="item", count=want[f["name"]]) for f in filt([i for i in want if want[i]])]}]})
    L.w += [f"w 0 green {L.at[28, 91]} {h}", f"w 0 red {k} {h}"]
G.pole(27, 86); G.pole(33, 86); L.line((20, 73), (26, 77), tag="yard.line"); L.line((20, 73), (22, 78), tag="yard.line"); L.line((22, 78), (16, 83), tag="yard.line"); L.line((-10, 101), (-5, 105), tag="yard.line")
for x in (28, 29): L.put("inserter", x, 77, "S", tag="yard.port", use_filters=True, filters=filt(["construction-robot", "logistic-robot"]))      # robots out of the pad into the first port
for x, y in ((25, 77), (25, 75)): L.put("storage-chest", x, y, tag="yard.port")
# the first power, before a rod stands
for x, y in ((30, 62), (30, 68), (34, 62), (34, 68)): L.pole(x, y, tag="yard.sun")
for x in (28, 32, 36):
    for y in (62, 65, 68, 71): L.put("solar-panel", x, y, tag="yard.sun")
for p, ys in ((5, (107, 110, 113)), (12, (107, 110, 113)), (20, (107, 110, 113)), (27, (107, 110, 113)), (34, (107, 110))):      # free ground south of the ring: the sun gives a fifth here, two ports idle at 100 kW
    L.pole(p, 110, tag="yard.sun")
    for x in (p - 2, p + 2):
        for y in ys: L.put("solar-panel", x, y, tag="yard.sun")
for p in (15, 22):
    L.pole(p, 60, tag="yard.sun")
    for x in (p - 2, p + 2):
        for y in (59, 62): L.put("solar-panel", x, y, tag="yard.sun")
L.line((-5, 105), (5, 110), tag="yard.sun"); L.line((22, 60), (30, 62), tag="yard.sun")
L.pole(38, 72, tag="yard.sun")
# the first loop: sixteen belts beside the pad that carry steel, cable and brick to one rod maker. Lightning takes down whatever stands without rods,
# and rods can be made nowhere else; so this loop, the pad, a port and the sun come first (fulgora_a, fulgora_b), the ring after them
Z = Ring(L, "spark"); Z.run([(33, 79), (37, 79), (37, 83), (33, 83)], reader=(35, 83))
Z.pole(38, 81); Z.pole(32, 83)
for y, it, n in ((80, "steel-plate", 14), (81, "copper-cable", 16), (82, "stone-brick", 5)): Z.hand(32, y, "W", "fast-inserter", items=[it], limit=(it, n), tag="in")
Z.hand(38, 80, "W", items=["steel-plate", "stone-brick"], tag="take"); Z.hand(38, 82, "W", items=["copper-cable"], tag="take")
L.put("assembling-machine-2", 40, 81, tag="spark.maker", recipe="lightning-rod"); Z.hand(40, 83, "N", tag="out"); L.put("passive-provider-chest", 40, 84, tag="spark.out")
from fk.api import read_terrain
off = set(read_terrain(HERE + "/fulgora_ground.txt").blocking())
def rods():
    """Lightning rods over all of it, each on a free cell that a pole feeds."""
    cov = {}
    for k in L.poles:
        e = L.e[k]
        for a in range(-3, 4):
            for b in range(-3, 4): cov[e["x"] + a, e["y"] + b] = 1
    n = 0
    for x in range(-15, 46, 12):
        for y in range(64, 107, 10):
            c = [q for q in cov if q not in L.at and math.dist(q, (x, y)) < 9]
            c = [q for q in c if q not in off]
            if c: L.put("lightning-rod", *min(c, key=lambda q: math.dist(q, (x, y))), tag="yard.rod"); n += 1
    return n
if __name__ == "__main__":
    raw = OUT + "/fulgora_raw.fkp"
    if "--route" in sys.argv:
        from fk.api import *
        force(research="none"); cat = Catalog.load(); g = read_terrain(HERE + "/fulgora_ground.txt"); off = set(g.blocking()) | set(L.at)
        d = elaborate(HERE + "/fulgora.fk"); base = standing_layout(d); off -= {tuple(c) for e in base.entities.values() for c in base.cells(cat, e)}
        t = asks(d); r = route(d, base, t, options=Options(keep_off=frozenset(off), effort=Scoped(Effort(lanes=True, ground=True)))); j = judge(d, r.layout, t, routed=r); print(j.verdict)
        for f in j.findings:
            if not f.warning: print(f.code, f.where, f.msg[:200])
        write_layout(r.layout, raw)
    L.take_in(raw, "gfluid")
    # cliffs stand where the routed pump would (16,115): it stands on the open shore in the west instead, under the light net's run to the heavy one
    old = next(k for k in L.e if L.e[k]["name"] == "offshore-pump"); e = L.e[old]; pump = dict(e); L.e.pop(old)
    for c in [c for c, k in L.at.items() if k == old]: del L.at[c]
    L.put("offshore-pump", -7, 112, pump["d"], tag="gfluid")
    for c in ((-7, 111), (-6, 111), (-5, 111), (-5, 101), (-6, 101), (-7, 101), (-8, 101)): L.put("pipe", *c, tag="gfluid")
    L.put("pipe-to-ground", -5, 110, "S", tag="gfluid"); L.put("pipe-to-ground", -5, 102, "N", tag="gfluid")
    # hour 66: the rockets waited for fuel (one maker, 1.5 a minute, and scrap gives solid fuel for two): a second maker, and a plant that makes solid fuel of light oil
    for c in ((-5, 82), (-4, 82), (-3, 82), (-2, 82), (-2, 83), (2, 82), (2, 83)): L.put("pipe", *c, tag="gfluid")
    L.put("pipe-to-ground", -1, 82, "W", tag="gfluid"); L.put("pipe-to-ground", 1, 82, "E", tag="gfluid")
    print(rods(), "rods"); L.wire_up(); L.even(G); L.even(Z); L.powered()
    rd = next(L.at[c] for c, _ in G.path if L.e[L.at[c]]["wired"])
    # two thresholds: a maker stops at the limit, a voider takes only what lies five above it. With one for both, each maker kept laying one more and the
    # voiders kept eating it: 889 supercapacitors and their holmium. And no new scrap once 840 pieces lie on the ring (signal-T is what lies there less all limits)
    V = [k for k in L.e if k.startswith("gold.void/fast")]; V.sort(key=lambda k: -L.e[k]["x"]); L.w = [w for w in L.w if not any(v in w for v in V)]
    P1, P2 = L.at[14, 91], L.at[7, 91]; chain = V[:6] + [L.at[21, 91], P1, P2] + V[6:]
    L.w += [f"w 0 red {G.dec}#in {VOID}#in"] + [f"w 0 green {a} {b}" for a, b in zip([VOID + "#out"] + chain, chain)]
    for e in L.e.values():
        c = e["a"].get("circuit_condition")
        if c and c["first_signal"].get("name") == "signal-T": c["constant"] = 800 - sum(G.limits.values())
    L.w += [f"w 0 red {rd} {total}#in", f"w 0 green {rd} {neg}#in", f"w 0 red {total}#out {L.at[38, 89]}"]
    from fk.api import read_terrain
    L.check(read_terrain(HERE + "/fulgora_ground.txt").blocking())
    L.w.append(f"w 0 copper {L.at[38, 72]} {L.at[38, 81]}")
    # two nets until rods stand: the north panels feed the rod loop alone, the south field the port, whose charging would starve the loop.
    # the south field reaches the port over poles the ring will use anyway: the way through the wires already drawn
    near = collections.defaultdict(set)
    for q in L.w:
        t = q.split()
        if t[2] == "copper": near[t[3]].add(t[4]); near[t[4]].add(t[3])
    north = {k for k in L.poles if k.startswith("spark") or L.e[k]["tag"] == "yard.sun" and L.e[k]["y"] < 100}
    a, z = L.at[5, 110], L.at[26, 77]; back = {a: None}; todo = [a]
    while todo:
        k = todo.pop(0)
        for o in near[k]:
            if o not in back and o not in north and not near[o] & north: back[o] = k; todo.append(o)
    way = set(); k = z
    while k: way.add(k); k = back[k]
    print("way", len(way))
    first = lambda k, e: e["tag"] in ("yard.sun", "yard.pad") or k in way or k.startswith("yard.port") and e["x"] > 0
    acc = lambda k, e: e["name"] == "accumulator" and e["y"] > 70 and e["x"] > 16
    # what the spider builds alone out of its trunk, before any port: pad, north sun, rod loop, the rods round them (lua/pick.lua brings the rods into the trunk)
    solo = lambda k, e: k in north or e["tag"] == "yard.pad" or e["tag"] == "yard.sun" and e["y"] < 100 or k.startswith("spark") or e["tag"] == "yard.rod" and e["x"] > 8 and e["y"] < 96
    print("solo", dict(L.write("fulgora_s", solo)))
    L.write("fulgora_a", first); L.write("fulgora_b", lambda k, e: first(k, e) or k.startswith("spark") or e["tag"] == "yard.rod" and (e["x"] > 20 or e["y"] > 100)); late = lambda k: k.startswith("far") or any(t in k for t in ("in.rocket-silo", "in.electromagnetic-plant", "in.accumulator", "in.acc2", "in.iron-stick")); L.write("fulgora_c", lambda k, e: not late(k))
    # the first three recyclers: the two that void and one that digs; with three diggers and no voider the ring filled with gears and stood
    L.write("fulgora_c0", lambda k, e: not late(k) and not (e["tag"] == "gold.dig" and not (e["y"] < 88 and e["x"] < 6))); L.write("fulgora_d", lambda k, e: "in.rocket-silo" not in k); n = L.write("fulgora"); L.write("fulgora0", lambda k, e: e["tag"].startswith("yard") or any(t in k for t in ("gold.belt", "electric-pole", "combinator"))); print(dict(n)); G.report()
