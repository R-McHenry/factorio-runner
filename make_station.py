"""The station over Nauvis: one sushi ring in orbit. Three collectors throw chunks on it, three crushers, a furnace and an assembler
eat from it and give back to it, one hand lifts white packs into the hub, and three hands throw spare chunks overboard, so that no
collector fills up with the kind that is most common. The hub stands on cells -4..3. Writes out/station.fkp (paste `on platform-1`)."""
from sushi import *
SIZE.update({"crusher": (2, 3), "asteroid-collector": (3, 3), "electric-furnace": (3, 3)})
L = Lay(); O = Ring(L, "orb")
X0, X1, YT, YL = -11, 10, 5, 11
O.run([(X0, YT), (X1, YT), (X1, YL), (X0, YL)], reader=(X1, 8))
top = ((0, YT), (1, 0), (0, 1)); low = ((0, YL), (1, 0), (0, 1))
CH = ["metallic-asteroid-chunk", "carbonic-asteroid-chunk", "oxide-asteroid-chunk"]
for x in (-6, 0, 6):
    L.put("asteroid-collector", x, YL + 3, "S", tag="orb.catch")
    for d, c in zip((-1, 0, 1), CH): O.hand(x + d, YL + 1, "S", items=[c], limit=(c, 30), tag="catch")
for x in (-4, 3, 8): O.pole(x, YL + 1)
for x0, c, prod, n in ((-9, 0, "iron-ore", 40), (-6, 1, "carbon", 16), (-3, 2, "ice", 24)):
    kind = CH[c].replace("-chunk", "-crushing")
    L.put("crusher", x0 + 1, YT + 3, tag="orb.crush", recipe=kind)
    O.hand(x0, YT + 1, "N", items=[CH[c]], tag="crush"); O.hand(x0 + 1, YT + 1, "S", limit=(prod, n), tag="crush")
L.put("electric-furnace", 1, YT + 3, tag="orb.melt"); O.hand(0, YT + 1, "N", items=["iron-ore"], tag="melt"); O.hand(1, YT + 1, "S", limit=("iron-plate", 24), tag="melt")
L.put("assembling-machine-2", 5, YT + 3, tag="orb.white", recipe="space-science-pack"); O.hand(4, YT + 1, "N", items=["iron-plate", "ice", "carbon"], tag="white"); O.hand(5, YT + 1, "N", items=["iron-plate", "ice", "carbon"], tag="white"); O.hand(6, YT + 1, "S", limit=("space-science-pack", 20), tag="white")
for x in (-7, -4, 3): O.pole(x, YT + 3)
O.pole(-1, YT + 3)
for y, c in zip((7, 8, 9), CH): O.hand(X0 - 1, y, "E", items=[c], over=(c, 24), tag="over")
O.pole(X0 - 1, 6); O.pole(X0 - 1, 10)
O.hand(0, YT - 1, "S", items=["space-science-pack"], tag="hub"); O.hand(1, YT - 1, "S", items=["space-science-pack"], tag="hub"); O.pole(-1, YT - 1)
O.guard(8, YT + 3)
for s, xs, p in ((-1, (-6, -10), -8), (1, (5, 9), 7)):
    for x in xs:
        for y in (-7, -4, -1): L.put("solar-panel", x, y, tag="orb.sun")
    O.pole(p, -4); O.pole(p, 4)
if __name__ == "__main__":
    L.wire_up(); L.even(O); L.check()
    # a hand that throws overboard reads the belt it takes from: `even` gives it the one it "drops" on
    n = L.write("station"); print(dict(n), sum(len(cells_of(e["name"], e["x"], e["y"], e["d"])) for e in L.e.values()), "cells")
    ring = {(x, y) for x in range(X0 - 1, X1 + 1) for y in range(YT - 1, YL + 2) if x > X0 - 2}
    floor_lua(ring | set(L.at), "station", "the station")      # the floor goes first; collectors last: one that stands while floor is laid round it jams the hub
    L.write("station1", lambda k, e: e["name"] != "asteroid-collector")
