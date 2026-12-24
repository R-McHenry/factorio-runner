"""sieve.py: Fulgora. The ledger's own ground: a dozen kinds of thing come out of the scrap at once, whether wanted or not. Ten drills feed ten recyclers straight, those one belt, and the belt a ring read whole.
A sum of all that rides (signal-T) opens the trunk; a board of ceilings tells four hands what is too much, and what they take is broken up again and comes back smaller, until it is nothing."""
from led import *
from steel import board
from ring import Ring
EACH = {"type": "virtual", "name": "signal-each"}; T = {"type": "virtual", "name": "signal-T"}
CEIL_F = {"iron-gear-wheel": 24, "solid-fuel": 16, "concrete": 16, "ice": 24, "steel-plate": 24, "battery": 20, "stone": 16, "advanced-circuit": 16, "copper-cable": 20, "processing-unit": 16, "low-density-structure": 10, "holmium-ore": 40, "copper-plate": 12, "iron-plate": 12, "electronic-circuit": 16, "plastic-bar": 12, "holmium-plate": 20}
X0, Y0, BX = -60, -106, -55
KEEP = {"steel-plate": 400, "iron-gear-wheel": 400, "concrete": 300, "processing-unit": 200, "advanced-circuit": 200, "low-density-structure": 100, "battery": 200, "holmium-ore": 200}
def sieve(w):
    N = "sieve"; red = "red:" + N; r = Ring(w, Y0, N, n=10, st="ring_f", tier="transport-belt", x0=X0); w.rf = r; yb = Y0 + 12
    with w.stage("ring_f"):
        # the sum
        a = w.put("arithmetic-combinator", r.xc(4), Y0 - 2, "N", arithmetic_conditions={"first_signal": EACH, "second_constant": 0, "operation": "+", "output_signal": T}); w.hang(a, "red", N, "in"); w.hang(a, "green", N, "out")
        w.pole(r.xc(4) + 1, Y0 - 2, N); w.pole(r.xc(2) + 1, Y0 - 2, N)
        # four hands that take what is too much, each with its breaker
        old = None
        for k in (1, 3, 5, 7):
            x = r.xc(k); h = w.put("fast-inserter", x, yb + 1, "N", circuit_set_filters=True, use_filters=True, on=("signal-anything", ">", 0), wire=red)
            w.put("recycler", x, yb + 4, "N", on=(T["name"], ">", 60), wire="green:" + N); w.put("transport-belt", x - 1, yb + 1, "N"); w.pole(x + 1, yb + 1, N)
            if old is None: c = w.put("constant-combinator", x + 1, yb + 2, sections=board({i: -n for i, n in CEIL_F.items()})); w.link(c, h, "green")
            else: w.link(old, h, "green")
            old = h
    with w.stage("scrap"):
        rows = range(-127, -111, 3); n = 0
        for y in rows:
            for s, d in ((-1, "E"), (1, "W")):
                dx = BX + 6 * s
                if not any((dx + i, y + j) in w.res["scrap"] for i in range(-2, 3) for j in range(-2, 3)): continue
                cells = [(dx + i, y + j) for i in range(-1, 2) for j in range(-1, 2)] + [(BX + s * (1 + i), y + j) for i in range(4) for j in (-1, 0, 1)]
                if any(c in w.hard for c in cells): print("  no ground for the drill at", dx, y); continue
                w.put("electric-mining-drill", dx, y, d, on=(T["name"], "<", 400), wire="green:" + N); w.put("recycler", BX + 3 * s, y, d, on=(T["name"], "<", 400), wire="green:" + N); n += 1
        w.belt([(BX, rows[0] - 1), (BX, Y0 - 2)]); w.put("transport-belt", BX, Y0 - 1, "S", on=(T["name"], "<", 250), wire="green:" + N); print(n, "drills")
    w.autopoles("scrap", N, [e for e in w.ents.values() if e.stage == "scrap"])
    for k, (i, n) in enumerate(KEEP.items(), 1): r.tap(k, i, n, "keep_f", chest="passive-provider-chest")
    return w
def yard(w):
    N = "sieve"; st = "yard_f"
    with w.stage(st):
        w.put("cargo-landing-pad", -44, -84); w.put("roboport", -38, -84); w.put("roboport", -40, -115)
        w.put("requester-chest", -35, -85, request_filters=request(construction_robot=50, logistic_robot=50)); w.put("inserter", -36, -85, "E")
        for y in (-84, -83, -82): w.put("storage-chest", -35, y)
        for x, y in ((-56, -80), (-40, -76)):
            w.pole(x, y, N, name="substation")
            for i in range(-4, 5):
                for j in (-3, -2, -1, 1, 2, 3):
                    c = (x + 2 * i, y + 2 * j)
                    cs = [(c[0] - a, c[1] - b) for a in (0, 1) for b in (0, 1)]
                    if i in (-4, 4) and j == 0 or any(q in w.hard or q in w.at for q in cs): continue
                    w.put("accumulator", *c)
        for x, y in RODS:
            q = next((c for rr in range(4) for c in [(x + a, y + b) for a in range(-rr, rr + 1) for b in range(-rr, rr + 1)] if c not in w.at and c not in w.hard), None)
            if q: w.put("lightning-rod", *q)
    w.autopoles(st, N, [e for e in w.ents.values() if e.stage == st])
    return w
RODS = [(x, y) for y in (-128, -112, -99, -87, -76) for x in (-66, -52, -38, -24)]
def all_sieve():
    w = World(("ground/fulgora.txt",)); return yard(sieve(w))
if __name__ == "__main__":
    w = all_sieve(); w.write()
    for s in w.stages: print(s, w.bill(s))
