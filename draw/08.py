from fit import Site
from tie import knot
S = Site('s08')
A = "Assembler<entity=assembling-machine-2, recipe="
def ams(name, recipe, n, near, m=2):
    ps = [S.am(near, m) for _ in range(n)]
    print("\n".join(f"{name}{i+1} = {A}{recipe}> @({x}, {y})" for i, (x, y) in enumerate(ps))); return [f"{name}{i+1}" for i in range(n)]
def wet(name, recipe, near, turn=0, ent="ChemPlant", m=2):
    x, y = S.am(near, m); print(f"{name} = {ent}<recipe={recipe}{', entity=assembling-machine-2' if ent == 'FluidMaker' else ''}> @({x}, {y}" + (f", rot {turn}" if turn else "") + ")"); return name
f = lambda ns, p="feed", r="": ", ".join(f"{n}.{p}{r}" for n in ns)
box = lambda name, near: print("%s = Chest<entity=storage-chest> @(%d, %d)" % ((name,) + S.fit((0, 0, 0, 0), near, 2, net=True)))
print("# --- day 9: what a rocket is made of")
def many(name, ore, near, n, least):
    """n pairs of drills, each where it reaches most: upright or lying, whichever finds room first."""
    out = []
    for i in range(n):
        for l in range(24, least - 1, -2):
            got = None
            for flip in (True, False):
                try: got = S.mine(f"{name}{i}_", ore, 1, near, flip=flip, least=l); break
                except SystemExit: pass
            if got: out.append(got); break
        else: raise SystemExit(f"{ore}: only {i} pairs")
    return ", ".join(out)
fe = many("fe_r", "iron-ore", (-12, 80), 4, 8); cu = many("cu_r", "copper-ore", (-44, 34), 3, 8)
ck = many("co_s", "coal", (46, 60), 1, 10); cq = many("co_t", "coal", (44, 52), 1, 10)
fs = S.stack(12, (-14, 82)); st = S.stack(8, (-10, 74)); cs = S.stack(10, (-60, 14))
lds = ams("lds", "low-density-structure", 4, (30, -26))
wet("solid", "solid-fuel-from-light-oil", (6, -50))
for i in (1, 2): wet(f"rfu{i}", "rocket-fuel", (0 + 6 * i, -46), ent="FluidMaker")
wet("conc", "concrete", (-4, -58), ent="FluidMaker")
box("pubox", (16, -56)); box("eebox", (-30, -26)); box("rocket", (30, -56)); 
x, y = S.fit((0, 0, 0, 0), (0, -58), 1, net=True); print(f"cbox = Chest<entity=storage-chest> @({x}, {y})")
print(f"""
fs6 = Stack<cell=SmeltCell, recipe=iron-plate, ore=iron-ore, fuel=coal, out=iron-plate, n=12> @({fs[0]}, {fs[1]})
steel2 = Stack<cell=SmeltCell, entity=steel-furnace, recipe=steel-plate, ore=iron-plate, fuel=coal, out=steel-plate, n=8> @({st[0]}, {st[1]})
cs4 = Stack<cell=SmeltCell, recipe=copper-plate, ore=copper-ore, fuel=coal, out=copper-plate, n=10> @({cs[0]}, {cs[1]})
pump4 = OffshorePump @(-11, -55, rot 3)
more feore9: {fe} -> fs6[0].ore_in
more coal9: {ck} -> fs6[0].fuel_in, steel2[0].fuel_in
more feplate9: fs6[-1].p_out -> steel2[0].ore_in
more steel9: steel2[-1].p_out -> {f(lds)}, steel0.fill
more cuore9: {cu} -> cs4[0].ore_in
more coal10: {cq} -> cs4[0].fuel_in
more cuplate9: cs4[-1].p_out -> {f(lds)}
more plastic: -> {f(lds, r=" rate=0.13/s")}
more light: -> solid.in1, rfu1.fin, rfu2.fin
more solid: solid.take -> rfu1.feed, rfu2.feed
more rocketstuff: {f(lds, "take")} -> rocket.fill
more rfuel: rfu1.take, rfu2.take -> rocket.fill
more pu: pu1.take, pu2.take -> pubox.fill
more ee: ee1.take, ee2.take -> eebox.fill
more water9: pump4.out -> conc.fin
more conc: conc.take -> cbox.fill
""")
