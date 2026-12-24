from fit import Site
S = Site('s06'); A = "Assembler<entity=assembling-machine-2, recipe="
def ams(name, recipe, n, near, m=2):
    ps = [S.am(near, m) for _ in range(n)]
    print("\n".join(f"{name}{i+1} = {A}{recipe}> @({x}, {y})" for i, (x, y) in enumerate(ps))); return [f"{name}{i+1}" for i in range(n)]
f = lambda ns, p="feed", r="": ", ".join(f"{n}.{p}{r}" for n in ns)
print("# --- day 7: circuits were starving at 16 a minute. A fourth iron row, more copper, a second nest of circuits, better assemblers at the throats")
fe = ", ".join(S.mine(f"fe_{q}", "iron-ore", 1, p, least=12) for q, p in (("k", (-34, 80)), ("l", (-34, 87)), ("m", (-26, 88)), ("n", (-14, 86))))
ck = S.mine("co_r", "coal", 1, (42, 60), least=16)
f5 = S.stack(12, (-22, 52)); ec = ams("ec3_", "electronic-circuit", 2, (-18, 22)); cb = ams("cab7_", "copper-cable", 3, (-16, 18)); g = ams("gear7_", "iron-gear-wheel", 1, (32, 24))
l2 = S.stack(8, (30, -50), cell="lab", m=2)
print(f"""
labs2 = Stack<cell=LabCell4, p1=automation-science-pack, p2=logistic-science-pack, p3=military-science-pack, p4=chemical-science-pack, p5=production-science-pack, p6=utility-science-pack, p7=space-science-pack, p8=metallurgic-science-pack, n=8> @({l2[0]}, {l2[1]})
more red2: labs[-1].o1 -> labs2[0].i1
more green2: labs[-1].o2 -> labs2[0].i2
more blue2: labs[-1].o4 -> labs2[0].i4
more mil2: labs[-1].o3 -> labs2[0].i3
fs5 = Stack<cell=SmeltCell, recipe=iron-plate, ore=iron-ore, fuel=coal, out=iron-plate, n=12> @({f5[0]}, {f5[1]})
more feore7: {fe} -> fs5[0].ore_in
more coal7: {ck} -> fs5[0].fuel_in
more feplate7: fs5[-1].p_out -> {f(ec)}, {f(g)}, ec1.feed
more cuplate6: -> {f(cb)}
more cable8: {f(cb, "take")} -> {f(ec)}
more circuit7: {f(ec, "take")} -> gi.feed, {f([f"rc{i}" for i in (1, 2, 3)])}
more gear7: {f(g, "take")} -> gi.feed, gb.feed
""")
