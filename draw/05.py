from fit import Site
S = Site('s05'); A = "Assembler<entity=assembling-machine-1, recipe="; nl = "\n"
def ams(name, recipe, n, near, m=1):
    ps = [S.am(near, m) for _ in range(n)]
    print("\n".join(f"{name}{i+1} = {A}{recipe}> @({x}, {y})" for i, (x, y) in enumerate(ps))); return [f"{name}{i+1}" for i in range(n)]
f = lambda ns, p="feed", r="": ", ".join(f"{n}.{p}{r}" for n in ns)
print("# --- day 6: oil under the solar panels' nose, blue packs behind the labs, engines by the lake")
print('import Refinery, ChemPlant, Pumpjack from "machines.fk"')
print("\n".join(f"pj{i+1} = Pumpjack @({x}, -10{r})" for i, (x, r) in enumerate(((6, ", rot 2"), (11, ", rot 2"), (16, ", rot 2")))))
S.taken |= {(x, y) for x in range(4, 19) for y in range(-14, -7)}
rf = [S.fit((-2, -2, 2, 2), (x, -33), 2) for x in (2, 11, 20)]
print("\n".join(f"rf{i+1} = Refinery<recipe=advanced-oil-processing> @({x}, {y})" for i, (x, y) in enumerate(rf)))
pl = S.fit((-1, -1, 1, 1), (rf[2][0] + 7, rf[2][1] - 5), 2); su = S.fit((-1, -1, 1, 1), (rf[0][0], rf[0][1] - 7), 2)
print(f"plas = ChemPlant<recipe=plastic-bar> @({pl[0]}, {pl[1]}, rot 2)\nsulf = ChemPlant<recipe=sulfur> @({su[0]}, {su[1]}, rot 2)")
pw = (-17, -40)
en = ams("eng", "engine-unit", 5, (-40, -14), 2); g6 = ams("geng", "iron-gear-wheel", 1, (-38, -6), 2); p6 = ams("peng", "pipe", 1, (-43, -6), 2)
rc = ams("rc", "advanced-circuit", 5, (36, -38), 2); cr = ams("crc", "copper-cable", 1, (34, -30), 2)
bl = ams("blue", "chemical-science-pack", 6, (52, -30), 2)
cu = ", ".join(S.mine(f"cu_{q}", "copper-ore", 1, p, least=14) for q, p in (("g", (-44, 38)), ("h", (-52, 34)), ("i", (-50, 26)))); ck = S.mine("co_k", "coal", 1, (54, 53)); cp = S.mine("co_p", "coal", 1, (60, 46))
c3 = S.stack(8, (-54, 8)); ec = ams("ec2_", "electronic-circuit", 1, (-34, 6)); cb = ams("cab3_", "copper-cable", 2, (-36, 8))
sq = S.fit((0, 0, 0, 0), (-38, -9), net=True)
print(f"""
stq = Requester<item=steel-plate, count=100> @({sq[0]}, {sq[1]})
pump2 = OffshorePump @(-14, -46, rot 0)
cs3 = Stack<cell=SmeltCell, recipe=copper-plate, ore=copper-ore, fuel=coal, out=copper-plate, n=8> @({c3[0]}, {c3[1]})
more crude: pj1.out, pj2.out, pj3.out -> rf1.in2, rf2.in2, rf3.in2
more gas: rf1.out3, rf2.out3, rf3.out3 -> plas.in1, sulf.in2
more water2: pump2.out -> sulf.in1
more cuore6: {cu} -> cs3[0].ore_in
more coal6: {ck} -> cs3[0].fuel_in
more coalp: {cp} -> plas.feed
more cuplate6: cs3[-1].p_out -> {f(cb)}, {f(cr)}
more cable6: {f(cb, "take")} -> {f(ec)}
more cable7: {f(cr, "take")} -> {f(rc)}
more circuit6: {f(ec, "take")} -> {f(rc)}
more plastic: plas.take -> {f(rc)}
more rcirc: {f(rc, "take")} -> {f(bl)}
more feplate4: -> {f(g6)} , {f(p6)}, {f(ec)}
more gear6: {f(g6, "take")} -> {f(en)}
more pipe6: {f(p6, "take")} -> {f(en)}
more steel6: stq.take rate=1/s -> {f(en)}
more engines: {f(en, "take")} -> {f(bl)}
more sulfur: sulf.take -> {f(bl)}
more blue: {f(bl, "take")} -> labs[0].i4
""")
