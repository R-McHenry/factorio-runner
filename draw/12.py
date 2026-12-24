from fit import Site
import io, contextlib, re
S = Site('s12'); S.trees = set()
A = "Assembler<entity=assembling-machine-2, recipe="
def ams(name, recipe, n, near, m=2):
    ps = [S.am(near, m) for _ in range(n)]
    print("\n".join(f"{name}{i+1} = {A}{recipe}> @({x}, {y})" for i, (x, y) in enumerate(ps))); return [f"{name}{i+1}" for i in range(n)]
f = lambda ns, p="feed", r="": ", ".join(f"{n}.{p}{r}" for n in ns)
print("# --- day 13: copper from the north; circuits, red circuits; the home copper is nearly dug out")
for i, p in enumerate(((36, -106), (36, -154), (36, -200))):
    S.ports.append(p); x, y = S.fit((-2, -2, 1, 1), p, 1); S.ports[-1] = (x, y); print(f"rp_n{i+1} = Port @({x}, {y})")
o = io.StringIO()
with contextlib.redirect_stdout(o): outs = S.mine("cu_na", "copper-ore", 4, (18, -215), least=14) + ", " + S.mine("cu_nb", "copper-ore", 4, (18, -208), least=14)
dd = o.getvalue().strip(); assert "cu_na0 = Drill<item=copper-ore> @(18, -217" in dd and "cu_nb0 = Drill<item=copper-ore> @(20, -210" in dd, dd
b = lambda x, y, k: f"transport-belt {x},{y} {k}"
e = [b(x, -215, "E") for x in range(17, 32)] + [b(x, -208, "E") for x in range(19, 32)] + [b(32, y, "S") for y in range(-215, -109)]
open("ents/north.ent", "w").write("\n".join(e) + "\n"); S.taken |= {(32, y) for y in range(-215, -108)}
open("north.fk", "w").write("# the copper mine in the north, drawn by draw/12.py\nimport Drill from \"machines.fk\"\nmodule North box (16, -219) (32, -110) {\n  c = Literal<file=\"ents/north.ent\"> @(0, 0)\n" + "\n".join("  " + l for l in dd.split("\n")) + f"\n  port z: out copper-ore @(32, -110, s)\n  net t: {outs} -> z\n}}\n")
r = [S.stack(13, p) for p in ((52, -100), (52, -92))]
g = [S.fit((-1, -1, 0, 0), q, 1) for q in ((38, -222), (44, -216), (44, -206), (38, -198), (24, -224), (10, -222), (10, -204), (42, -150))]
print("\n".join(f"gunn{i} = GunTurret @({x}, {y})" for i, (x, y) in enumerate(g))); open("guns4.txt", "w").write("\n".join(f"{x},{y}" for x, y in g))
for i, (x, y) in enumerate(r): print(f"cs{5+i} = Stack<cell=SmeltCell, recipe=copper-plate, ore=copper-ore, fuel=coal, out=copper-plate, n=13> @({x}, {y})")
print("""import North from "north.fk"
north = North @(0, 0)
more cuore13: north.z -> cs5[0].ore_in, cs6[0].ore_in
more coal5: -> cs5[0].fuel_in, cs6[0].fuel_in
more cuplate9: cs5[-1].p_out ->
more cuplate6: cs6[-1].p_out ->
""")
