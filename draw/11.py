from fit import Site
S = Site('s11'); S.trees = set()
f = lambda ns, p="feed", r="": ", ".join(f"{n}.{p}{r}" for n in ns)
print("# --- day 12: the home iron is gone. A mine far in the east, its furnaces on the way, its plates into the old strands")
for i, p in enumerate(((98, -18), (146, -26), (194, -36), (242, -46), (286, -72))):
    S.ports.append(p); x, y = S.fit((-2, -2, 1, 1), p, 1); S.ports[-1] = (x, y); print(f"rp_e{i+1} = Port @({x}, {y})")
A = S.mine("fe_ea", "iron-ore", 6, (280, -50), least=20) + ", " + S.mine("fe_eb", "iron-ore", 6, (280, -58), least=20); B = S.mine("fe_ec", "iron-ore", 4, (292, -54), least=12)
ck = ", ".join(S.mine(f"co_v{i}", "coal", 1, p, least=8) for i, p in enumerate(((42, 52),)))
r = [S.stack(n, p, 2) for n, p in ((16, (126, -40)), (16, (126, -4)), (12, (122, 12)))]
s3 = S.stack(6, (104, 22), 2)
g = [S.fit((-1, -1, 0, 0), q, 1) for q in ((270, -72), (310, -66), (308, -38), (270, -36), (150, -46), (150, 6))]
print("\n".join(f"gun9{i} = GunTurret @({x}, {y})" for i, (x, y) in enumerate(g))); open("guns3.txt", "w").write("\n".join(f"{x},{y}" for x, y in g))
for i, (n, (x, y)) in enumerate(zip((16, 16, 12), r)): print(f"fs{9+i} = Stack<cell=SmeltCell, recipe=iron-plate, ore=iron-ore, fuel=coal, out=iron-plate, n={n}> @({x}, {y}, rot 2)")
print('import Trunk from "lib.fk"')
print(f"""
trunk1 = Trunk<item=iron-ore> @(272, -44)
trunk2 = Trunk<item=iron-ore> @(272, -42)
more feore12: {A} -> trunk1.a
more feore13: {B} -> trunk2.a
more feore14: trunk1.z -> fs9[0].ore_in, fs10[0].ore_in
more feore15: trunk2.z -> fs11[0].ore_in
more coal12: {ck} -> fs9[0].fuel_in, fs10[0].fuel_in, fs11[0].fuel_in, steel3[0].fuel_in
more feplate7: fs8[-1].p_out ->
more feplate11: fs9[-1].p_out ->
more feplate3: fs10[-1].p_out ->
steel3 = Stack<cell=SmeltCell, entity=steel-furnace, recipe=steel-plate, ore=iron-plate, fuel=coal, out=steel-plate, n=6> @({s3[0]}, {s3[1]}, rot 2)
more feplate13: fs11[-1].p_out -> steel3[0].ore_in
more steel9: steel3[-1].p_out ->
""")
