"""The freighter: one sushi ring west of the hub. North of it (the front) turrets and collectors, inside it crushers, furnace and the
magazine maker, south of it the drive: ice, carbon and iron ore go from the ring into plants that stand mouth to mouth with the
thruster, so there is not one pipe. Writes out/ship.fkp, out/ship1.fkp (no collectors), out/ship_floor.lua."""
from sushi import *
SIZE.update({"crusher": (2, 3), "asteroid-collector": (3, 3), "electric-furnace": (3, 3), "thruster": (4, 5)})
L = Lay(); O = Ring(L, "ship"); X0, X1, YT, YL = -27, -6, -6, 0
O.run([(X0, YT), (X1, YT), (X1, YL), (X0, YL)], reader=(X0, -3))
CH = ["metallic-asteroid-chunk", "carbonic-asteroid-chunk", "oxide-asteroid-chunk"]; AM = "firearm-magazine"; PM = "piercing-rounds-magazine"      # the hold carries piercing rounds, the ring makes plain ones
# the front
for x in (-23, -16, -9):
    # the middle one takes metal only: all three filled up with ice and carbon in orbit, no ore, no oxidizer, and the ship fell back (hour 47)
    L.put("asteroid-collector", x, YT - 3, tag="ship.catch", **({"chunk-filter": [{"index": 1, "name": CH[0]}]} if x == -16 else {}))
    for d, c in zip((-1, 0, 1), CH): O.hand(x + d, YT - 1, "N", items=[c], limit=(c, 14), tag="catch")
def gun(x, y, hx, hy, d): L.put("gun-turret", x, y, tag="ship.gun"); O.hand(hx, hy, d, items=[AM, PM], tag="gun")
for x in (-26, -19, -12, -5): gun(x, YT - 2, x - 1, YT - 1, "S")
for x in (-25, -21, -18, -14, -11, -7): O.pole(x, YT - 1)
for y in (-5, -1): gun(X0 - 2, y + 1, X0 - 1, y, "E")
O.pole(X0 - 1, -3)
# inside
for x0, c, prod, n in ((-26, 0, "iron-ore", 50), (-23, 1, "carbon", 30), (-20, 2, "ice", 36)):
    L.put("crusher", x0 + 1, YT + 3, tag="ship.crush", recipe=CH[c].replace("-chunk", "-crushing"))
    O.hand(x0, YT + 1, "N", items=[CH[c]], tag="crush"); O.hand(x0 + 1, YT + 1, "S", "fast-inserter" if c == 0 else "inserter", limit=(prod, n), tag="crush")
L.put("electric-furnace", -16, YT + 3, tag="ship.melt"); O.hand(-17, YT + 1, "N", items=["iron-ore"], tag="melt"); O.hand(-16, YT + 1, "S", limit=("iron-plate", 40), tag="melt")
L.put("assembling-machine-2", -12, YT + 3, tag="ship.ammo", recipe=AM); O.hand(-13, YT + 1, "N", items=["iron-plate"], tag="ammo"); O.hand(-12, YT + 1, "S", limit=(AM, 50), tag="ammo")
for x in (-24, -21, -18, -14, -10): O.pole(x, YT + 3)
L.put("electric-furnace", -8, YT + 3, tag="ship.melt"); O.hand(-9, YT + 1, "N", items=["iron-ore"], tag="melt"); O.hand(-8, YT + 1, "S", limit=("iron-plate", 40), tag="melt")
O.guard(-28, YL + 2)
# the drive
T = -18; CY = YL + 3
L.put("thruster", T + 2, CY + 3, tag="ship.drive")
for x, d, rec, it in ((T - 5, "W", "ice-melting", "ice"), (T - 2, "W", "thruster-fuel", "carbon"), (T + 5, "E", "thruster-oxidizer", "iron-ore"), (T + 8, "E", "ice-melting", "ice")):
    L.put("chemical-plant", x, CY, d, tag="ship.drive", recipe=rec); O.hand(x, YL + 1, "N", items=[it], tag="drive")
for x in (T - 7, T + 1, T + 10): O.pole(x, YL + 1)
O.pole(-28, 0) if (-28, 0) not in L.at else None
O.pole(T - 3 - 1, YL + 1); O.pole(T + 6, YL + 1)
for x in (X0, X1): gun(x + (x == X0), YL + 3, x, YL + 1, "N")
# overboard, on the west side
# sun, behind the hub; guns before and beside it, fed out of the hold
for y in (6, 9, 12, 15):
    for x in (-2, 1, 5): L.put("solar-panel", x, y, tag="ship.sun")
for y in (6, 9, 12, 15): O.pole(3, y)
for x in (-3, 0, 3): L.put("gun-turret", x, -6, tag="ship.gun"); O.hand(x, -5, "S", items=[AM, PM], tag="gun")
for y in (-2, 2): L.put("gun-turret", 6, y + 1, tag="ship.gun"); O.hand(4, y, "W", items=[AM, PM], tag="gun")
O.pole(-2, -5); O.pole(2, -5); O.pole(-5, 4); O.pole(-5, -3); O.pole(4, 0); O.pole(4, 4)
# rounds: out of the hold when the ring runs low, into it when there are plenty
for y, it, n in ((0, PM, 50), (-1, AM, 50)): O.hand(-5, y, "E", "fast-inserter", items=[it], limit=(it, n), tag="hub")
O.hand(-5, -2, "W", "inserter", items=[AM], over=(AM, 150), tag="hub")
O.dense.update({AM: 10, PM: 8})
if __name__ == "__main__":
    L.wire_up(); L.even(O); L.powered(); L.check()
    n = L.write("ship"); L.write("ship_catch", lambda k, e: "catch" in e["tag"] or "collector" in e["name"] or "electric-pole" in e["name"] or "combinator" in e["name"]); L.write("ship1", lambda k, e: e["name"] != "asteroid-collector")
    hull = {(x, y) for x in range(X0, X1 + 1) for y in range(YT, YL + 1)} | {(x, y) for x in range(X0, X1 + 1) for y in (YT - 1, YL + 1)} | set(L.at) | {(x, y) for x in range(-4, 7) for y in (-5, 4)}
    print(dict(n)); floor_lua(hull, "ship", "the ship")
