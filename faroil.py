"""faroil.py: seven wells 200 cells south-east, and the works that crack them: three refineries and three plastic plants between the coal line and the open east.
One red wire runs the whole way, on the big poles: the pumps stop when the gas tank by the plastic is full."""
from floors import *
N3 = "oil3"
FIELD = [(158, 250), (178, 256), (202, 246), (202, 224), (180, 218), (156, 226)]
SOUTH = [(-30, 92), (-6, 92), (18, 92), (42, 92), (64, 83), (88, 83)]
def faroil(w):
    on = lambda i, op, n: dict(on=(i, op, n), wire="red:" + N3)
    def gates(k, e):
        r = str(dict(e.attrs).get("recipe", ""))
        if e.name == "storage-tank": return dict(wire="red:" + N3)
        if e.name == "oil-refinery": return on("petroleum-gas", "<", 20000)
        if "heavy-oil-cracking" in r: return on("heavy-oil", ">", 4000)
        if "light-oil-cracking" in r: return on("light-oil", ">", 3000)
        if "plastic" in r: return on("plastic-bar", "<", 180)
    w.load("oil3", "out/oil3_raw.fkp", gates)
    with w.stage("oil3"):
        for x in (114, 120, 126): w.put("inserter", x - 1, 6, "N"); w.put("long-handed-inserter", x + 1, 6, "S")
        # coal: a branch off the boilers' line
        e = w.at.pop((105, 8)); del w.ents[e.key]; w.put("splitter", 106, 8, "N"); w.belt([(106, 7), (106, 5), (127, 5)])
        b = w.belt([(128, 4), (108, 4)]); w.ug(107, 4, "W", 4); w.belt([(102, 4), (95, 4)]); w.ug(94, 4, "W", 2); read_belt(b[2]); w.hang(b[2], "red", N3)
    w.autopoles("oil3", N3, [e for e in w.ents.values() if e.stage == "oil3"], start=[p for p in w.nets["power"] if p.y == 0])
    bigs = [(121, 46), (131, 75), (141, 104), (151, 133), (161, 162), (169, 192), (177, 222), (181, 230)]; ports = [(115, 62), (131, 108), (147, 154), (163, 200), (183, 226)]
    reach = [2, 4, 5, 7, 8]
    for i, (x, y) in enumerate(ports):
        st = f"of_{i + 1}"
        with w.stage(st):
            for b in bigs[0 if i == 0 else reach[i - 1]:reach[i]]: w.pole(*b, N3, name="big-electric-pole")
            w.put("roboport", x, y)
        if i == 0:                                                   # the wire's way from the works to the first big pole
            with w.stage("oil3"):
                p = max((p for p in w.nets[N3] if p.name == "medium-electric-pole" and p.y < 46), key=lambda p: p.y); x0, y0 = p.x, p.y; print("from", x0, y0)
                while abs(x0 - 121) + abs(y0 - 46) > 6:
                    nx, ny = next((c for r in range(8, 1, -1) for c in sorted(((x0 + a, y0 + b) for a in range(-r, r + 1) for b in (r, r - 1)), key=lambda c: abs(c[0] - 121) + abs(c[1] - 46)) if c not in w.at and (c[0] - x0) ** 2 + (c[1] - y0) ** 2 <= 64 and c[1] < 45), None); w.pole(nx, ny, N3); x0, y0 = nx, ny
        w.autopoles(st, N3, [w.at[x, y]], start=[p for p in w.nets[N3] if p.name == "big-electric-pole"])
    with w.stage("of_6"): b = w.pole(150, 50, N3, name="big-electric-pole"); w.put("roboport", 155, 54)          # the pipe's corner lies out of the others' reach
    w.autopoles("of_6", N3, [w.at[155, 54]], start=[b])
    with w.stage("of_jacks"):
        gas = on("petroleum-gas", "<", 20000)
        for x, y, d in ((168, 239, "E"), (173, 244, "N"), (176, 236, "S"), (176, 241, "N"), (186, 234, "S"), (186, 240, "N"), (192, 238, "W")): w.put("pumpjack", x, y, d, **gas)
        for c in [(x, 238) for x in range(170, 191)] + [(174, y) for y in range(239, 243)] + [(177, 239), (185, 236), (185, 237), (190, 239)]: w.put("pipe", *c)
    w.autopoles("of_jacks", N3, [e for e in w.ents.values() if e.stage == "of_jacks"])
    with w.stage("of_pipe"):
        a = pipeway(w, (180, 237), (117, 41), "N", "N", box=(100, 38, 200, 240)); w.put("pipe", 117, 41)
        b = pipeway(w, (107, -11), (109, 41), "S", "N", box=(106, -12, 140, 60)); w.put("pipe", 109, 41); print("crude", len(a), "water", len(b))
    guard2(w, "of_guard", FIELD); guard2(w, "guards", SOUTH)
    es = []
    for e in w.ents.values():
        g = e.attrs.get("circuit_condition") or {}
        if g.get("first_signal", {}).get("name") == "pipe-to-ground" and any(t[0] is e and t[1] == "green" for t in w.todo): g["constant"] = 160; es.append(e)
    w.retune("limits3", es); print(len(es), "limits")
    return w
def all_faroil(): w = all_floors(); return faroil(w)
if __name__ == "__main__":
    w = all_faroil(); S = [s for s in w.stages if s.startswith("of_") or s in ("oil3", "guards")]; w.write(only=S)
    for s in S: print(s, w.bill(s))
