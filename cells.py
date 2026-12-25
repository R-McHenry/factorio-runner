"""A circuit cell fed by robots: one chest asks for both plates, two cable machines hand their cable straight to the circuit machine between them.
No carrier ever lifts a cable: three out of four flights in the workshop were cable.
        y0  R h C C C h E E E h C C C h R       R asks for plates, h hand, C cable, E circuits
Circuit machine (assembler 2): 0.75 crafts in half a second = 1.5 a second at most; two cable machines give 2 x 6 cables a second, so its three hands are the limit."""
from s22_walls import *
A2 = "assembling-machine-2"
def cell(S, x, y):
    """17 by 4 tiles, its corner at x, y: chests at both ends, the product into a provider chest under the middle."""
    asks = lambda k, n: [{"index": 1, "filters": [{"index": i + 1, "name": a, "quality": "normal", "comparator": "=", "count": n} for i, a in enumerate(k)]}]
    S.tile("requester-chest", x, y + 1); S.tile("fast-inserter", x + 1, y + 1, 12); S.tile(A2, x + 2, y, 0, recipe="copper-cable")
    for j in (0, 1, 2): S.tile("fast-inserter", x + 5, y + j, 12)
    S.tile(A2, x + 6, y, 0, recipe="electronic-circuit")
    for j in (0, 1, 2): S.tile("fast-inserter", x + 9, y + j, 4)
    S.tile(A2, x + 10, y, 0, recipe="copper-cable"); S.tile("fast-inserter", x + 13, y + 1, 4); S.tile("requester-chest", x + 14, y + 1)
    S.tile("requester-chest", x + 6, y + 4); S.tile("fast-inserter", x + 6, y + 3, 8)                        # iron from below
    S.tile("passive-provider-chest", x + 8, y + 4, bar=10); S.tile("fast-inserter", x + 8, y + 3, 0)
    p = S.tile(MP, x + 5, y + 3); q = S.tile(MP, x + 9, y + 3); a = S.tile(MP, x + 1, y + 2); b = S.tile(MP, x + 13, y + 2); S.wire(a, p); S.wire(p, q); S.wire(q, b); return p
def cells(r, n=4, at=(100, 0)):
    no = power.taken(r, at[0] - 75, at[1] - 65, at[0] + 75, at[1] + 70); S = Sheet2(); got = []
    for d, x, y in sorted((abs(x - at[0]) + abs(y - at[1]), x, y) for x in range(at[0] - 60, at[0] + 45) for y in range(at[1] - 60, at[1] + 60)):
        if len(got) == n: break
        c = {(x + i, y + j) for i in range(-1, 16) for j in range(-1, 6)}
        if c & no: continue
        p = cell(S, x, y); no |= c; got.append((x, y)); r.say("circuit cell", x, y, tie_home(r, S, no, p))
    return S, got
ASK = """local n=0 local s=game.surfaces.nauvis for _,q in pairs(L) do local function ask(x,y,item,k) local e=s.find_entities_filtered{name='requester-chest',position={x+.5,y+.5},radius=.4}[1] if e then local S=e.get_logistic_sections() local c=S.sections[1] or S.add_section() c.set_slot(1,{value={type='item',name=item,quality='normal',comparator='='},min=k}) n=n+1 end end
ask(q[1],q[2]+1,'copper-plate',200) ask(q[1]+14,q[2]+1,'copper-plate',200) ask(q[1]+6,q[2]+4,'iron-plate',200) end rcon.print(n)"""
def ask(r, got): return r.lua("local L={" + ",".join(f"{{{x},{y}}}" for x, y in got) + "} " + ASK)
if __name__ == "__main__":
    r = Run(log=False); f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cells.json")
    if sys.argv[1] == "ask": r.say("chests that ask", ask(r, json.load(open(f))))
    else:
        S, got = cells(r, int(sys.argv[2])); print(got, S.bill()); old = json.load(open(f)) if os.path.exists(f) and sys.argv[1] == "more" else []
        if sys.argv[1] in ("lay", "more"): json.dump(old + got, open(f, "w")); r.lay(S, "circuit cells")
