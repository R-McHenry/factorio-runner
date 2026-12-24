"""Robot highways: a roboport every 48 to 50 cells along both ore lines, so that home's own robots feed the guns and mend the belts at the mines 430 cells off."""
from lib import *
def way(name, line, at, last, off):
    L = Lay(name); P = [p for p in poles_of(line) if p[2] == -25]; st = []
    for x in at:
        k, px, py = min(P, key=lambda p: abs(p[1] - x)); L.put("medium-electric-pole", px, py - 2); L.put("roboport", px + 1, py - 5)
        a = L.at[px, py - 2]; L.put(k, px, py); L.w.append(("copper", a, L.at[px, py])); st.append(px + 3)
    (a, b), (x, y), (k, u, v) = last; L.put("roboport", a, b); L.put("medium-electric-pole", x, y); L.put(k, u, v); L.w.append(("copper", L.at[x, y], L.at[u, v])); st.append(a + 2)
    print(name, st, [b - a for a, b in zip(st, st[1:])], "clash", sorted(off & {c for k, e in L.e.items() if e[0] == "roboport" for c in e[5]})); L.save(); return st
if __name__ == "__main__":
    way("way_iron", "line_iron", [56 + 45 * i for i in range(8)], ((416, -32), (415, -28), ("medium-electric-pole", 417, -25)), cells_of("line_iron", "line_iron2", "mine_iron2", "guard_iron", "guard2_iron", "guard3_iron", "guard4", "guard_home"))
    way("way_copper", "line_copper", [-134 - 49 * i for i in range(6)], ((-423, -31), (-424, -28), ("small-electric-pole", -425, -25)), cells_of("line_copper", "line_copper2", "mine_copper2", "guard_copper", "guard2_copper", "guard3_copper", "guard4", "guard_home"))
