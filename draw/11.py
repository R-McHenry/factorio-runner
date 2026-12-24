from fit import Site
S = Site('s11'); S.trees = set()
f = lambda ns, p="feed", r="": ", ".join(f"{n}.{p}{r}" for n in ns)
print("# --- day 12: the home iron is gone. A mine far in the east, its furnaces on the way, its plates into the old strands")
for i, p in enumerate(((98, -18), (146, -26), (194, -36), (242, -46), (286, -72))):
    S.ports.append(p); x, y = S.fit((-2, -2, 1, 1), p, 1); S.ports[-1] = (x, y); print(f"rp_e{i+1} = Port @({x}, {y})")
import io, contextlib, re
def mine(*rows):
    """the drills of some rows as text, kept out of the page: the mine is a module of its own (days cannot hold it, so it is written to east.fk)"""
    o = io.StringIO()
    with contextlib.redirect_stdout(o): outs = [S.mine(*r[:4], least=r[4]) for r in rows]
    return o.getvalue().strip(), ", ".join(outs)
d1, o1 = mine(("fe_ea", "iron-ore", 6, (280, -50), 20), ("fe_eb", "iron-ore", 6, (280, -58), 20)); d2, o2 = mine(("fe_ec", "iron-ore", 4, (292, -54), 12))
ye = lambda t, k: int(re.search(k + r"0 = Drill<item=iron-ore> @\(\d+, (-\d+)", t)[1]) + 2
ya, yb, yc = ye(d1, "fe_ea"), ye(d1, "fe_eb"), ye(d2, "fe_ec"); assert (ya, yb, yc) == (-50, -58, -65), (ya, yb, yc)
b = lambda x, y, k: f"transport-belt {x},{y} {k}"
e1 = [b(x, ya, "W") for x in range(297, 273, -1)] + [b(x, yb, "W") for x in range(297, 273, -1)] + [b(273, y, "S") for y in range(yb, -44)] + [b(x, -44, "W") for x in range(273, 141, -1)]
e2 = [b(x, yc, "W") for x in range(298, 272, -1)] + [b(272, y, "S") for y in range(yc, -46)] + ["underground-belt 272,-46 S ug=in", "underground-belt 272,-43 S ug=out"] + [b(x, -42, "W") for x in range(272, 141, -1)]
open("ents/east1.ent", "w").write("\n".join(e1) + "\n"); open("ents/east2.ent", "w").write("\n".join(e2) + "\n")
open("east.fk", "w").write("# the mine in the far east, drawn by draw/11.py: rows of drills over straight belts and the long way home\nimport Drill from \"machines.fk\"\n" + "".join(f"""module East{i} box (142, -70) (300, -40) {{
  c = Literal<file="ents/east{i}.ent"> @(0, 0)
{chr(10).join("  " + l for l in dd.split(chr(10)))}
  port z: out iron-ore @(142, {y}, w)
  net t: {oo} -> z
}}
""" for i, dd, oo, y in ((1, d1, o1, -44), (2, d2, o2, -42))))
S.taken |= {(x, y) for x in range(141, 274) for y in (-44, -42)}
ck = ", ".join(S.mine(f"co_v{i}", "coal", 1, p, least=8) for i, p in enumerate(((42, 52),)))
r = [S.stack(n, p, 2) for n, p in ((16, (126, -40)), (16, (126, -4)), (12, (122, 12)))]
s3 = S.stack(6, (104, 22), 2)
g = [S.fit((-1, -1, 0, 0), q, 1) for q in ((270, -72), (310, -66), (308, -38), (270, -36), (150, -46), (150, 6))]
print("\n".join(f"gun9{i} = GunTurret @({x}, {y})" for i, (x, y) in enumerate(g))); open("guns3.txt", "w").write("\n".join(f"{x},{y}" for x, y in g))
for i, (n, (x, y)) in enumerate(zip((16, 16, 12), r)): print(f"fs{9+i} = Stack<cell=SmeltCell, recipe=iron-plate, ore=iron-ore, fuel=coal, out=iron-plate, n={n}> @({x}, {y}, rot 2)")
print('import East1, East2 from "east.fk"')
print("east1 = East1 @(0, 0)")
print("east2 = East2 @(0, 0)")
print(f"""
more feore14: east1.z -> fs9[0].ore_in, fs10[0].ore_in
more feore15: east2.z -> fs11[0].ore_in
more coal12: {ck} -> fs9[0].fuel_in, fs10[0].fuel_in, fs11[0].fuel_in, steel3[0].fuel_in
more feplate7: fs8[-1].p_out ->
more feplate11: fs9[-1].p_out ->
more feplate3: fs10[-1].p_out ->
steel3 = Stack<cell=SmeltCell, entity=steel-furnace, recipe=steel-plate, ore=iron-plate, fuel=coal, out=steel-plate, n=6> @({s3[0]}, {s3[1]}, rot 2)
more feplate13: fs11[-1].p_out -> steel3[0].ore_in
more steel9: steel3[-1].p_out ->
""")
