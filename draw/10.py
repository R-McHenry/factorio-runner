from fit import Site
S = Site('s10'); S.trees = set()
A = "Assembler<entity=assembling-machine-2, recipe="
def ams(name, recipe, n, near, m=2):
    ps = [S.am(near, m) for _ in range(n)]
    print("\n".join(f"{name}{i+1} = {A}{recipe}> @({x}, {y})" for i, (x, y) in enumerate(ps))); return [f"{name}{i+1}" for i in range(n)]
f = lambda ns, p="feed", r="": ", ".join(f"{n}.{p}{r}" for n in ns)
print("# --- day 11: iron from the far west, for the home field is running dry; and more blue circuits")
for i, p in enumerate(((-52, 62), (-100, 74), (-140, 92))):
    S.ports.append(p); x, y = S.fit((-2, -2, 1, 1), p, 1); S.ports[-1] = (x, y); print(f"rp_w{i+1} = Port @({x}, {y})")
fe = S.mine("fe_wa", "iron-ore", 4, (-155, 75), flip=True, least=12) + ", " + S.mine("fe_wb", "iron-ore", 4, (-147, 76), flip=True, least=12)
ck = S.mine("co_u", "coal", 1, (44, 56), least=10)
a = S.stack(12, (-100, 92)); b = S.stack(12, (-72, 92))
for i in (3, 4):
    x, y = S.am(((0, 0), (0, 0), (0, 0), (15, -72), (10, -66))[i], 1); print(f"pu{i} = FluidMaker<recipe=processing-unit, entity=assembling-machine-2> @({x}, {y})")
ec = ams("ec11_", "electronic-circuit", 2, (24, -74)); cb = ams("cab11_", "copper-cable", 3, (30, -72))
g = [S.fit((-1, -1, 0, 0), q, 1) for q in ((-162, 70), (-162, 88), (-140, 66), (-138, 100))]
print("\n".join(f"gun8{i} = GunTurret @({x}, {y})" for i, (x, y) in enumerate(g))); open("guns2.txt", "w").write("\n".join(f"{x},{y}" for x, y in g))
print(f"""
fs7 = Stack<cell=SmeltCell, recipe=iron-plate, ore=iron-ore, fuel=coal, out=iron-plate, n=12> @({a[0]}, {a[1]})
fs8 = Stack<cell=SmeltCell, recipe=iron-plate, ore=iron-ore, fuel=coal, out=iron-plate, n=12> @({b[0]}, {b[1]})
more feore11: {fe} -> fs7[0].ore_in, fs8[0].ore_in
more coal11: {ck} -> fs7[0].fuel_in, fs8[0].fuel_in
more feplate4: fs7[-1].p_out ->
more feplate11: fs8[-1].p_out -> {f(ec)}
more cuplate9: -> {f(cb)}
more cable11: {f(cb, "take")} -> {f(ec)}
more circuit11: {f(ec, "take")} -> pu3.feed rate=1.1/s, pu4.feed rate=1.1/s
more rcirc: -> pu3.feed, pu4.feed
more acid: -> pu3.fin, pu4.fin
more pu: pu3.take, pu4.take ->
""")
