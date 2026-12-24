"""metal.py: more metal out of what stands: steel furnaces where stone ones were, longer mining lines."""
from north import *

def steel2(w):
    es = []
    for k in range(10):
        for y in (50, 47): e = w.at[-28 - 2 * k, y]; e.name = "steel-furnace"; es.append(e)
    w.retune("steelup", es)
    mine(w, "iron-ore", "steel", lambda u, v: (-20 + v, 67 + u), [("steel2", (2,))], 84, "N")

def all_metal():
    w, lines = all_north(); steel2(w); return w

if __name__ == "__main__":
    w = all_metal(); w.write(only=["steel2"]); print(w.bill("steel2"))
