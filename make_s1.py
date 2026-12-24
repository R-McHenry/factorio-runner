"""s1: the ring belt, the first two scrap recyclers, a request chest that feeds them the loot, the sink, three mall slots, a furnace."""
from lib import *
def slot(L, x, y=-99, bar=4, out=STORE, am=A1, recipe=None, req=True, stock=None, **rq):
    """a mall slot north of the ring's first row: takes from the ring, from its request chest, gives to a network chest"""
    at = dict(recipe=recipe) if recipe else {}
    L.add(am, x, y, **at); L.ins(x, y + 2, "S"); L.ins(x - 1, y - 2, "S", **(limit(recipe, stock) if stock else {})); L.add(out, x - 1, y - 3, bar=bar, **(only(recipe) if out == STORE else {}))
    if req: L.ins(x + 1, y - 2, "N"); L.add(REQ, x + 1, y - 3, **(reqs(**rq) if rq else {}))
if __name__ == "__main__":
    L = Lay("s1_ring")
    L.belt((-64, -79), (-64, -96), (-28, -96), (-28, -79), (-58, -79), (-58, -88))
    L.belt((-70, -95), (-70, -86))
    for y in (-95, -93): L.tl(REC, -68, y, "E"); L.ins(-69, y, "W", FAST)
    L.add("roboport", -67, -103)
    L.add(REQ, -72, -95, **reqs(scrap=200)); L.ins(-71, -95, "W", FAST)
    for y in (-88, -87): L.ins(-57, y, "W", FAST); L.add(STORE, -56, y)
    slot(L, -60, recipe="stone-furnace"); slot(L, -56, recipe="lightning-rod"); slot(L, -52, recipe="lab", bar=4)
    L.add("stone-furnace", -33, -87); L.ins(-35, -88, "W"); L.add(REQ, -36, -88, **reqs(stone=100, coal=5)); L.ins(-32, -88, "W"); L.add(STORE, -31, -88)
    L.pole((-69, -94), (-58, -98), (-50, -98), (-32, -90))
    L.write()
