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

def all_metal():
    w, lines = all_north(); steel2(w); print(copperup(w), 'copper pieces up'); return w

if __name__ == "__main__":
    w = all_metal(); w.write(only=["steel2"]); print(w.bill("steel2"))
