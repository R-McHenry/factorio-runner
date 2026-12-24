"""solid.py: the eastern oil works' spare gas as solid fuel for the eastern half of the coal station: three plants, a belt of their own that comes in at the far end of the boilers' line.
And three more drills in the coal of the station. All on the station's own grid."""
from shops import *
def solid(w):
    N = "power"
    with w.stage("solid"):
        for x in range(132, 136): w.put("pipe", x, 25)
        for y in range(24, 10, -1): w.put("pipe", 135, y)
        tank = w.at[130, 24]; last = tank
        for y in (20, 16, 12):
            g = dict(on=("petroleum-gas", ">", 3000)); p = w.put("chemical-plant", 137, y, "W", recipe="solid-fuel-from-petroleum-gas", **g); h = w.put("inserter", 139, y, "W", **g)
            w.link(last, p, "red"); w.link(p, h, "red"); last = p
        e = w.at.pop((132, -14)); del w.ents[e.key]
        w.belt([(140, 21), (140, -13)]); w.put("transport-belt", 140, -14, "W"); w.ug(139, -14, "W", 2); w.belt([(136, -14), (135, -14)]); w.ug(134, -14, "W", 2)
        for x in range(120, 132): e = w.at.pop((x, -14)); del w.ents[e.key]; w.put("transport-belt", x, -14, "W")
        for y in (18, 10, 2, -6): w.pole(139, y, N)
    return w
def morecoal(w):
    P = dict(on=("coal", "<", 900), wire="red:pcoal"); st = "coal3"
    with w.stage(st):
        for y in (48, 51): w.put("electric-mining-drill", 49, y, "E", **P)
        w.belt([(51, 52), (51, 47)])
    w.autopoles(st, "pcoal", [e for e in w.ents.values() if e.stage == st], start=[p for p in w.nets["pcoal"] if (p.x, p.y) in PCOAL]); return w
if __name__ == "__main__":
    w = morecoal(solid(shops(plastic4(stand())))); w.write(only=["solid", "coal3"]); print(w.bill("solid"), w.bill("coal3"))
