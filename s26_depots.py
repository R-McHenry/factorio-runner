"""Stage 26: fourteen trains need more than ten waiting places: depots on the south side west of the works."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s25_high_science import *
def depots(cs=(-145, -177, -209)):
    p = Plan("more depots")
    for c in cs: stub(p, c, "s", "Depot", n=15)
    return p
def fuel_corner():
    """the front engine's hands at the old coal mine, coal only; robots keep the chest filled (care.feed(70, 91, ...))"""
    lua("for _,e in pairs(S.find_entities_filtered{name='entity-ghost',area={{70,90},{72,92}}}) do e.destroy() end")
    p = Plan("fuel corner"); f = fl("coal"); p.chest(70, 91, "wooden-chest"); p.ins(71, 91, E, "fast-inserter", **f); p.ins(70, 90, S, "fast-inserter", **f); return p
def chores():
    """what has to be asked for again as time goes by: packs for the labs, coal for engines that stand in the robots' reach"""
    packs(); fuel_up("coal", 40, 8)
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
