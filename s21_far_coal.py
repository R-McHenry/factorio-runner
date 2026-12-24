"""Stage 21: the home coal is used up. A long north stub at c 325, off the east teardrop's own westbound track, to the 4.3 M field at (395,-155)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s20_robots import *
COAL_FAR = dict(c=325, side="n", end=-174, name="Far coal")
def last_home_coal():
    p = Plan("last home coal"); p.add(DR, 45, 57, S); p.add(DR, 42, 59, E); p.belt([(45, 60), (47, 60), (47, 61)]); p.add("transport-belt", 47, 61, E); poles(p, [(48, 58) if False else (44, 58)]); return p
def far_stub():
    p = Plan("far coal stub"); r = stub(p, 325, "n", "Far coal", n=106); assert r["end"] == COAL_FAR["end"], r
    big(p, [(329, 36)]+[(333, y) for y in (8, -20, -46, -64, -92, -120, -148)]); return p
XC = list(range(383, 411, 3))
def far_mine(n=5, first=0):
    """two rows of drills (n pairs each), each with its belt: the north row serves the platform's west side round its head, the south row the east side"""
    p = Plan("far coal mine"); c, end = COAL_FAR["c"], COAL_FAR["end"]; xs = XC[first:first+n]
    for b in (-162, -154):
        for x in xs: p.add(DR, x, b-3, S); p.add(DR, x, b+1, N)
    X = XC[n+first-1]+1
    p.belt([(X, -162), (334, -162), (334, -178), (c-5, -178), (c-5, end+21)])
    p.belt([(X, -154), (331, -154), (331, -176), (c+4, -176), (c+4, end+21)])
    for x in range(339, xs[0]-2, 8): p.add("medium-electric-pole", x, -158)
    for y in (-166, -158, -150): poles(p, [(xs[0]-2+(7*i if y != -158 else 0), y) for i in range(0, (3*n)//7+1 if y != -158 else 1)])
    load(p, COAL_FAR, True, hand="fast-inserter", hand2="fast-inserter", chest="iron-chest"); load(p, COAL_FAR, False, hand="fast-inserter", hand2="fast-inserter", chest="iron-chest"); return p
def far_guns(): return post([(414, -160), (414, -156), (414, -152), (395, -172), (399, -172), (318, -180), (322, -181), (314, -170), (395, -146), (391, -146)], 20, "far coal guns", ammo="piercing-rounds-magazine")
def far_links():
    p = Plan("far coal links"); poles(p, [(336, -151), (331, -151), (388, -158), (395, -158)]); return p
def far_names():
    """the new stop takes over the name the trains know; the old one is shut"""
    return lua("for _,e in pairs(S.find_entities_filtered{name='train-stop'}) do if e.backer_name=='Coal mine' and e.position.x<200 then e.backer_name='Old coal mine' e.trains_limit=0 elseif e.backer_name=='Far coal' then e.backer_name='Coal mine' end end P('named')")
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
