"""defence.py: the second guard, after the reactor was lost to a pack from the north at 5:50: the north side as one line of clumps no more than 17 apart, and the western iron."""
from metal import *
NORTH = [(0, -54), (34, -52), (66, -40), (96, -16), (-46, -14), (16, -60), (50, -54), (83, -48), (98, -30), (-14, -64), (-66, -4), (100, 6)]
WEST = [(-164, 66), (-164, 82), (-150, 94), (-150, 60), (-120, 66), (-95, 74)]
def guard2(w, st, at, reach=6):
    """Clumps of four where they are drawn, or as near as the ground has room."""
    out = []
    with w.stage(st):
        for x, y in at:
            for r in range(reach + 1):
                spot = next(((x + a, y + b) for a in range(-r, r + 1) for b in range(-r, r + 1) if max(abs(a), abs(b)) == r and not any((x + a + i, y + b + j) in w.at or (x + a + i, y + b + j) in w.hard for i in range(-2, 5) for j in range(-2, 5))), None)
                if spot: break
            if not spot: print("  no room for a clump at", x, y); continue
            for dx in (0, 3):
                for dy in (0, 3): w.put("gun-turret", spot[0] + dx, spot[1] + dy); out.append((spot[0] + dx, spot[1] + dy))
    return out
def ironwest(w):
    """The small rich field west of the base feeds the old lines at their heads: two mining lines, one belt east."""
    N = "ironw"
    with w.stage("iw_port1"): w.put("roboport", -71, 72)
    w.autopoles("iw_port1", N, [w.at[-71, 72]], start=w.nets["iron"])
    with w.stage("iw_port2"):
        x0 = max(p.x for p in w.nets[N] if p.y > 65) if any(p.y > 65 for p in w.nets.get(N, [])) else -66
        w.put("roboport", -119, 76)
    w.autopoles("iw_port2", N, [w.at[-119, 76]])
    with w.stage("ironwest"):
        for y, st in ((75, "ironwest"), (82, "ironwest")):
            skip = tuple((2, 5, s) for s in (1, -1)); mine(w, "iron-ore", N, lambda u, v, y=y: (-142 - u, y + v), [(st, (0, 1, 2))], 700, "E", skip=skip)
        w.belt([(-141, 75), (-141, 81)]); t = w.belt([(-141, 82), (-45, 82), (-45, 90), (-29, 90)]); read_belt(t[1]); w.hang(t[1], "red", N)
        for x in (-27, -20, -13):
            w.put("splitter", x - 1, 90, "E"); top = 88 if x != -13 else 81; w.belt([(x, 89), (x, top)])
            w.belt([(x, 90), ({-27: -22, -20: -15, -13: -7}[x], 90)])
        w.belt([(-6, 90), (-6, 81)])
        for x, y in ((-124, 72), (-130, 76), (-137, 78)): w.pole(x, y, N)
    return w
def limits(w):
    """More magazines, turrets and ports in the store than the opening asked for."""
    es = []
    for x, y, h, i, n in ((-2, 29, 31, "firearm-magazine", 900), (-5, 35, 33, "gun-turret", 60)):
        for e in (w.at[x, y], w.at[x, h]): assert e.attrs["circuit_condition"]["first_signal"]["name"] == i, (e.name, e.attrs); e.attrs["circuit_condition"] = cond((i, "<", n)); es.append(e)
    r = w.r2; x = r.xc(3)
    for e in (w.at[x, 33], w.at[x, 31]): assert e.attrs["logistic_condition"]["first_signal"]["name"] == "roboport"; e.attrs["logistic_condition"] = cond(("roboport", "<", 4)); es.append(e)
    w.retune("limits", es)
if __name__ == "__main__":
    w = all_metal(); ironwest(w); g = guard2(w, "guardn", NORTH); h = guard2(w, "guardw", WEST); limits(w); print(len(g), len(h), "turrets"); w.write(only=["guardn", "guardw", "iw_port1", "iw_port2", "ironwest"])
    for s in ("iw_port1", "iw_port2", "ironwest"): print(s, w.bill(s))
