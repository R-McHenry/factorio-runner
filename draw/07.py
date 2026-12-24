from fit import Site
S = Site('s07'); A = "Assembler<entity=assembling-machine-2, recipe="; nl = "\n"
def ams(name, recipe, n, near, m=2):
    ps = [S.am(near, m) for _ in range(n)]
    print("\n".join(f"{name}{i+1} = {A}{recipe}> @({x}, {y})" for i, (x, y) in enumerate(ps))); return [f"{name}{i+1}" for i in range(n)]
def wet(name, recipe, near, turn=0, ent="ChemPlant", m=2):
    x, y = S.am(near, m); print(f"{name} = {ent}<recipe={recipe}{', entity=assembling-machine-2' if ent == 'FluidMaker' else ''}> @({x}, {y}" + (f", rot {turn}" if turn else "") + ")"); return name
f = lambda ns, p="feed", r="": ", ".join(f"{n}.{p}{r}" for n in ns)
print("# --- day 8: heavy and light. Acid, blue circuits, electric engines; and the first guns")
print('import FluidMaker from "lib.fk"\nimport Tank from "power.fk"\nimport GunTurret from "defence.fk"')
x, y = S.fit((-2, -2, 1, 1), (24, -58), 1); print(f"rp_north = Port @({x}, {y})"); S.ports.append((x, y))
wet("lub", "lubricant", (-6, -36)); wet("hc", "heavy-oil-cracking", (-10, -30)); wet("acid", "sulfuric-acid", (-6, -44)); wet("lc", "light-oil-cracking", (-2, -50))
tk = [S.am(p, 2) for p in ((8, -44), (14, -44), (20, -46))]
print("\n".join(f"tank_{n} = Tank<fluid={k}> @({a}, {b})" for (a, b), (n, k) in zip(tk, (("h", "heavy-oil"), ("l", "light-oil"), ("g", "petroleum-gas")))))
for i in (1, 2): wet(f"ee{i}", "electric-engine-unit", (-12 - 6 * i, -30), ent="FluidMaker")
for i in (1, 2): wet(f"pu{i}", "processing-unit", (4 + 6 * i, -58), ent="FluidMaker")
guns = [(28, -66), (62, -52), (-58, -26), (-76, 22), (82, -14), (74, 58), (-76, 66), (-12, 98)]
out = []
for k, (gx, gy) in enumerate(guns):
    for q, (a, b) in enumerate(((0, 0), (4, 0), (0, 4), (4, 4))):
        x, y = S.fit((-1, -1, 0, 0), (gx + a, gy + b), 0); out.append(f"gun{k}{q} = GunTurret @({x}, {y})")
print("\n".join(out)); open("guns.txt", "w").write("\n".join(l.split("@(")[1].rstrip(")").replace(", ", ",") for l in out))
print(f"""
pump3 = OffshorePump @(-11, -51, rot 3)
more water3: pump3.out -> rf1.in1, rf2.in1, rf3.in1, hc.in1, lc.in1, acid.in1
more heavy: rf1.out1, rf2.out1, rf3.out1 -> lub.in1, hc.in2, tank_h.fill
more light: rf1.out2, rf2.out2, rf3.out2, hc.out1 -> lc.in2, tank_l.fill
more gas: lc.out1 -> tank_g.fill
more lube: lub.out1 -> ee1.fin, ee2.fin
more acid: acid.out1 -> pu1.fin, pu2.fin
more sulfur: -> acid.feed rate=0.3/s
more feplate7: -> acid.feed
more engines: -> ee1.feed, ee2.feed
more circuit7: -> ee1.feed, ee2.feed, pu1.feed, pu2.feed
more rcirc: -> pu1.feed, pu2.feed
""")
