"""draw15.py: the way to space packs. A rocket only leaves with a satellite in it AND a landing pad on the ground (tried on a bench, 2.1.28):
the pad then holds 1000 space science packs."""
from draw14 import *
ob = W.layer("orbit")
bench(ob, 294, 38, "cargo-landing-pad", 1, dict(concrete=200, steel_plate=50, processing_unit=20), bar=1)
x = next(SX + d for d in (-1, 1, 2, -2, 4, -4) if (SX + d, SY - 5) not in W.occ and (SX + d, SY - 6) not in W.occ)
ob.put("fast-inserter", x, SY - 5, "N"); ob.put("requester-chest", x, SY - 6, **want(satellite=1))
ob.cover(MP); ob.write()
pd = W.layer("landing")
pd.put("cargo-landing-pad", 145, 88)
pd.put("fast-inserter", 143, 92, "N"); pd.put("passive-provider-chest", 143, 93); pd.cover(MP); pd.write()
open(H + "/plans/space.inc", "w").write("".join(f"on sp{k}{y} repeat 6m when have space-science-pack >= 168 do carry space-science-pack 6 in @{LX + 3 * k},{y} --name lab\n" for k in range(NL) for y in (70, 76)))
fp = W.layer("fixpole")                 # lasers3's poles hang on the silo bench's, which comes hours later
c = min((c for c in ((x, y) for x in range(266, 274) for y in range(40, 52)) if W.free(c) and math.dist(c, (264, 46)) < 8.5 and math.dist(c, (276, 46)) < 8.5), key=lambda c: abs(c[0] - 270) + abs(c[1] - 46))
fp.put(MP, *c); fp.wires += [(c, (264, 46)), (c, (276, 46))]; fp.write()
z4 = W.layer("lasers4"); guns_at(z4, [(180, 250, 6), (200, 238, 4), (160, 236, 4), (200, 165, 4), (240, 159, 4), (268, 150, 4), (-64, 108, 4), (-60, 62, 3), (-20, 100, 4), (112, 104, 3), (150, 150, 4)]); z4.cover(MP); z4.write()
ck_ = Layer(W, "crack")                 # two of the three crackers taken out come back: with the rocket fuel chest full, light oil stops the refineries and plastic starves
for k, (n, x, y, d, a) in W.layers["oil2"].e.items():
    if n == "chemical-plant" and a.get("recipe") == "light-oil-cracking" and x in (192, 199): ck_.e[k] = (n, x, y, d, a)
print("crack", ck_.e); ck_.write()
ce = W.layer("coaleast")                # the southern coal row had eleven of its twelve drills standing: half of it joins the trunk's coal lane from the south
swap(ce, "splitter", 62, 50, "N")
for x in range(60, 79):
    if (x, -2) in W.occ or (x, -1) in W.occ or W.occ.get((x, -3), "?")[0] != "transport-belt": continue
    try: wander(ce, (62, 49), (x, -2), last="N", first="N", box=(36, -2, 100, 60)); break
    except SystemExit as e: print(e)
ce.write()
rr = W.layer("rcrobots")                # blue packs stood for red circuits (home's plastic is thin) while rc2 stood full: robots carry them over
for x in (166, 169): rr.put("fast-inserter", x, 38, "N", **below("advanced-circuit", 1500)); rr.put("passive-provider-chest", x, 39)
ys = [y for y in range(96, 108) if all((x, y) not in W.occ for x in (102, 103)) and W.occ.get((104, y), "?")[0] == "transport-belt"][:2]
for y in ys: rr.put("fast-inserter", 103, y, "W"); rr.put("requester-chest", 102, y, **want(advanced_circuit=150))
c = min((c for c in ((x, y) for x in range(80, 125) for y in range(84, 112)) if all(q not in W.occ and q not in HARD for q in foot("roboport", *c))), key=lambda c: math.dist(c, (102, 97)))
rr.put("roboport", *c)
print("rcrobots", ys, c); rr.cover(MP); rr.write()
p2 = W.layer("plast2")                  # each plastic plant had one long hand: two more each, and three more plants on the same gas, coal belt and plastic belt
for x in (202, 203, 209, 210): p2.put("long-handed-inserter", x, 94, "S")
W.occ.pop((205, 96)); p2.path([(205, 96), (205, 100), (231, 100)])
p2.path([(231, 92), (209, 92)])
for x in range(209, 230): p2.put("pipe", x, 95)
for cx in (216, 223, 230):
    p2.put("chemical-plant", cx, 97, recipe="plastic-bar")
    for d in (-1, 0, 1): p2.put("long-handed-inserter", cx + d, 94, "S")
    p2.put("fast-inserter", cx, 99, "S")
p2.cover(MP); p2.write()
