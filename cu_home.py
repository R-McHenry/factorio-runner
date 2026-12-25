"""New drills on what is left of the home copper (119,000 at 60:45); their belt joins the old one above its bend at (-36,36)."""
from s22_walls import *
def draw(r):
    no = power.taken(r, -75, 5, 0, 60); S = Sheet2(); ps = mine(S, -57, 28, 3)
    for k in [k for k in S.e if k[0] == "electric-mining-drill" and set(tiles(*k)) & no]: del S.e[k]
    S.belt((-57, 28), (-40, 28)); S.tile("underground-belt", -39, 28, 4, type="input"); S.tile("underground-belt", -37, 28, 4, type="output"); S.belt((-36, 28), (-36, 35)); S._one("transport-belt", -36, 35, 8)
    bad = [k for k in S.e if set(tiles(*k)) & no]
    for k in bad: del S.e[k]
    S.wires = [q for q in S.wires if q[0] in S.e and q[2] in S.e]; S.wire(ps[2], S.put(MP, -43.5, 31.5)); return S, bad
if __name__ == "__main__":
    r = Run(log=False); S, bad = draw(r); print(S.bill(), "dropped", bad)
    if len(sys.argv) > 1: r.lay(S, "new drills on the home copper")
