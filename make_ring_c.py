"""The ring's lower side as it was rebuilt in play. Writes out/ring_c.fkp: everything of isle2_ring south of the belts, and the third scrap recycler."""
from make_isle2 import *
if __name__ == "__main__":
    l = ring.layout(); save(only(l, {k for k, e in l.entities.items() if l.xy(e)[1] >= Y0 + 2 or e.name == "recycler"}), "ring_c")
