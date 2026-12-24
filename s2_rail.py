"""Stage 2, the first line: the far iron (c 291), coal (c 73), the iron smelter (c 105 in, c 137 out)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tf")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from line import *
from s1_home import *
X0, X1 = 54, 308
FE_MINE = dict(c=291, side="n", end=-10, name="Fe mine"); FE_IN = dict(c=105, side="s", end=98, name="Fe smelter")
FE_OUT = dict(c=137, side="s", end=98, name="Iron"); COAL = dict(c=73, side="s", end=98, name="Coal mine")
def track1():
    p = Plan("line 1")
    main(p, X0, X1); east_end(p, X1)
    e = p.track(X0, YW, 12, "L2S11R10"); p.signal(e[0]); p.signal(e[14])
    assert e[-1][1:] == (YE, 4), e[-1]
    p.track(e[-1][0], YE, 4, f"S{(X0-e[-1][0])//2}")
    for x in (170, 202, 234, 266): p.signal((x, YE, 4)); p.signal((x, YW, 12))
    return p
def stubs1(which=(FE_MINE, FE_IN, FE_OUT, COAL)):
    p = Plan("stubs 1")
    for s in which:
        r = stub(p, s["c"], s["side"], s["name"], n=15 if s["end"] == 98 else 24); assert r["end"] == s["end"], (r, s)
    return p
def mine_fe():
    """24 drills on two belts that run down both sides of the platform"""
    p = Plan("far iron")
    c = FE_MINE["c"]
    for b in (c-5, c+4):
        for y in (-66, -62, -59, -55, -52, -48): p.add(DR, b-3, y, E); p.add(DR, b+1, y, W)
        p.belt([(b, -66), (b, FE_MINE["end"]+20)])
        for y in (-63, -56, -49, -42, -35, -28, -21, -14, -7, 0): p.add("medium-electric-pole", b+1, y)
    load(p, FE_MINE, True); load(p, FE_MINE, False)
    return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
