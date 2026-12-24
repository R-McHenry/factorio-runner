"""far.py: the eastern iron, two million, 230 cells off: four ports, a line of big poles, two mining lines and one fast belt home to the double smelter, whose other ends it joins."""
from packs import *
EAST = [(264, -74), (290, -76), (314, -68), (316, -46), (292, -34), (262, -38), (140, -68), (176, -68), (212, -68), (114, -62)]
FAST = "fast-transport-belt"
def far(w):
    N = "irone"; bigs = [(97, -36), (120, -50), (149, -50), (178, -50), (207, -50), (236, -50), (263, -50)]; ports = [(125, -44), (173, -44), (221, -44), (267, -44)]
    with w.stage("far_1"): w.pole(90, -33, N) if (90, -33) not in w.at else None
    w.nets.setdefault(N, []).append(w.at[86, -33]) if (86, -33) in w.at else None
    reach = {0: 2, 1: 3, 2: 5, 3: 7}
    for i, (x, y) in enumerate(ports):
        st = f"far_{i + 1}"
        with w.stage(st):
            for b in bigs[0 if i == 0 else reach[i - 1]:reach[i]]: w.pole(*b, N, name="big-electric-pole")
            w.put("roboport", x, y)
        w.autopoles(st, N, [w.at[x, y]], start=[p for p in w.nets[N] if p.name == "big-electric-pole"])
    st = "far_mine"
    for y in (-58, -51): mine(w, "iron-ore", N, lambda u, v, y=y: (274 + u, y + v), [(st, (0, 1, 2, 3))], 260, "W")
    with w.stage(st):
        r1 = w.belt([(273, -58), (273, -55)]); r2 = w.belt([(273, -51), (273, -53)])
        for r in (r1, r2): pass
        for x, y in ((269, -47), (274, -44)): w.pole(x, y, N)
    w.autopoles(st, N, [e for e in w.ents.values() if e.stage == st])
    with w.stage("far_belt"):
        w.belt([(273, -54), (104, -54), (104, 64), (31, 64)]); w.put("splitter", 30, 64, "W"); w.put("transport-belt", 29, 64, "W")
        # half goes on west under the hand and the old line, and comes to the upper feed by the belt that already leads there
        w.belt([(29, 65), (13, 65)]); w.ug(12, 65, "W", 4); w.belt([(7, 65), (-3, 65)]); w.ug(-4, 65, "W", 4); w.belt([(-9, 65), (-12, 65)])
    es = []
    for e in w.ents.values():
        if e.name == "transport-belt" and e.y in (62, 52) and -6 < e.x < 30: e.name = FAST; es.append(e)
    w.retune("feedfast", es)
    es = [e for e in w.ents.values() if e.stage == "far_belt" and e.name == "transport-belt" and e.y <= 64 and e.x >= 31 and (e.x, e.y) != (39, 64)]; w.retune_as("farfast", es, FAST)            # 39,64 becomes the second steelworks' splitter
    return w
if __name__ == "__main__":
    w = all_packs(); far(w); g = guard2(w, "far_guard", EAST); print(len(g), "turrets")
    r = w.r1
    es = []
    for e in w.ents.values():
        g = e.attrs.get("circuit_condition") or {}
        for i, n in (("fast-transport-belt", 400), ("transport-belt", 400), ("electric-mining-drill", 40), ("big-electric-pole", 20)):
            if g.get("first_signal", {}).get("name") == i and 26 < e.y < 38 and -20 < e.x < 34 and "assembling" + e.name + "inserter" and any(t[0] is e and t[1] == "green" for t in w.todo): g["constant"] = n; es.append(e)
    w.retune("limits2", es); print(len(es), "limits")
    w.write(only=[s for s in w.stages if s.startswith("far")])
    for s in w.stages:
        if s.startswith("far"): print(s, w.bill(s))
