"""metal.py: more metal out of what stands: steel furnaces where stone ones were, longer mining lines."""
from north import *

def steel2(w):
    es = []
    for k in range(10):
        for y in (50, 47): e = w.at[-28 - 2 * k, y]; e.name = "steel-furnace"; es.append(e)
    w.retune("steelup", es)
    mine(w, "iron-ore", "steel", lambda u, v: (-20 + v, 67 + u), [("steel2", (2,))], 84, "N")

def copperup(w):
    """The copper column: steel furnaces, and a fast feed, since one lane of a yellow belt is all the ore it brought."""
    es = []
    for e in w.ents.values():
        if e.name == "stone-furnace" and -36 < e.x < -24 and e.y < 43: e.name = "steel-furnace"; es.append(e)
        if e.name == "transport-belt" and e.x == -32 and e.y <= 42: e.name = "fast-transport-belt"; es.append(e)
    w.retune("copperup", es); return len(es)

def ironup(w):
    es = []
    for e in w.ents.values():
        if e.name == "stone-furnace" and e.y > 50 and e.x > -5: e.name = "steel-furnace"; es.append(e)
    w.retune("ironup", es); return len(es)

def copper4(w):
    """A third mining line in the copper, north of the two."""
    st = "copper4"
    mine(w, "copper-ore", "copper", lambda u, v: (-43 - u, 22 + v), [(st, (0, 1))], 160, "E", skip=((0, 2, -1),))
    with w.stage(st): w.belt([(-42, 22), (-35, 22), (-35, 28)])
    w.autopoles(st, "copper", [e for e in w.ents.values() if e.stage == st])

def bricks(w):
    """Bricks on the stone field: two drills drop straight into an electric furnace, two furnaces into one chest."""
    st = "bricks"; c = dict(logi=("stone-brick", "<", 600))
    with w.stage(st):
        for x in (66,):
            for y, side in ((-20, "S"), (-14, "N"), (-7, "N")):
                w.put("electric-furnace", x, y, **c); w.put("electric-mining-drill", x - 3, y, "E", **c); w.put("electric-mining-drill", x + 3, y, "W", **c)
                w.put("inserter", x, y + 2 if side == "S" else y - 2, "N" if side == "S" else "S"); cy = y + 3 if side == "S" else y - 3
                if (x, cy) not in w.at: w.put("passive-provider-chest", x, cy)
    w.autopoles(st, "main", [e for e in w.ents.values() if e.stage == st])

def all_metal():
    w, lines = all_north(); steel2(w); print(copperup(w), 'copper pieces up', ironup(w), 'iron furnaces up'); copper4(w); bricks(w); return w

if __name__ == "__main__":
    w = all_metal(); w.write(only=["steel2", "copper4", "bricks"]); print(w.bill("bricks")); print(w.bill("copper4")); print(w.bill("steel2"))
