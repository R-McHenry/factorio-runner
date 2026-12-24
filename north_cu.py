"""north_cu.py: the rich copper 200 cells north, brought down to the lane of the old smelter's ore belt that lay empty."""
from far import *
from trail import trail
NCU = [(8, -228), (34, -228), (4, -202), (40, -200), (12, -154), (40, -150), (12, -108), (40, -106)]
def plantcells():
    """The kit's plant, its pump and its pipe: laid by the router before this model knew of them."""
    l = read_layout("out/plant.fkp"); return {c for e in l.entities.values() for c in [(a + i, b + j) for a, b in [l.xy(e)] for i in range(-1, 2) for j in range(-1, 2) if e.name == "offshore-pump" or (i, j) == (0, 0)]}
def northcopper(w):
    N = "coppern"; bigs = [(26, -48), (26, -77), (26, -106), (26, -135), (26, -164), (26, -191)]; ports = [(31, -74), (31, -121), (31, -168)]
    w.nets.setdefault(N, []).append(w.at[24, -42])
    for i, (x, y) in enumerate(ports):
        st = f"ncu_{i + 1}"
        with w.stage(st):
            for b in bigs[2 * i:2 * i + 2]: w.pole(*b, N, name="big-electric-pole")
            w.put("roboport", x, y)
        w.autopoles(st, N, [w.at[x, y]], start=[p for p in w.nets[N] if p.name == "big-electric-pole"])
    st = "ncu_mine"
    for x in (20, 27): mine(w, "copper-ore", N, lambda u, v, x=x: (x + v, -205 - u), [(st, (0, 1))], 100, "S")
    with w.stage(st):
        w.belt([(20, -204), (23, -204)]); w.belt([(27, -204), (25, -204)]); w.put("transport-belt", 24, -204, "S"); w.pole(25, -198, N)
    w.autopoles(st, N, [e for e in w.ents.values() if e.stage == st])
    with w.stage("ncu_belt"):
        t = trail(w, (24, -203), (-34, 27), "W", start="S", keep={(x, y) for x in range(-20, -7) for y in range(-36, 6)} | plantcells())
    es = [e for e in w.ents.values() if e.name == "transport-belt" and (e.x == -35 and 22 <= e.y <= 41 or e.y == 41 and -36 < e.x < -32)]
    for e in es: e.name = FAST
    w.retune("orefast", es); return t
if __name__ == "__main__":
    w = all_packs(); far(w); guard2(w, "far_guard", EAST); t = northcopper(w); g = guard2(w, "ncu_guard", NCU); print(len(t), "belts", len(g), "turrets")
    w.write(only=[s for s in w.stages if s.startswith("ncu")])
    for s in w.stages:
        if s.startswith("ncu"): print(s, w.bill(s))
    c = [(e.x, e.y, e.d) for e in t]; print([c[0]] + [b for a, b in zip(c, c[1:]) if a[2] != b[2]] + [c[-1]])
