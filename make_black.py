"""Ring 3, "black": stone field, coal field, and west to the ends of the other rings, where hands lift coal and stone across."""
from make_core import *
K = Ring(L, "black")
KW, KE, KT, KU, KL, KX = 54, 60, -23, 73, 88, -5
K.run([(KW, KT), (KE, KT), (KE, KL), (KX, KL), (KX, KU), (KW, KU)], reader=(KW, 20))
kwo = ((KW, 0), S, W); kwi = ((KW, 0), S, E); keo = ((KE, 0), S, E); kei = ((KE, 0), S, W)
for y in range(-22, 63, 7): K.pole(KW + 3 if y > -4 else KE + 1, y)
K.l.line((46, 47), (57, 48), "black", tag="line")
for p in (-22, -15, -8):
    for u in (p + 2, p + 5): 
        if u < -5: K.drill(kei, u, "stone", 260); K.drill(keo, u, "stone", 260)
for p in (41, 48, 55):
    for u in (p + 2, p + 5): K.drill(kwi, u, "coal", 620)
# hour 16: the strip under those is dug out, the rich part lies on the other side of the belt; and the first hour's coal pit has 9,000 in a chest
for y in (43, 46, 54, 60): K.drill(kwo, y, "coal", 620, tag="drills2")
K.pole(53, 56); K.pole(53, 62); K.pole(51, 41)
PIT = L.put("fast-inserter", 51, 50, "W", tag="black.pit", circuit_enabled=True, circuit_condition=cond("coal", "<", 14))
for x in (52, 53): L.put("transport-belt", x, 50, "E", tag="black.pit")
L.w.append(f"w 0 green {PIT} {L.at[KW, 50]}")
if GUARD: K.guard(56, 20)
# across to the core: hands counted by the core's own ring
R.hand(-6, 74, "E", "fast-inserter", items=["coal"], limit=("coal", 80), tag="link"); R.hand(-6, 76, "E", "fast-inserter", items=["coal"], limit=("coal", 80), tag="link"); R.hand(-6, 77, "E", "fast-inserter", items=["stone"], limit=("stone", 25), tag="link")
if __name__ == "__main__":
    from fk.api import read_terrain
    g = read_terrain(HERE + "/ground.txt"); L.wire_up(); [L.even(r) for r in (R, K)]; L.powered(); L.check(g.blocking())
    print(dict(L.write("black", lambda k, e: not k.startswith(("pad", "core.far", "core.more")))))
