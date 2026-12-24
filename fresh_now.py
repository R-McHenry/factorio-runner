"""What holds an item its net does not carry, and what stands that the day's drawing does not know: decon lines, then the paste again.
  python fresh_now.py STEP READING.json NAME -> out/NAME.decon"""
import sys
from grow import *
from scripts.fresh import fresh
step, reading, name = sys.argv[1:4]
def boxes(c):
    out = []
    while c:
        x0, y0 = min(c, key=lambda p: (p[1], p[0])); x1, y1 = x0, y0
        while (x1 + 1, y0) in c: x1 += 1
        while all((x, y1 + 1) in c for x in range(x0, x1 + 1)): y1 += 1
        out.append(f"  decon {x0},{y0},{x1},{y1}"); c -= rect(x0, y0, x1, y1)
    return out
if __name__ == "__main__":
    force(research="none"); r = read_reading(reading); d = elaborate(P(sys.argv[4] if len(sys.argv) > 4 else "noodle.fk")); l = read_layout(P(f"out/{step}.fkp"), d)
    f = fresh(r, l, d, at=(0, 0, 0), paste=f"out/{step}a.fkp"); bench = ("b1", "b2", "b3", "b4", "b5")
    inbench = set()
    for k, e in l.entities.items():
        if k.split("/")[0] in bench: inbench |= {tuple(q) for q in l.cells(CAT, e)}
    c = set(); n = 0
    for x in f.rows:
        if tuple(x.cell) in inbench: continue
        n += 1; x0, y0, x1, y1 = x.box; c |= rect(x0, y0, x1, y1); print("  foreign", x.name, x.cell, x.holds, x.why[:80]) if n < 25 else None
    own = {}
    for e in l.entities.values():
        for q in l.cells(CAT, e): own[tuple(q)] = e.name
    at = {(e.name, tuple(l.xy(e))) for e in l.entities.values()}; kit = cells(read_reading(P("kit.json")).layout); m = 0
    for k, e in r.layout.entities.items():
        q = tuple(r.layout.xy(e))
        if (e.name, q) in at or all(own.get(tuple(z)) == e.name for z in r.layout.cells(CAT, e)) and "furnace" in e.name or q in kit or q in inbench or e.name == "spidertron" or "robot" in e.name: continue
        m += 1; print("  not drawn", e.name, q) if m < 25 else None; c |= {tuple(z) for z in r.layout.cells(CAT, e)}
    b = boxes(c); open(P(f"out/{name}.decon"), "w").write("\n".join(b)); print(n, "foreign,", m, "not drawn:", len(b), "boxes")
