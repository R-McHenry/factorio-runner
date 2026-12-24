"""Ring 5, "rust": the rich iron field in the far west. Ore, coal, plates and steel ride one belt east to the blue ring's corner, where hands
lift plates and steel across; coal comes back the same way."""
from make_white import *
U = Ring(L, "rust")
UW, UE, UT, UB, UL, UX = -153, -147, 70, 85, 91, -59
U.run([(UW, UT), (UE, UT), (UE, UB), (UX, UB), (UX, UL), (UW, UL)], reader=(-100, UB))
uwo = ((UW, 0), S, (-1, 0)); ueo = ((UE, 0), S, E); uei = ((UE, 0), S, (-1, 0)); uto = ((0, UB), E, N); uti = ((0, UB), E, S); ulo = ((0, UL), E, S)
for y in (72, 79): U.pole(UW - 3, y); U.pole(UE - 3, y); U.pole(UE + 3, y)
U.pole(UW - 3, 86); U.pole(UE - 3, 86)
ORE, PLATE, STEEL = 500, 500, 90
for y in (74, 77, 81, 84): U.drill(uwo, y, "iron-ore", ORE); U.drill(uei, y, "iron-ore", ORE)
for y in (74, 77, 81): U.drill(ueo, y, "iron-ore", ORE)
cols = [-136 + 7 * i for i in range(11)]
for p in cols: U.pole(p, UB - 3); U.pole(p, UB + 3); U.pole(p, UL + 3)
def melt(side, p, *a):
    for u in (p - 2, p + 1, p + 3): U.furnace(side, u, *a, name="steel-furnace", kind="fast-inserter" if a[0] == "iron-plate" else "inserter", over=230 if a[0] == "iron-plate" else None)
for p in cols[1:7]: melt(uto, p, "iron-ore", "iron-plate", PLATE)          # eighteen for iron on the way east
for p in cols[7:10]: melt(uto, p, "iron-plate", "steel-plate", STEEL)      # nine and nine for steel
for p in cols[4:7]: melt(ulo, p, "iron-plate", "steel-plate", STEEL)
# the corner: plates and steel over to the blue ring, coal back
FE3 = "iron-plate"
for y in (85, 86, 87): B.hand(BW - 1, y, "W", "fast-inserter", items=[FE3], limit=(FE3, FE), tag="rust.link")
B.hand(BW - 1, 89, "W", "fast-inserter", items=["steel-plate"], limit=("steel-plate", 80), tag="rust.link")
for y in (90, 91): U.hand(BW - 1, y, "E", "fast-inserter", items=["coal"], limit=("coal", 120), tag="rust.link")
B.pole(BW - 1, 88, tag="rust.pole")
# the hands above drop on the blue ring's inner lane, which is crowded: a short belt that joins from the side fills the other one.
# its hands read the blue stretch they feed (green) and the blue guard (red)
JOIN = []
for x in range(-66, -57): L.put("transport-belt", x, 83, "E", tag="rust.join")
for x, it, n in ((-66, "iron-ore", 2), (-65, FE3, 20), (-64, FE3, 20), (-63, FE3, 20), (-62, "steel-plate", 9)):
    h = L.put("fast-inserter", x, 84, "S", tag="rust.join", use_filters=True, filters=filt([it]), circuit_enabled=True, circuit_condition=cond(it, "<", n)); JOIN.append(h)
L.w += [f"w 0 green {JOIN[-1]} {L.at[BW, 83]}", f"w 0 red {JOIN[-1]} {L.at[BW - 3, 84]}"] + [f"w 0 {c} {a} {b}" for a, b in zip(JOIN, JOIN[1:]) for c in ("green", "red")]
U.dense.update({"iron-ore": 20, "iron-plate": 20, "coal": 5})
if GUARD: U.guard(-104, 87)
L.put("roboport", -66, 70, tag="rust.port5"); L.put("roboport", -112, 77, tag="rust.port6"); L.line((-64, 73), (-60, 77), tag="rust.line"); L.pole(-111, 80, tag="rust.line")
if __name__ == "__main__":
    from fk.api import read_terrain
    g = read_terrain(HERE + "/ground.txt"); L.wire_up(); [L.even(r) for r in (R, K, B, W, U)]; L.powered(); L.check(g.blocking())
