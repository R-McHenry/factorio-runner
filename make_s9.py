"""s9: the oil block: pipes by the toolkit's router (oil.fk), hands, chests and poles by hand."""
from lib import *
G = read_terrain(os.path.join(HERE, "ground.txt"))
def stood(*names):
    """the cells of layouts already drawn"""
    off = set()
    for n in names:
        l = read_layout(os.path.join(OUT, n + ".fkp"))
        for e in l.entities.values(): off |= {tuple(c) for c in l.cells(CAT, e)}
    return off
KIT = {(x, y) for x in range(-66, -57) for y in range(-121, -115)} | {(x, y) for x in (-56, -55) for y in (-120, -119, -117, -116)} | {(x, y) for x in range(-46, -42) for y in range(-89, -85)}
def route_pipes(L, fk, off, box):
    """the design's machines and the pipes the router finds, taken into L; `off` are cells to leave free, `box` where it may lay"""
    force(research="all"); d = elaborate(os.path.join(HERE, fk)); base = standing_layout(d); t = asks(d)
    x0, y0, x1, y1 = box; inside = {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
    ring = {(x, y) for x in range(x0 - 12, x1 + 13) for y in range(y0 - 12, y1 + 13)} - inside
    r = route(d, base, t, options=Options(keep_off=frozenset(off | ring | set(G.blocking()) | set(G.cliffs)), effort=Scoped(Effort(lanes=False, ground=True))))
    j = judge(d, r.layout, t, routed=r)
    for f in j.findings:
        if not f.warning: print("  ", f.code, f.where, f.msg)
    for k, e in r.layout.entities.items():
        x, y = r.layout.xy(e); L.add(e.name, x, y, "NESW"[int(r.layout.dir(e) or 0) // 4], **{a: v for a, v in e.attrs if a in ("recipe",)})
if __name__ == "__main__":
    L = Lay("s9_oil")
    H = [  # hands and chests: (kind, x, y, dir, attrs)
        (INS, -50, -122, "E", {}), (REQ, -49, -122, "N", reqs(solid_fuel=50)), (INS, -48, -122, "W", {}),
        (INS, -54, -122, "E", {}), (PASS, -55, -122, "N", dict(bar=10)), (INS, -44, -122, "W", {}), (PASS, -43, -122, "N", dict(bar=10)),
        (REQ, -48, -127, "N", reqs(engine_unit=10, electronic_circuit=20)), (INS, -48, -128, "S", {}), (INS, -49, -128, "N", limit("electric-engine-unit", 50)), (PASS, -49, -127, "N", dict(bar=6)),
        (REQ, -44, -127, "N", reqs(battery=20, steel_plate=10, electronic_circuit=20)), (INS, -44, -128, "S", {}), (INS, -46, -130, "W", {}),
        (A2, -44, -130, "N", dict(recipe="flying-robot-frame")), (INS, -42, -130, "W", {}), (A2, -40, -130, "N", dict(recipe="logistic-robot")),
        (REQ, -40, -133, "N", reqs(advanced_circuit=10, electronic_circuit=10)), (INS, -40, -132, "N", {}), (INS, -41, -132, "S", {}), (PASS, -41, -133, "N", dict(bar=2)),
        (REQ, -65, -123, "N", reqs(ice=50)), (INS, -64, -123, "W", {})]
    POLES9 = [(-45, -128), (-38, -131), (-51, -124), (-45, -124), (-54, -124), (-58, -127), (-64, -122), (-50, -127)]
    off = KIT | stood("s0_power", "s1_ring", "s2a_lab", "s2b_labs", "s4e_rods", "s6a_wells", "s6b_oil") | {(x, y) for x, y in POLES9}
    T = Lay("_t")
    for n, x, y, d, at in H: T.add(n, x, y, d)
    route_pipes(L, "oil.fk", off | set(T.used), (-66, -131, -37, -121))
    for n, x, y, d, at in H: L.add(n, x, y, d, **at)
    L.pole(*POLES9); L.write()
