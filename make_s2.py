"""s2: the lab block, 15 labs round one request chest (a: the first lab, b: the rest)."""
from lib import *
def ins_to(L, x, y, side): L.ins(x, y, side)
a = Lay("s2a_lab"); a.add(REQ, -44, -116, **reqs(automation_science_pack=20, logistic_science_pack=20)); a.ins(-45, -116, "E"); a.add("lab", -47, -116)
a.pole((-55, -103), (-47, -103), (-47, -108), (-46, -114), (-46, -118))
a.write()
b = Lay("s2b_labs"); b.used = {c: n for c, n in a.used.items() if n != POLE}
b.ins(-43, -116, "W"); b.add("lab", -41, -116); b.ins(-39, -116, "W"); b.add("lab", -37, -116); b.ins(-49, -116, "E"); b.add("lab", -51, -116)
for y, ry in ((-119, -117), (-113, -115)):
    b.ins(-44, ry, "S" if y < -116 else "N"); b.add("lab", -44, y)
    b.ins(-46, y, "E"); b.add("lab", -48, y); b.ins(-50, y, "E"); b.add("lab", -52, y)
    b.ins(-42, y, "W"); b.add("lab", -40, y); b.ins(-38, y, "W")
    if y == -119: b.add("lab", -36, y)      # the other's place is the sulfur works' pipe
b.pole((-42, -118), (-50, -118), (-38, -118), (-50, -114), (-42, -114), (-38, -114))
b.write()
